"""AgentFlow editable-install CLI entrypoint."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "scripts"))
from install import main as install_main
from openclaw_adapter import main as openclaw_main

def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "openclaw":
        return openclaw_main(argv[1:])
    return install_main(argv)

if __name__ == "__main__":
    raise SystemExit(main())
