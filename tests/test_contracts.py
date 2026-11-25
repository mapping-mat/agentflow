import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from validate import validate

class ContractTests(unittest.TestCase):
    def setUp(self):
        self.source = ROOT / 'examples' / 'fictional-contract'
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)
        for kind in ('task','evidence','decision','state'):
            (self.folder / (kind + '.json')).write_text((self.source / (kind + '.json')).read_text())
    def tearDown(self):self.temp.cleanup()
    def edit(self,kind,fn):
        p=self.folder / (kind+'.json'); data=json.loads(p.read_text());fn(data);p.write_text(json.dumps(data))
    def test_fixture_is_valid_but_not_accepted(self):
        self.assertEqual([],validate(self.folder))
    def test_stale_revision_fails(self):
        self.edit('evidence',lambda x:x.update(source_revision='DIFFERENT'))
        self.assertIn('stale/mismatched source revision',validate(self.folder))
    def test_missing_criterion_evidence_fails(self):
        self.edit('evidence',lambda x:x.update(checks=[]))
        self.assertIn('not every acceptance criterion has an evidence entry',validate(self.folder))
    def test_affected_experience_requires_exp_ids(self):
        self.edit('task',lambda x:x.update(experience_ids=[]))
        self.assertIn('affected experience missing EXP IDs',validate(self.folder))
    def test_experience_rationale_required(self):
        self.edit('task',lambda x:x.update(experience_impact={'scope':'no_change','rationale':''}))
        self.assertIn('missing or invalid experience impact review',validate(self.folder))
    def test_cannot_accept_not_run(self):
        self.edit('decision',lambda x:x.update(decision='accepted'))
        self.assertIn('accepted with missing/failed/not_run evidence',validate(self.folder))
    def test_cannot_accept_unapproved(self):
        self.edit('evidence',lambda x:x['checks'][0].update(status='pass'))
        self.edit('decision',lambda x:x.update(decision='accepted',unresolved_findings=[]))
        self.assertIn('accepted task lacks human source approval',validate(self.folder))

if __name__=='__main__':unittest.main()
