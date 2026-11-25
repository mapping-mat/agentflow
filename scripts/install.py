#!/usr/bin/env python3
"""Conservative AgentFlow installer for a local project directory."""
import argparse
import os
from pathlib import Path
import shutil
import tempfile

from build_bundle import build
from upgrade import upgrade

BEGIN = "<!-- AgentFlow bootstrap BEGIN -->"
END = "<!-- AgentFlow bootstrap END -->"

def plan(project):
    project = Path(project).resolve()
    if not project.is_dir():
        raise NotADirectoryError(f"Project directory does not exist: {project}")
    dest = project / ".agentflow"
    root_agents = project / "AGENTS.md"
    if dest.exists() or dest.is_symlink():
        raise FileExistsError(f"AgentFlow directory already exists; refusing to overwrite: {dest}")
    if root_agents.is_symlink():
        raise ValueError("Refusing to alter a symlinked AGENTS.md")
    if root_agents.exists() and not root_agents.is_file():
        raise ValueError("AGENTS.md exists but is not a regular file")
    old = root_agents.read_text(encoding="utf-8") if root_agents.exists() else None
    if old is not None and (BEGIN in old or END in old):
        raise ValueError("AGENTS.md already contains an AgentFlow bootstrap; refusing duplicate installation")
    return project, root_agents, old

def install(project, dry_run=False):
    project, root_agents, old = plan(project)
    if dry_run:
        return f"DRY RUN: would create {project / '.agentflow'} and {'create' if old is None else 'append to'} {root_agents}"
    with tempfile.TemporaryDirectory(prefix=".agentflow-staging-", dir=project) as tmp:
        package = Path(tmp) / "bundle"
        build(package)
        snippet = (package / "AGENTS.md").read_text(encoding="utf-8").rstrip()
        if old is None:
            new_text = snippet + "\n"
        else:
            new_text = old.rstrip("\n") + "\n\n" + BEGIN + "\n" + snippet + "\n" + END + "\n"
        staged_agents = Path(tmp) / "AGENTS.md.new"
        staged_agents.write_text(new_text, encoding="utf-8")
        dest = project / ".agentflow"
        shutil.copytree(package / ".agentflow", dest)
        try:
            # Replacement is atomic on a single volume; never silently replace a symlink.
            if root_agents.is_symlink():
                raise ValueError("AGENTS.md became a symlink during installation")
            if old is not None and (not root_agents.exists() or root_agents.read_text(encoding="utf-8") != old):
                raise RuntimeError("AGENTS.md changed during installation; not overwriting")
            if old is None and root_agents.exists():
                raise RuntimeError("AGENTS.md appeared during installation; not overwriting")
            os.replace(staged_agents, root_agents)
        except Exception:
            shutil.rmtree(dest)
            raise
    return f"Installed AgentFlow in {project}. Start a new Codex conversation and say: Activate AgentFlow"

def main(argv=None):
    parser = argparse.ArgumentParser(description="Initialize or safely upgrade AgentFlow in a project")
    parser.add_argument("command", choices=["init", "upgrade"], help="Initialize a new project or upgrade an existing installation")
    parser.add_argument("--project", type=Path, default=Path.cwd(), help="Target project directory (default: current directory)")
    parser.add_argument("--dry-run", action="store_true", help="Inspect intended changes without writing")
    parser.add_argument("--accept-legacy", action="store_true", help="Opt in to replacing framework files from pre-manifest installations; backup retained")
    parser.add_argument("--accept-modified", action="store_true", help="Opt in to replacing locally modified framework files; backup retained")
    args = parser.parse_args(argv)
    try:
        if args.command == "init":
            if args.accept_legacy or args.accept_modified:
                raise ValueError("--accept-legacy and --accept-modified are upgrade-only options")
            result = install(args.project, dry_run=args.dry_run)
        else:
            result = upgrade(args.project, dry_run=args.dry_run,
                             accept_legacy=args.accept_legacy,
                             accept_modified=args.accept_modified)
        print(result)
        return 0
    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(2, f"AgentFlow install error: {exc}\n")

if __name__ == "__main__":
    raise SystemExit(main())
