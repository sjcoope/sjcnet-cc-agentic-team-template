# cc-agentic-team-template

A reusable **template for agentic coding projects** run by a governed agent team inside
[Claude Code](https://claude.com/claude-code). It pairs the **EPCC** methodology
(Explore → Plan → Code → Commit) with a role-isolated team whose file-ownership boundaries are
**enforced by a hook**, not just suggested. Language-agnostic: build anything with it.

> This README documents the template itself. After you create a project from it, run the **`kickoff`**
> skill, which replaces this section with your real project README.

---

## What you get

```
.
├── CLAUDE.md                     # The orchestration brain: workflow, roles, governance, commands
├── .claude/
│   ├── settings.json             # Wires the governance hook + declares the epcc-workflow plugin dep
│   ├── governance.json           # Role → writable-paths policy (data-driven, edit this)
│   ├── hooks/governance_guard.py # PreToolUse hook that enforces ownership via agent_type
│   ├── agents/                   # architect · developer · tester · reviewer · ops
│   └── skills/                   # kickoff · tdd · review-gate · changelog · ship
├── docs/                         # architecture.md, governance.md  (architect-owned)
├── contracts/                    # API/data/interface specs        (architect-owned)
├── epcc/                         # explore.md, tasks.md            (EPCC artifacts)
├── src/                          # production code                 (developer-owned)
├── tests/                        # automated tests                 (tester-owned)
├── infra/ · .github/workflows/   # CI/CD & infra                   (ops-owned)
├── ADR/                          # architecture decision records   (architect-owned)
├── CHANGELOG.md                  # Keep a Changelog
└── .gitignore
```

## The team

| Role | Model | Writes (enforced) | Job |
|------|-------|-------------------|-----|
| **architect** | opus | `docs/`, `contracts/`, `epcc/`, `ADR/`, `*.md` | Explore, Plan, design, contracts |
| **developer** | sonnet | source dirs | Implement tasks against contracts |
| **tester** | sonnet | test dirs | Write/run tests, kick back defects |
| **reviewer** | sonnet | _read-only_ | Gatekeeper: quality + security verdict |
| **ops** | haiku | `.github/`, `Dockerfile`, `infra/`, … | Build, CI/CD, deploy |

Boundaries are enforced by `.claude/hooks/governance_guard.py` — an agent that tries to write outside
its lane is **denied by the harness**. The human orchestrator session is never restricted. See
[`docs/governance.md`](docs/governance.md).

## The workflow (EPCC)

| Phase | Command | Driver | Human gate |
|-------|---------|--------|------------|
| Explore | `/epcc-explore` | architect | approve `epcc/explore.md` |
| Plan | `/epcc-plan` | architect | approve `docs/architecture.md` + `contracts/` + `epcc/tasks.md` |
| Code | `/epcc-code`, `tdd`, `review-gate` | developer → tester → reviewer | approve reviewed code |
| Commit | `/epcc-commit`, `changelog`, `ship` | orchestrator → ops | — |

---

## Prerequisites

- **Claude Code** with the **`epcc-workflow`** plugin — provides `/epcc-*`, `/prd`, `/trd` and the
  specialist agents this template delegates to. It's declared as a **project dependency** in
  `.claude/settings.json` (`extraKnownMarketplaces` + `enabledPlugins`), so Claude Code resolves it
  from the `aws-claude-code-plugins` marketplace when you open the project — just approve the
  install/trust prompt on first run. No manual `plugin install` needed.
- **`python3`** on PATH (the governance hook is stdlib-only Python; no pip deps).
- **`tmux`** only if you use the experimental agent-teams mode.

## Use this template

1. **Copy it into a new project:**
   ```bash
   git clone <this-template> my-project   # or: degit / cp -R
   cd my-project
   rm -rf .git && git init                # start fresh history
   ```
2. **Open Claude Code** in the project and run the **`kickoff`** skill. It captures the project name,
   description, language, and deploy target; personalizes `CLAUDE.md`; tunes `governance.json` for
   your language's dirs; and starts the Explore phase.
3. **Work the EPCC loop**, approving each human gate. Default orchestration is native subagents — the
   main session delegates to the role agents.

## Customizing

- **Ownership:** edit `.claude/governance.json` (`write` globs per role). Defaults are broad to cover
  common languages — trim them to your actual `src`/`test` layout. Keys must match each agent's `name`.
- **Strictness:** set `fail_closed` / `enforce_for_unlisted_agents` to `true` in `governance.json` to
  tighten from the permissive defaults.
- **Roles/models:** edit `.claude/agents/*.md` frontmatter (`model:`, `tools:`) or add a new role
  (add an agent file **and** a matching `roles.<name>` entry in `governance.json`).
- **Skills:** the five local skills in `.claude/skills/` are thin and meant to be evolved — they
  delegate to the EPCC plugin's specialist agents and Claude Code's built-in skills rather than
  duplicating them.

## Parallel agents (experimental, opt-in)

The default is sequential native subagents. To run agents concurrently with mailbox messaging and a
tmux command centre:

```bash
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
export CLAUDE_CODE_DEFAULT_TEAMMATE_MODEL="sonnet"
tmux new-session -s dev-squad
claude --teammate-mode split-panes
```

Same roles, same governance hook. Details in [`CLAUDE.md`](CLAUDE.md) → Orchestration.

---

*Built to be evolved. As you learn what works, refine the agents, governance policy, and skills, then
re-template.*
