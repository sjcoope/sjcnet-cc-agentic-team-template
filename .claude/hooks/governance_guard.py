#!/usr/bin/env python3
"""Role-based file-ownership guard for the agent team.

Wired as a PreToolUse hook on Write|Edit|MultiEdit|NotebookEdit. It reads the
subagent identity (`agent_type`) and the target path from the hook payload on
stdin, then allows or denies the write based on `.claude/governance.json`.

Enforcement model:
  * The top-level orchestrator session has no `agent_type` -> never restricted.
  * A governed agent (its name is a key under `roles`) may only write to paths
    matching one of its `write` globs. Anything else is denied.
  * An agent that is NOT listed is unrestricted unless
    `enforce_for_unlisted_agents` is true.
  * On internal error, the hook fails open (allows) unless `fail_closed` is true,
    so a bug in the guard never bricks a session.

Block mechanism: print a PreToolUse `permissionDecision: deny` JSON object to
stdout and exit 0. See https://code.claude.com/docs/en/hooks
"""
import json
import os
import re
import sys

WRITE_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}


def load_payload():
    try:
        return json.load(sys.stdin)
    except Exception:
        return {}


def project_dir(payload):
    return os.environ.get("CLAUDE_PROJECT_DIR") or payload.get("cwd") or os.getcwd()


def config_path():
    # Prefer the project dir; fall back to this file's repo location.
    pd = os.environ.get("CLAUDE_PROJECT_DIR")
    if pd:
        p = os.path.join(pd, ".claude", "governance.json")
        if os.path.exists(p):
            return p
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.normpath(os.path.join(here, "..", "governance.json"))


def load_config():
    try:
        with open(config_path(), "r") as f:
            return json.load(f)
    except Exception:
        return None


def target_path(tool_name, tool_input):
    if not isinstance(tool_input, dict):
        return None
    if tool_name == "NotebookEdit":
        return tool_input.get("notebook_path") or tool_input.get("file_path")
    return tool_input.get("file_path")


def glob_to_regex(pattern):
    """Translate a gitignore-ish glob to a regex.

    `**`  -> any characters including `/`
    `**/` -> zero or more leading path segments
    `*`   -> any characters except `/`
    `?`   -> one character except `/`
    """
    out = ["^"]
    i, n = 0, len(pattern)
    while i < n:
        c = pattern[i]
        if c == "*":
            if pattern[i:i + 3] == "**/":
                out.append("(?:.*/)?")
                i += 3
                continue
            if pattern[i:i + 2] == "**":
                out.append(".*")
                i += 2
                continue
            out.append("[^/]*")
            i += 1
            continue
        if c == "?":
            out.append("[^/]")
            i += 1
            continue
        out.append(re.escape(c))
        i += 1
    out.append("$")
    return "".join(out)


def matches_any(rel_path, patterns):
    for pat in patterns or []:
        if re.match(glob_to_regex(pat), rel_path):
            return True
    return False


def rel_posix(path, pd):
    try:
        rel = os.path.relpath(os.path.abspath(path), os.path.abspath(pd))
    except Exception:
        rel = path
    return rel.replace(os.sep, "/")


def deny(reason):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": reason,
        }
    }))
    sys.exit(0)


def allow():
    sys.exit(0)


def main():
    payload = load_payload()
    tool_name = payload.get("tool_name", "")
    if tool_name not in WRITE_TOOLS:
        allow()

    agent_type = payload.get("agent_type")
    # Top-level orchestrator / human-driven session: not governed.
    if not agent_type:
        allow()

    cfg = load_config()
    if not cfg:
        # No policy available -> respect fail mode.
        allow()

    roles = cfg.get("roles", {})
    role = roles.get(agent_type)
    if role is None:
        if cfg.get("enforce_for_unlisted_agents"):
            deny(
                f"Agent '{agent_type}' is not a governed role and "
                "enforce_for_unlisted_agents is enabled. No write paths are allowed."
            )
        allow()

    pd = project_dir(payload)
    path = target_path(tool_name, payload.get("tool_input"))
    if not path:
        allow()

    rel = rel_posix(path, pd)
    patterns = role.get("write", [])

    if matches_any(rel, patterns):
        allow()

    owned = ", ".join(patterns) if patterns else "(read-only: no write paths)"
    deny(
        f"Governance: the '{agent_type}' role may not write '{rel}'. "
        f"Allowed paths: {owned}. "
        "If a contract or design file needs to change, escalate to the architect "
        "instead of editing it yourself."
    )


if __name__ == "__main__":
    try:
        main()
    except SystemExit:
        raise
    except Exception as exc:  # fail open unless configured otherwise
        cfg = load_config() or {}
        if cfg.get("fail_closed"):
            deny(f"Governance guard error (fail_closed): {exc}")
        # fail open
        sys.exit(0)
