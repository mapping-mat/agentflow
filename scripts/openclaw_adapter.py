"""Prepare a dedicated OpenClaw agent workspace without modifying Codex project files.

The OpenClaw agent must first be created with the OpenClaw CLI. This adapter
adds only AgentFlow-specific instructions and a private set of skill packages.
No OpenClaw config, global skill directory or project .agentflow/ file is edited.
"""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tempfile

from build_bundle import ROOT

BEGIN = "<!-- AgentFlow OpenClaw Conductor BEGIN -->"
END = "<!-- AgentFlow OpenClaw Conductor END -->"
ROLE_NAMES = (
    "adjudicator", "architect", "critic", "experience-designer",
    "orchestrator", "planner", "tactician", "tester", "visionary",
)


def instructions(project):
    return f"""# AgentFlow dedicated OpenClaw Conductor

The AgentFlow application project is: `{project}`.
Read its `.agentflow/CONDUCTOR.md`, `.agentflow/state.json`, and relevant
`.agentflow/core/` instructions before guiding software development.
Its `.agentflow/workspace/` holds authoritative discovery and decisions.
Do not substitute OpenClaw session memory for the project's persisted artifacts.

Act as one developer-facing Conductor. Use the nine skills in this workspace
as specialist *perspectives*, not independent agents. Encourage exploration,
constructive tension and timely synthesis; preserve proven project facts and
distinguish user decisions from hypotheses. Activation must continue immediately
into a context-aware question, not a status-only reply.

When the user requests activation, pause, resume or deactivation, and the
runtime allows project file access, use the project's bundled state utility.
Do not claim a state change succeeded unless confirmed. Respect the approval
and implementation authority boundaries in project `.agentflow/core/`.

SAFETY: Do not write to the project concurrently with Codex or any other
Conductor. State JSON is NOT an exclusive lock. Unless a single active
controller is established and explicit authorization given, limit activity to
read-only analysis and conversational design. Never run autonomous workers,
change permissions, deploy, merge or execute unapproved tasks.
"""


def plan(project, workspace):
    project = Path(project).resolve(strict=True)
    workspace = Path(workspace).resolve(strict=True)
    if not project.is_dir() or not workspace.is_dir():
        raise ValueError("Project and OpenClaw workspace must both be directories")
    if project == workspace or project in workspace.parents or workspace in project.parents:
        raise ValueError("Workspace and project must be separate, non-nested directories")
    if not (project / ".agentflow" / "CONDUCTOR.md").is_file():
        raise ValueError("Install AgentFlow into the application project first")
    if not (project / ".agentflow" / "state.json").is_file():
        raise ValueError("Missing project AgentFlow state")
    agents = workspace / "AGENTS.md"
    if agents.is_symlink() or (agents.exists() and not agents.is_file()):
        raise ValueError("OpenClaw AGENTS.md is not a regular file")
    text = agents.read_text(encoding="utf-8") if agents.exists() else ""
    if BEGIN in text or END in text:
        raise ValueError("AgentFlow OpenClaw bootstrap already present; refusing duplicate")
    source = ROOT / ".agents" / "skills"
    targets = [workspace / "skills" / ("af-" + name) for name in ROLE_NAMES]
    if (workspace / "skills").is_symlink():
        raise ValueError("Refusing symlinked OpenClaw skills root")
    for path in targets:
        if path.exists() or path.is_symlink():
            raise FileExistsError(f"Skill already exists; not overwriting: {path}")
    return project, workspace, agents, text, targets, source


def prepare(project, workspace, dry_run=False):
    project, workspace, agents, old, targets, source = plan(project, workspace)
    summary = (f"Dedicated OpenClaw Conductor workspace: {workspace}\n"
               f"Application project (read/write only when authorized): {project}\n"
               f"Will append marked instructions to {agents} and copy "
               f"{len(targets)} canonical specialist skill definitions under skills/.\n"
               "Will NOT modify project files, Codex bootstrap, OpenClaw global config, "
               "existing workspace instruction text or other skills. "
               "Requires separately registered OpenClaw agent and reviewed tool permissions.")
    if dry_run:
        return "DRY RUN: " + summary
    snippet = instructions(project)
    new_text = old.rstrip("\n") + ("\n\n" if old else "") + BEGIN + "\n" + snippet.rstrip() + "\n" + END + "\n"
    created = []
    try:
        skills = workspace / "skills"
        skills.mkdir(exist_ok=True)
        for name, target in zip(ROLE_NAMES, targets):
            source_skill = source / ("af-" + name)
            if not source_skill.is_dir():
                raise FileNotFoundError(source_skill)
            shutil.copytree(source_skill, target)
            created.append(target)
        # The canonical source uses core/... in role instructions;
        # the installed project's core lives under .agentflow/core/.
        for target in created:
            path = target / "SKILL.md"
            content = path.read_text(encoding="utf-8")
            path.write_text(content.replace("`core/", "`.agentflow/core/"), encoding="utf-8")
        # Recheck before replacing the workspace AGENTS.md.
        if agents.exists() and agents.read_text(encoding="utf-8") != old:
            raise RuntimeError("OpenClaw AGENTS.md changed during installation")
        if not agents.exists() and old:
            raise RuntimeError("OpenClaw AGENTS.md disappeared during installation")
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n",
                                          dir=workspace, prefix=".af-agents-", delete=False) as f:
            staged = Path(f.name)
            f.write(new_text)
        try:
            staged.replace(agents)
        finally:
            staged.unlink(missing_ok=True)
    except Exception:
        for target in created:
            shutil.rmtree(target)
        raise
    return "Prepared OpenClaw Conductor workspace. " + summary


def main(argv=None):
    parser = argparse.ArgumentParser(description="Prepare dedicated OpenClaw Conductor workspace")
    parser.add_argument("command", choices=["prepare"])
    parser.add_argument("--project", type=Path, required=True)
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)
    try:
        print(prepare(args.project, args.workspace, args.dry_run))
        return 0
    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(2, f"AgentFlow OpenClaw error: {exc}\n")


if __name__ == "__main__":
    raise SystemExit(main())
