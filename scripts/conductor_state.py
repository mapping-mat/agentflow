#!/usr/bin/env python3
"""AgentFlow guided-mode state, stored in the project bundle; NOT an execution lock."""
import argparse
import json
import sys
from pathlib import Path

PHASES = ("intake", "reconnaissance", "co_design", "architecture", "plan",
          "execute", "verify", "accept", "release", "observe")
SCHEMA_VERSION = 1

def default_state():
    return {"schema_version": SCHEMA_VERSION, "enabled": False, "paused": False,
            "mode": "guided", "phase": "intake", "checkpoint": None}

def validate(state):
    if not isinstance(state, dict):
        raise ValueError("State must be a JSON object")
    if set(state) != set(default_state()):
        raise ValueError("State fields do not match AgentFlow v0.2 format")
    if type(state["schema_version"]) is not int or state["schema_version"] != SCHEMA_VERSION:
        raise ValueError("Unsupported state schema version")
    if type(state["enabled"]) is not bool or type(state["paused"]) is not bool:
        raise ValueError("enabled and paused must be booleans")
    if state["mode"] not in ("guided", "autonomous", "review"):
        raise ValueError("Unknown mode")
    if state["phase"] not in PHASES:
        raise ValueError("Unknown phase")
    if state["checkpoint"] is not None and (not isinstance(state["checkpoint"], str) or len(state["checkpoint"]) > 1024):
        raise ValueError("checkpoint must be a short string or null")
    if not state["enabled"] and state["paused"]:
        raise ValueError("Inactive mode cannot also be paused")
    return state

def read_state(path):
    if not path.is_file():
        raise FileNotFoundError(f"Missing state: {path}. Restore from the bundle only with permission.")
    return validate(json.loads(path.read_text(encoding="utf-8")))

def save_state(path, state):
    validate(state)
    temp = path.with_name(path.name + ".new")
    if temp.exists():
        raise FileExistsError(f"Temporary state path exists: {temp}")
    try:
        with temp.open("x", encoding="utf-8") as fh:
            json.dump(state, fh, indent=2)
            fh.write("\n")
        temp.replace(path)
    finally:
        if temp.exists():
            temp.unlink()

def apply(state, command, phase=None):
    state = validate(dict(state))
    if command == "status":
        return state
    if command == "activate":
        if state["enabled"] and not state["paused"]:
            return state
        state["enabled"] = True
        state["paused"] = False
    elif command == "pause":
        if not state["enabled"]:
            raise ValueError("Cannot pause inactive AgentFlow")
        state["paused"] = True
    elif command == "resume":
        if not state["enabled"] or not state["paused"]:
            raise ValueError("Resume requires paused AgentFlow; activate from inactive")
        state["paused"] = False
    elif command == "deactivate":
        state["enabled"] = False
        state["paused"] = False
    elif command == "phase":
        if not state["enabled"] or state["paused"]:
            raise ValueError("Cannot advance phase while inactive or paused")
        if phase not in PHASES:
            raise ValueError("Invalid phase")
        state["phase"] = phase
    else:
        raise ValueError("Unknown command")
    return validate(state)

def handoff(state):
    """Actionable conversational handoff. Caller should personalize using observed project context."""
    if state["phase"] == "intake":
        return ("AgentFlow is active. What would you like to accomplish in this "
                "project: start something new, improve existing functionality, "
                "investigate a problem, or review the current design?")
    if state["phase"] == "reconnaissance":
        return ("AgentFlow is active. What part of this project's existing "
                "behavior or design would you like to investigate first?")
    if state.get("checkpoint"):
        return ("AgentFlow is active. Recorded checkpoint: "
                + state["checkpoint"] + ". What should we address next?")
    return ("AgentFlow is active in phase " + state["phase"]
            + ". What outcome or decision should we work toward next?")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["status", "activate", "pause", "resume", "deactivate", "phase"])
    parser.add_argument("value", nargs="?", help="phase identifier for phase command")
    parser.add_argument("--state", type=Path, default=Path(__file__).resolve().parents[1] / "state.json")
    args = parser.parse_args(argv)
    try:
        if (args.command == "phase") != (args.value is not None):
            raise ValueError("Provide a phase only with the phase command")
        state = read_state(args.state)
        result = apply(state, args.command, args.value)
        if result != state:
            save_state(args.state, result)
        print(json.dumps(result, indent=2))
        if args.command in ("activate", "resume"):
            print("\nGUIDED HANDOFF (continue the developer conversation, do not stop at status):")
            print(handoff(result))
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"AgentFlow state error: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
