#!/usr/bin/env python3
"""Minimal offline AgentFlow contract validator (stdlib only).

Intentionally validates shape and cross-file invariants, not full JSON Schema or
behavioral correctness. Full JSON Schema validation is a future enhancement.
"""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    'task': {'id', 'title', 'status', 'source_revision', 'requirement_ids', 'experience_ids', 'experience_impact', 'dependencies', 'constraints', 'acceptance_criteria'},
    'evidence': {'task_id', 'source_revision', 'tester', 'checks', 'limitations'},
    'decision': {'task_id', 'source_revision', 'decision', 'reviewer', 'evidence_refs', 'rationale', 'unresolved_findings'},
    'state': {'project_id', 'phase', 'controller', 'task_ids'},
}

def read(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)

def validate(folder):
    docs = {kind: read(folder / f'{kind}.json') for kind in EXPECTED}
    errors = []
    for kind, obj in docs.items():
        if not isinstance(obj, dict):
            errors.append(f'{kind} must be an object');continue
        missing = EXPECTED[kind] - set(obj)
        if missing: errors.append(f'{kind} missing: {sorted(missing)}')
    if errors: return errors
    task, evidence, decision, state = (docs[k] for k in ('task', 'evidence', 'decision', 'state'))
    if not re.fullmatch(r'TASK-[0-9]{3,}', str(task['id'])): errors.append('bad task ID')
    if not isinstance(task['acceptance_criteria'], list) or not task['acceptance_criteria']:errors.append('missing criteria')
    criterion_ids = [a.get('id') for a in task.get('acceptance_criteria', []) if isinstance(a, dict)]
    if len(criterion_ids) != len(set(criterion_ids)) or any(not re.fullmatch(r'AC-[0-9]{3,}', str(i)) for i in criterion_ids): errors.append('invalid or duplicate criterion IDs')
    for id_ in task.get('requirement_ids', []):
        if not re.fullmatch(r'REQ-[0-9]{3,}', str(id_)):errors.append('bad REQ ID')
    impact = task.get('experience_impact', {})
    if not isinstance(impact, dict) or impact.get('scope') not in ('affected','no_change') or len(str(impact.get('rationale','')).strip())<10:
        errors.append('missing or invalid experience impact review')
    elif impact['scope']=='affected' and not task.get('experience_ids'):
        errors.append('affected experience missing EXP IDs')
    for id_ in task.get('experience_ids', []):
        if not re.fullmatch(r'EXP-[0-9]{3,}', str(id_)):errors.append('bad EXP ID')
    if task['source_revision'] != evidence['source_revision'] or evidence['source_revision'] != decision['source_revision']:errors.append('stale/mismatched source revision')
    if not (task['id']==evidence['task_id']==decision['task_id']):errors.append('task ID mismatch')
    checks = evidence.get('checks', [])
    actual_ids = [c.get('criterion_id') for c in checks if isinstance(c, dict)]
    if not set(criterion_ids).issubset(set(actual_ids)):errors.append('not every acceptance criterion has an evidence entry')
    if any(c.get('status') not in ('pass','fail','blocked','not_run') for c in checks):errors.append('invalid check status')
    if decision['decision']=='accepted':
        if not checks or any(c.get('status')!='pass' for c in checks):errors.append('accepted with missing/failed/not_run evidence')
        if decision.get('unresolved_findings'): errors.append('accepted with unresolved findings')
        if not task.get('approved_by'):errors.append('accepted task lacks human source approval')
    if task['id'] not in state.get('task_ids',[]):errors.append('state lacks task')
    if state.get('controller') is not None and not isinstance(state['controller'], dict):errors.append('controller must be null or object')
    return errors

def main():
    parser=argparse.ArgumentParser(description='Offline contract invariant checks')
    parser.add_argument('--folder',type=Path,default=ROOT/'examples'/'fictional-contract')
    parser.add_argument('--self-test',action='store_true',help='Validate shipped example files')
    args=parser.parse_args()
    try:errs=validate(args.folder)
    except (FileNotFoundError,json.JSONDecodeError,TypeError,KeyError,ValueError) as e:errs=[str(e)]
    if errs:
        for e in errs:print('ERROR:',e)
        raise SystemExit(1)
    print('VALID:',args.folder)
    print('Scope: cross-file invariants only; no test execution or full JSON-Schema validation.')
if __name__=='__main__':main()
