---
name: review-gate
description: Run the pre-commit quality and security gate. Delegates to the reviewer agent, runs /code-review and /security-review, and checks changes against the contracts. Use after tests are green and before the Commit phase. Returns APPROVE or REJECT with actionable findings.
---

# Review gate — quality + security before commit

The gatekeeper step between green tests and a commit.

## Steps
1. Delegate to the **reviewer** agent (read-only across the repo).
2. Run **`/code-review`** at an appropriate effort level for correctness bugs and reuse/simplification findings.
3. Run **`/security-review`** and/or the `security-reviewer` agent for vulnerability scanning (secrets, injection, authz, vulnerable deps).
4. Diff the change against `contracts/` and `docs/architecture.md`. Flag any deviation from the agreed design or any file written outside its owner's lane.

## Output
- **APPROVE** — ready for `/epcc-commit`.
- **REJECT** — itemized findings (file:line, severity, required fix), routed to the developer, or to the architect if the contract itself is wrong.

Do not let this step edit code — it only judges. Fixes go back through the developer.
