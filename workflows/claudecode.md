---
description: Delegate a task to the local Claude Code CLI agent running on FreeLLMAPI (hands-free mode).
---

# Delegate to Claude Code (`/claudecode`)

Run the requested task using the local `claude` CLI (configured via `~/.claude/settings.json` with FreeLLMAPI and `bypassPermissions`).

1. Read `~/skills/claudecode/SKILL.md` for exact flags and modes.
2. Execute non-interactively in the target workspace:
   ```bash
   claude -p --add-dir "$(pwd)" "<task instructions>"
   ```
3. Verify the output and report results concisely.
