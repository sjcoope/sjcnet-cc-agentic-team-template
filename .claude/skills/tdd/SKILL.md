---
name: tdd
description: Drive a red-green-refactor TDD loop for a task. Writes failing tests first (via the tester), guides minimal implementation (via the developer), then refactors while keeping tests green. Use when implementing a task from epcc/tasks.md test-first.
---

# TDD — red / green / refactor

Test-first implementation of a single task, respecting team governance.

## Loop

1. **Red.** Delegate to the **tester** agent: write tests that encode the task's acceptance criteria and the relevant `contracts/`. Run them; confirm they fail for the right reason. (Tester writes only under the test dirs.)
2. **Green.** Delegate to the **developer** agent: implement the minimal code under `src/` to make the failing tests pass. No extra scope. (Developer writes only source dirs.)
3. **Refactor.** Developer cleans up duplication and naming while the tester re-runs the suite after each change. Tests stay green.
4. **Gate.** When green and clean, hand to the **reviewer** for the approval gate before Commit.

## Rules
- Tests assert against contracts and acceptance criteria, never against implementation quirks.
- If the contract can't be satisfied as written, stop and escalate to the **architect** — do not bend the test or the contract yourself.
- Backs onto the EPCC plugin's `test-generator` agent for edge-case breadth.
