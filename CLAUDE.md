# CLAUDE.md — Agentic Team Workspace

This project is built and run by a **governed agent team inside Claude Code**, using the
**EPCC** methodology (Explore → Plan → Code → Commit) with a human review gate between phases.
It is language-agnostic: the workflow and roles are the same whatever you build.

> New project from this template? Run the **`kickoff`** skill first.

---

## Project

<!-- Filled in during kickoff. -->
- **Name:** _TBD_
- **Description:** _TBD_
- **Language / runtime:** _TBD (or "decided during Explore")_
- **Deploy target:** _TBD_

## Commands

<!-- Record the canonical toolchain commands here so every agent uses the same ones. -->
- **Build:** _TBD_
- **Test:** _TBD_
- **Lint / typecheck:** _TBD_
- **Run locally:** _TBD_

---

## Workflow: EPCC

Four sequential phases. **A human approves the artifact at the end of each phase before the next begins.**
EPCC is provided by the installed `epcc-workflow` plugin — this template adds the team and governance on top.

| Phase | Driver | Command | Output (human-approved) |
|-------|--------|---------|--------------------------|
| **Explore** | architect | `/epcc-explore` | `epcc/explore.md` — problem, codebase, API research, scope |
| **Plan** | architect | `/epcc-plan` | `docs/architecture.md`, `contracts/**`, `epcc/tasks.md` |
| **Code** | developer → tester → reviewer (loop) | `/epcc-code` + `tdd`, `review-gate` | working, tested, reviewed code |
| **Commit** | orchestrator | `/epcc-commit` + `changelog` | git commit, updated `CHANGELOG.md`; then `ship` |

Optional feeders before Explore: `/prd` (requirements) and `/trd` (technical requirements).
Resume multi-session work with `/epcc-resume`.

### Code phase loop

```
architect (contracts) → developer (src) → tester (tests) ⟲ → reviewer (gate) ⟲ → human review → commit → ship
```

A defect from the tester returns to the developer. A REJECT from the reviewer returns to the
developer (or to the architect if the contract itself is wrong). Advance only when tests are
green AND the reviewer APPROVES.

---

## The team — roles, models, and ownership

Five specialist agents live in `.claude/agents/`. Each is locked to the files it owns;
boundaries are **enforced by a hook**, not just convention (see Governance below).

| Role | Agent | Model | Writes (enforced) | Reads |
|------|-------|-------|-------------------|-------|
| **Architect** (lead/planner) | `architect` | opus | `docs/`, `contracts/`, `epcc/`, `ADR/`, top-level `*.md` | all |
| **Developer** (implementation) | `developer` | sonnet | source dirs (`src/`, `lib/`, `app/`, …) | + `docs/`, `contracts/` (read-only) |
| **Tester** (QA) | `tester` | sonnet | test dirs (`tests/`, `spec/`, `*.test.*`, …) | all |
| **Reviewer** (gatekeeper) | `reviewer` | sonnet | **nothing — read-only** | all |
| **Ops** (CI/CD & infra) | `ops` | haiku | `.github/workflows/`, `Dockerfile*`, `infra/`, `deploy/`, … | all |

Model assignment follows the cost/capability split: **opus** for deep architectural reasoning,
**sonnet** for execution, **haiku** for linear infra config. Override in each agent's frontmatter.

### Authority-to-act rules
- An agent **may not edit files outside its lane.** The harness blocks it.
- If a contract or design doc is wrong, the downstream agent **escalates to the architect** — it does
  not edit the design itself. Only the architect changes `contracts/` and `docs/`.
- The reviewer never edits — it returns APPROVE / REJECT with findings.
- `.claude/**` (the framework itself) is owned by no role, so no subagent can modify it; only the
  human/orchestrator can.

---

## Governance enforcement

File ownership is enforced by a `PreToolUse` hook: `.claude/hooks/governance_guard.py`, wired in
`.claude/settings.json` on `Write|Edit|MultiEdit|NotebookEdit`.

- It reads the acting subagent's `agent_type` and the target path, and **denies** writes that don't
  match that role's `write` globs in **`.claude/governance.json`**.
- The top-level orchestrator session (no `agent_type`) is **not** restricted — that's you, the human-in-the-loop.
- Defaults are **fail-open** (a guard bug never bricks a session) and unlisted agents are unrestricted.
  Flip `fail_closed` / `enforce_for_unlisted_agents` in `governance.json` to tighten.
- **To adjust ownership, edit `governance.json`** — keys must match each agent's `name`. The source dir /
  test dir globs there are deliberately broad to cover common languages; trim them to your project.

---

## Orchestration: two modes

**Default — native subagents.** The orchestrator (you, in the main session) delegates to the role
agents via the Task tool. Execution is sequential and deterministic; the main terminal drives the
flow through the EPCC phases and review gates. No extra setup. **Start here.**

**Opt-in — experimental agent teams.** For parallel agents with mailbox messaging and a tmux
split-pane command centre:

```bash
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
export CLAUDE_CODE_DEFAULT_TEAMMATE_MODEL="sonnet"
tmux new-session -s dev-squad
claude --teammate-mode split-panes
```

Same roles, same governance hook, same ownership — agents run concurrently in their own panes and use
the mailbox to escalate (e.g. developer → architect for a contract change). Tmux: `Ctrl+B` then arrows
to switch panes, `Z` to zoom, `[` to scroll. Treat as experimental; the governance hook is your
safety net either way.

---

## Development skills (`.claude/skills/`)

| Skill | Use it to |
|-------|-----------|
| `kickoff` | Bootstrap a new project from this template and start Explore |
| `tdd` | Drive a red-green-refactor loop (tester → developer → reviewer) for a task |
| `review-gate` | Run the pre-commit quality + security gate (reviewer + `/code-review` + `/security-review`) |
| `changelog` | Maintain `CHANGELOG.md` (Keep a Changelog) and keep docs current |
| `ship` | Build, verify (`/run`, `/verify`), and deploy via Ops + `deployment-agent` |

These delegate to the EPCC plugin's specialist agents (`test-generator`, `security-reviewer`,
`documentation-agent`, `deployment-agent`, `system-designer`, …) and Claude Code's built-in skills
rather than duplicating them.

---

## Prerequisites

- The **`epcc-workflow`** plugin (provides `/epcc-*`, `/prd`, `/trd` and the specialist agents). It is
  declared as a **project dependency** in `.claude/settings.json` via `extraKnownMarketplaces` +
  `enabledPlugins`, so Claude Code knows to resolve it from the `aws-claude-code-plugins` marketplace
  when the project is opened. Approve the install/trust prompt on first run. (If your machine already
  has it installed globally, that copy is used.)
- `python3` available (the governance hook is stdlib-only Python).
- `tmux` only if you use agent-teams mode.

## Conventions

- Keep changes small and contract-driven. Every task names the contract it satisfies.
- Leave the tree building and the tests green at each handoff.
- Never commit secrets; reference them from the platform secret store.
- Stop at the human review gate after Explore, after Plan, and before Commit.
