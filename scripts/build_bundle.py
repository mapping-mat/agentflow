#!/usr/bin/env python3
"""Build a copyable AgentFlow distribution: exactly AGENTS.md and .agentflow/."""
import argparse
import json
import hashlib
from pathlib import Path
import shutil
from conductor_state import default_state

ROOT = Path(__file__).resolve().parents[1]

def build(output):
    output = Path(output).resolve()
    if output.exists():
        raise FileExistsError(f"Refusing to overwrite output: {output}")
    if output == ROOT or ROOT in output.parents and output.parts[-1] in ("core", "scripts", ".agents"):
        raise ValueError("Unsafe output location")
    output.mkdir(parents=True, exist_ok=False)
    shutil.copy2(ROOT / "bootstrap" / "AGENTS.md", output / "AGENTS.md")
    bundle = output / ".agentflow"
    bundle.mkdir()
    shutil.copy2(ROOT / "core" / "CONDUCTOR.md", bundle / "CONDUCTOR.md")
    shutil.copy2(ROOT / "core" / "CONDUCTOR_EXPERIENCE.md", bundle / "CONDUCTOR_EXPERIENCE.md")
    shutil.copy2(ROOT / "bootstrap" / "README.md", bundle / "README.md")
    shutil.copytree(ROOT / "core", bundle / "core")
    shutil.copytree(ROOT / ".agents" / "skills", bundle / "roles")
    # Installed bundle paths differ from canonical source paths.
    for skill in (bundle / "roles").glob("af-*/SKILL.md"):
        source = skill.read_text(encoding="utf-8")
        skill.write_text(source.replace("`core/", "`.agentflow/core/"), encoding="utf-8")
    scripts = bundle / "scripts"
    scripts.mkdir()
    shutil.copy2(ROOT / "scripts" / "conductor_state.py", scripts / "conductor_state.py")
    (bundle / "state.json").write_text(json.dumps(default_state(), indent=2) + "\n", encoding="utf-8")
    # A manifest makes later upgrades able to distinguish shipped bytes from
    # user changes. State and project knowledge are NEVER framework-managed.
    managed = {}
    for path in sorted(bundle.rglob("*")):
        if path.is_file() and path.name != "manifest.json" and path.relative_to(bundle).as_posix() != "state.json":
            rel = path.relative_to(bundle).as_posix()
            managed[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    bootstrap_hash = hashlib.sha256((output / "AGENTS.md").read_bytes()).hexdigest()
    (bundle / "manifest.json").write_text(json.dumps({
        "format": 1, "managed": managed, "bootstrap_sha256": bootstrap_hash
    }, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return output

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", required=True, type=Path, help="New, nonexisting output directory")
    args = p.parse_args()
    output = build(args.output)
    print(f"Built AgentFlow distribution at {output}")
    print("Copy .agentflow/ and carefully merge AGENTS.md if one already exists.")

if __name__ == "__main__":
    main()
