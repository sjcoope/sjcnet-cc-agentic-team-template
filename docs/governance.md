# Governance — how the team is kept in its lanes

This project uses a **high-governance, role-isolated** agent team. Roles, models, and the EPCC
workflow are summarized in the root `CLAUDE.md`; this document explains the enforcement mechanics
and how to evolve them.

## Why
Automated developers should not be able to quietly rewrite the design they're supposed to implement.
We give each role a narrow, enforced write scope so changes are deliberate, attributable, and
contract-driven — and so two agents never fight over the same file.

## How enforcement works
- **`.claude/governance.json`** — the policy. Maps each role (by the agent's `name`) to the glob
  patterns it may write.
- **`.claude/hooks/governance_guard.py`** — a `PreToolUse` hook on `Write|Edit|MultiEdit|NotebookEdit`.
  It reads the acting subagent's `agent_type` and the target path from the hook payload and returns
  `permissionDecision: deny` when the path is out of that role's scope.
- **`.claude/settings.json`** — wires the hook in.

The hook relies on Claude Code passing `agent_type` (the subagent's name) in the hook payload. The
top-level orchestrator session has no `agent_type`, so the human-in-the-loop is never blocked.

## Defaults (intentionally permissive, tighten as you like)
| Flag in `governance.json` | Default | Effect when true |
|---------------------------|---------|------------------|
| `fail_closed` | `false` | A guard error denies the write instead of allowing it |
| `enforce_for_unlisted_agents` | `false` | Any agent not listed under `roles` gets zero write access |

## Evolving the policy
1. **Adjust write scopes** — edit the `write` globs per role. They ship broad (covering common
   language layouts); trim them to your project's actual `src`/`test` dirs.
2. **Add a role** — add an agent in `.claude/agents/<name>.md`, then add a matching `roles.<name>`
   entry here. The key must equal the agent's `name`.
3. **Glob syntax** — `*` within a segment, `**` across segments, `?` one non-slash char; matched
   against the project-relative POSIX path.
4. **Test a change** without launching a full session:
   ```bash
   CLAUDE_PROJECT_DIR="$PWD" \
   echo '{"tool_name":"Write","agent_type":"developer","tool_input":{"file_path":"'$PWD'/docs/x.md"}}' \
     | python3 .claude/hooks/governance_guard.py   # expect a deny JSON
   ```

## Escalation, not circumvention
When a role is blocked because a contract or design is wrong, it **escalates to the architect**
rather than trying to edit around the boundary. In native-subagent mode this surfaces to the
orchestrator; in agent-teams mode it's a mailbox message to `architect`.
