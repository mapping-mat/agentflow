# AgentFlow

**A guided approach to designing and building software with AI.**

AgentFlow gives you one conversational **Conductor** that helps you explore ideas, design the experience, plan work, implement changes, and evaluate results. Behind the scenes it draws on nine specialist perspectives, including a Visionary, Experience Designer, Architect, Critic, and Tester.

You can use AgentFlow with **Codex** or **OpenClaw**. Both use the same underlying framework. You can keep the GitHub repository private; publishing a skill is not required.

> **Current status:** AgentFlow is an evolving prototype. It is instruction-driven, not an autonomous background engineering team. Specialist perspectives are not necessarily independent agents.

## Before you start (both options)

You need Git, Python 3.9+, and a local clone of this repository **on the machine that will run AgentFlow**. Use whichever GitHub authentication method grants access to the private repository.

**Windows / PowerShell:**

```powershell
git clone git@github.com:mapping-mat/agentflow.git
cd agentflow
python -m pip install -e .
```

**Linux / macOS:**

```bash
git clone git@github.com:mapping-mat/agentflow.git
cd agentflow
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
```

The virtual environment must be activated in future terminals, or you can invoke `.venv/bin/agentflow` directly. Keep the source checkout: the installed command reads files from it.

**Choose the installation path below based on where you want to use AgentFlow.**

## Option A — Use AgentFlow with Codex (VS Code)

**1. Open a terminal in your application project**, not the AgentFlow source repository. The directory must already exist.

```powershell
cd D:\PROJECTS\MyProject
```

**2. Preview, then install:**

```powershell
agentflow init --dry-run
agentflow init
```

This creates `.agentflow/` and adds AgentFlow instructions to your project's `AGENTS.md`. If `AGENTS.md` already exists, its original instructions are preserved. Existing application code is not changed.

**3. Open that project in VS Code**, start a new Codex conversation, and say:

> Activate AgentFlow

The Conductor should inspect the project and start a guided conversation. You can also say **Pause AgentFlow**, **Resume AgentFlow**, or **Deactivate AgentFlow**.

**Already installed?** Do not run `init` again. See [Updating AgentFlow](#updating-agentflow) below.

For more detail: [Codex adapter](adapters/codex/README.md).

## Option B — Use AgentFlow with OpenClaw (dedicated Conductor)

This route creates **one dedicated OpenClaw Conductor for each application project**. It does not replace your existing OpenClaw agent or alter a Codex installation.

Run the following on the machine where OpenClaw runs (the **OpenClaw Gateway host**). The examples assume Linux and a shell with the AgentFlow virtual environment activated.

**1. Prepare your application project.** If it already contains `.agentflow/`, skip the `agentflow init` command.

```bash
mkdir -p ~/projects/my-project
cd ~/projects/my-project
agentflow init --dry-run
agentflow init
```

You can use an existing nonempty project instead. `agentflow init` refuses to overwrite a pre-existing `.agentflow/`.

**2. Create a dedicated agent in OpenClaw:**

```bash
openclaw agents add agentflow-my-project \
  --workspace "$HOME/.openclaw/workspace-agentflow-my-project" \
  --non-interactive

openclaw agents list
```

**3. Preview and prepare that agent's workspace:**

```bash
agentflow openclaw prepare \
  --project "$HOME/projects/my-project" \
  --workspace "$HOME/.openclaw/workspace-agentflow-my-project" \
  --dry-run
```

If the preview looks correct, run the same command without `--dry-run`:

```bash
agentflow openclaw prepare \
  --project "$HOME/projects/my-project" \
  --workspace "$HOME/.openclaw/workspace-agentflow-my-project"
```

This adds Conductor instructions to the OpenClaw agent's workspace `AGENTS.md` and copies the nine specialist skills to its private `skills/` directory. **It does not modify the application project or the OpenClaw global configuration.**

**4. Test the dedicated agent:**

```bash
openclaw agent --agent agentflow-my-project --message "Activate AgentFlow"
```

The Conductor should read the project context and start a guided conversation. If it cannot see the project, check the OpenClaw agent's filesystem access, sandbox settings, and permissions first. If you intend to chat through a messaging channel, configure routing to this agent separately in OpenClaw.

**Important:** The application project and OpenClaw workspace must be separate directories. If OpenClaw runs in Docker, WSL, or on another computer, use paths **visible from inside that runtime**, not paths available only on your laptop.

The current OpenClaw adapter is a **workspace preparer**, not an automated adapter updater. Re-running `prepare` on the same workspace is intentionally refused.

For detailed setup and limitations: [OpenClaw adapter](adapters/openclaw/README.md).

## Updating AgentFlow

First update your local AgentFlow source checkout:

```bash
git pull origin main
```

Then, **in the application project directory**, pause or deactivate AgentFlow, close other writing sessions, and preview the project framework upgrade:

```bash
agentflow upgrade --dry-run
agentflow upgrade
```

For an **older installation without a manifest**, use `--accept-legacy` after reviewing the preview:

```bash
agentflow upgrade --dry-run --accept-legacy
agentflow upgrade --accept-legacy
```

Upgrades preserve project-owned state, discovery, specifications, and unknown files, and keep backups under `.agentflow-backups/`. Legacy upgrades intentionally leave the project's root `AGENTS.md` alone for manual review. If you've customized tracked framework files, review the conflict before considering `--accept-modified`.

**OpenClaw note:** These commands update the project's AgentFlow framework, **not** the separately prepared OpenClaw agent workspace. The current adapter has no in-place refresh command; do not delete or overwrite an existing workspace to force an update.

## Using Codex and OpenClaw on the same project

Both can read the same project knowledge in `.agentflow/`, but **do not let both act as writers simultaneously**. The current JSON state is not a real cross-runtime lock. Use one active project writer at a time until enforced controller ownership is implemented.

## Troubleshooting

- **`agentflow: command not found`:** Activate the Python virtual environment or run the CLI from that environment.
- **`agentflow init` refuses to install:** The project likely already has `.agentflow/`. Use `agentflow upgrade --dry-run` rather than deleting it.
- **Private Git clone fails:** Check SSH keys or GitHub credentials on the actual host running the command.
- **OpenClaw cannot find the project:** Check paths, container mounts, and agent permissions. Creating a workspace does not automatically grant filesystem access.
- **OpenClaw says the skills already exist:** The adapter refuses to overwrite them. See the [adapter documentation](adapters/openclaw/README.md); do not force a reinstall over project history.

## For contributors

Run the repository's checks from its source checkout:

```bash
python -m unittest discover -s tests -v
python scripts/validate.py --self-test
```

Explore the design in [Conductor specification](core/CONDUCTOR.md), [cognitive character](core/COGNITIVE_CHARACTER.md), [discovery continuity](core/DISCOVERY_CONTINUITY.md), and [portability boundaries](core/PORTABILITY.md).

AgentFlow does not silently grant tools, bypass approvals, merge, deploy, or promise independent verification. Those capabilities require explicit runtime permissions and evidence.
