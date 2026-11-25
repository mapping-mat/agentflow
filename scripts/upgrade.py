#!/usr/bin/env python3
"""Conservative AgentFlow upgrade; preserve project files and previous framework."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
from datetime import datetime, timezone

from build_bundle import build

BEGIN = "<!-- AgentFlow bootstrap BEGIN -->"
END = "<!-- AgentFlow bootstrap END -->"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inspect_files(root):
    """Refuse symlinks/junction-like entries rather than following external paths."""
    if root.is_symlink():
        raise ValueError(f"Symlink not supported for upgrade: {root}")
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Symlink not supported for upgrade: {path}")


def file_snapshot(root):
    """Detect edits during staging before swapping the live tree."""
    return {
        path.relative_to(root).as_posix(): digest(path.read_bytes())
        for path in root.rglob("*") if path.is_file()
    }


def manifest_for(root):
    path = root / "manifest.json"
    if not path.exists():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    if (data.get("format") != 1 or not isinstance(data.get("managed"), dict)
            or not isinstance(data.get("bootstrap_sha256"), str)):
        raise ValueError("Unrecognized AgentFlow manifest; upgrade refused")
    for rel, value in data["managed"].items():
        if (not isinstance(rel, str) or not isinstance(value, str)
                or Path(rel).is_absolute() or ".." in Path(rel).parts
                or rel in ("state.json", "manifest.json")):
            raise ValueError("Unsafe or malformed framework manifest")
    return data


def check_project(project, accept_legacy=False, accept_modified=False):
    project = Path(project).resolve()
    root = project / ".agentflow"
    agents = project / "AGENTS.md"
    if not root.is_dir() or root.is_symlink():
        raise FileNotFoundError(f"No regular .agentflow directory at {project}; use agentflow init")
    if agents.is_symlink() or (agents.exists() and not agents.is_file()):
        raise ValueError("AGENTS.md is not a regular file")
    inspect_files(root)
    state_file = root / "state.json"
    if not state_file.is_file():
        raise ValueError("Missing state.json; upgrade refused")
    state = json.loads(state_file.read_text(encoding="utf-8"))
    if state.get("enabled") is True and state.get("paused") is False:
        raise ValueError("AgentFlow is active: pause or deactivate it before upgrading")
    previous = manifest_for(root)
    if previous is None and not accept_legacy:
        raise ValueError("Legacy installation has no manifest. Re-run with --accept-legacy "
                         "after reviewing a dry-run plan; backup will preserve existing files.")
    modified = []
    if previous:
        for rel, expected in previous["managed"].items():
            path = root / rel
            if not path.is_file() or digest(path.read_bytes()) != expected:
                modified.append(rel)
        if modified and not accept_modified:
            raise ValueError("Framework files differ from installed manifest: "
                             + ", ".join(modified[:12])
                             + ". Use --accept-modified only after reviewing backup/changes.")
    return project, root, agents, previous, modified


def root_bootstrap(agents, previous, latest, accept_modified=False):
    """Return new AGENTS.md bytes, or None if no provably safe automated merge."""
    if not agents.exists():
        return None, "AGENTS.md is missing; manual bootstrap review required"
    original = agents.read_text(encoding="utf-8")
    old_bytes = original.encode("utf-8")
    new_text = latest.read_text(encoding="utf-8").rstrip("\n") + "\n"
    if previous is None:
        return None, "Legacy AGENTS.md retained unchanged; review bootstrap manually"
    old_hash = previous["bootstrap_sha256"]
    if BEGIN in original or END in original:
        if original.count(BEGIN) != 1 or original.count(END) != 1:
            raise ValueError("Malformed AGENTS.md bootstrap markers")
        before, remainder = original.split(BEGIN, 1)
        middle, after = remainder.split(END, 1)
        old_snippet = middle.strip("\n") + "\n"
        if digest(old_snippet.encode("utf-8")) != old_hash and not accept_modified:
            raise ValueError("AGENTS.md bootstrap was customized; use --accept-modified "
                             "only after checking the intended replacement")
        updated = before + BEGIN + "\n" + new_text.rstrip("\n") + "\n" + END + after
        return updated.encode("utf-8"), "replace marked AgentFlow bootstrap; preserve other text"
    if digest(old_bytes) == old_hash:
        return new_text.encode("utf-8"), "replace unmodified AgentFlow-only AGENTS.md"
    return None, "AGENTS.md contains unmarked customizations; retained for manual review"


def plan_upgrade(project, newest, accept_legacy=False, accept_modified=False):
    project, current, agents, previous, modified = check_project(
        project, accept_legacy=accept_legacy, accept_modified=accept_modified)
    incoming = newest / ".agentflow"
    new_manifest = manifest_for(incoming)
    if new_manifest is None:
        raise ValueError("Incoming bundle has no managed-file manifest")
    old_managed = set(previous["managed"]) if previous else set()
    new_managed = set(new_manifest["managed"])
    # Untracked paths are project-owned; do not overwrite files that happen to
    # use a future framework path.
    for rel in new_managed:
        path = current / rel
        if path.exists() and rel not in old_managed and previous is not None:
            raise ValueError(f"Project-owned file collides with new framework file: {rel}")
        if path.exists() and path.is_dir():
            raise ValueError(f"Directory collides with framework file: {rel}")
    bootstrap, note = root_bootstrap(
        agents, previous, newest / "AGENTS.md", accept_modified=accept_modified)
    return {
        "project": project, "current": current, "agents": agents,
        "snapshot": file_snapshot(current),
        "agents_snapshot": digest(agents.read_bytes()) if agents.exists() else None,
        "previous": previous, "modified": modified,
        "old_managed": old_managed, "new_managed": new_managed,
        "bootstrap": bootstrap, "root_note": note,
    }


def prepare_tree(info, newest, staging):
    staged = staging / "new.agentflow"
    shutil.copytree(newest / ".agentflow", staged)
    current = info["current"]
    # The current state, including phase/checkpoint, always wins.
    shutil.copy2(current / "state.json", staged / "state.json")
    for path in current.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(current).as_posix()
        if rel in ("state.json", "manifest.json"):
            continue
        if rel in info["old_managed"]:
            continue
        if rel in info["new_managed"]:
            # Legacy framework paths are explicitly replaced after opt-in.
            continue
        dest = staged / rel
        if dest.exists():
            raise ValueError(f"Cannot preserve project-owned file: {rel}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, dest)
    return staged


def upgrade(project, dry_run=False, accept_legacy=False, accept_modified=False):
    project = Path(project).resolve()
    # Preview uses a system temp directory, so no files change in the project.
    tmp_parent = None if dry_run else project
    with tempfile.TemporaryDirectory(prefix=".agentflow-upgrade-", dir=tmp_parent) as tmp:
        stage = Path(tmp)
        newest = stage / "bundle"
        build(newest)
        info = plan_upgrade(project, newest, accept_legacy, accept_modified)
        incoming = newest / ".agentflow"
        old_count = len(info["old_managed"])
        new_count = len(info["new_managed"])
        incoming_changes = sorted(info["new_managed"] - info["old_managed"])
        retired = sorted(info["old_managed"] - info["new_managed"])
        summary = (f"Upgrade plan: {old_count} previously managed files, "
                   f"{new_count} incoming framework files. "
                   f"Modified managed files: {len(info['modified'])}. "
                   f"State, discovery, workspace, and other project-owned files preserved. "
                   f"Root bootstrap: {info['root_note']}. "
                   f"New framework paths: {incoming_changes or 'none'}. "
                   f"Retired framework paths: {retired or 'none'}.")
        if dry_run:
            return "DRY RUN (no changes): " + summary
        staged = prepare_tree(info, newest, stage)
        # Never operate while another upgrade holds this advisory lock.
        lock = project / ".agentflow-upgrade.lock"
        try:
            with lock.open("x", encoding="utf-8") as fh:
                fh.write("Upgrade in progress; check before removing.\n")
        except FileExistsError:
            raise RuntimeError("An upgrade lock already exists; inspect it before retrying")
        try:
            # Recheck state/manifest after staging to catch common concurrent edits.
            again = check_project(project, accept_legacy, accept_modified)
            if (again[4] != info["modified"]
                    or (again[3] is None) != (info["previous"] is None)
                    or file_snapshot(info["current"]) != info["snapshot"]
                    or (digest(info["agents"].read_bytes())
                        if info["agents"].exists() else None) != info["agents_snapshot"]):
                raise RuntimeError("Project changed during staging; upgrade refused")
            # Place durable backup outside the replaceable framework directory.
            backup_root = project / ".agentflow-backups"
            if backup_root.is_symlink() or (backup_root.exists() and not backup_root.is_dir()):
                raise ValueError("Backup destination is not a regular directory")
            backup_root.mkdir(exist_ok=True)
            stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
            backup = backup_root / stamp
            backup.mkdir(exist_ok=False)
            shutil.copytree(info["current"], backup / ".agentflow")
            if info["agents"].exists():
                shutil.copy2(info["agents"], backup / "AGENTS.md")
            # Stage AGENTS.md before any live replacement.
            staged_agents = stage / "AGENTS.md.next"
            if info["bootstrap"] is not None:
                staged_agents.write_bytes(info["bootstrap"])
            displaced = stage / "old.agentflow"
            current = info["current"]
            os.replace(current, displaced)
            promoted = False
            try:
                os.replace(staged, current)
                promoted = True
                if info["bootstrap"] is not None:
                    os.replace(staged_agents, info["agents"])
            except Exception:
                if promoted:
                    failed = stage / "failed.agentflow"
                    os.replace(current, failed)
                os.replace(displaced, current)
                # AGENTS.md replacement is last and atomic; if an unusual error
                # occurs after it, restore the backup copy.
                if (backup / "AGENTS.md").exists():
                    shutil.copy2(backup / "AGENTS.md", info["agents"])
                raise
            return summary + f" Backup retained at {backup}."
        finally:
            lock.unlink(missing_ok=True)
