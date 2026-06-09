---
name: kickoff
description: Bootstrap a new project created from this template. Captures the project name, description, and language, scaffolds the workspace, sets up governance, and starts the EPCC Explore phase with the architect. Use once, right after cloning the template into a new project.
---

# Kickoff — initialize a project from the template

Run this once when starting a new project from `cc-agentic-team-template`.

## Steps

1. **Gather basics.** Ask the user (use one batched question set) for:
   - Project name and one-line description.
   - Primary language / runtime (or "decide during Explore").
   - Deployment target (local, container, cloud, app store, etc.).
   - Whether to run in **native subagent mode** (default) or **agent-teams mode** (experimental). See `CLAUDE.md` → Orchestration.

2. **Personalize the repo.**
   - Replace the template README's "Using this template" section with a real project README (top-level `*.md` — orchestrator/architect scope).
   - Set the project name/description in `CLAUDE.md`'s Project section.
   - Adjust `.claude/governance.json` `write` globs if the language uses different source/test dirs than the defaults.
   - Remove `.gitkeep` placeholders from directories as real files arrive.

3. **Confirm the toolchain.** Detect or create the build/test/lint commands and record them in `CLAUDE.md` → Commands so every agent uses the same ones.

4. **Start Explore.** Delegate to the **architect** agent (or run `/epcc-explore`) to produce `epcc/explore.md`. Stop at the human review gate.

5. **Report** what was set up and what the human needs to approve before Plan.

## Notes
- Do not write production code during kickoff — this is setup + Explore only.
- If this is a fresh git repo, offer to make the initial commit after the user approves the scaffold.
