---
name: changelog
description: Maintain CHANGELOG.md in Keep a Changelog format and keep user-facing docs current. Use during the Commit phase, or whenever a notable change lands, to add an entry under Unreleased and to delegate API/reference doc updates to the documentation agent.
---

# Changelog & docs maintenance

Keep the project's history and docs in step with the code.

## CHANGELOG.md (Keep a Changelog)
- File lives at repo root and follows https://keepachangelog.com format with an `## [Unreleased]` section at the top.
- Group entries under: **Added, Changed, Deprecated, Removed, Fixed, Security**.
- One concise, user-facing line per change — describe impact, not implementation.
- On release, rename `[Unreleased]` to the version + date and start a fresh `[Unreleased]`.

## Docs
- For API/reference docs and docstrings, delegate to the EPCC `documentation-agent` so generated docs match the code.
- Narrative/architecture docs live under `docs/` and are the **architect's** to write — route substantive design changes there.

## When to run
- As part of `/epcc-commit`, before finalizing.
- Whenever a change is significant enough that a future reader (or the user) would want to know about it.

This skill runs in the orchestrator session (or via the relevant owner) so it can touch both `CHANGELOG.md` and `docs/`.
