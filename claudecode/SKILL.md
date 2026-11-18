---
name: claudecode
description: >-
  Delegate tasks to Claude Code CLI running locally on the user's machine.
  Uses the local Claude Code environment, hooks, and model endpoints (FreeLLMAPI).
  Trigger with /claudecode or "run in claude code", "use claudecode agent", "delegate to claude code".
triggers: "/claudecode", "claude code", "claudecode", "run with claude code", "delegate to claude code"
od.mode: utility
od.category: agents
---

# Claude Code Agent Delegate (`/claudecode`)

Invokes the local `claude` CLI agent installed on the user's Mac to perform tasks autonomously using your configured FreeLLMAPI endpoint and local toolset.

## Capabilities
- Executes shell, file read/write, code search, and edits directly via local Claude Code.
- Uses configured models (`claude-sonnet-4-5` or configured router slots) through FreeLLMAPI (`http://localhost:3001`).
- Preserves local agent memory and execution environment.

## Usage

When the user specifies:
```
/claudecode <task instructions>
```
or asks to run something with Claude Code:

### Execution Modes

1. **Non-interactive one-shot run (Default for agents):**
   ```bash
   claude -p "<task instructions>"
   ```

2. **Run in target workspace:**
   ```bash
   claude -p --add-dir <workspace_path> "<task instructions>"
   ```

3. **Autonomous plan/edit mode:**
   ```bash
   claude --permission-mode bypassPermissions -p "<task instructions>"
   ```

4. **Interactive terminal mode:**
   If the user is in an interactive shell or Windsurf terminal:
   ```bash
   claude
   ```

## Configuration Reference
- **Binary:** `/Users/vishnuvardhanmedara/.nvm/versions/node/v22.20.0/bin/claude`
- **Config:** `~/.claude/settings.json`
- **Gateway:** FreeLLMAPI (`http://localhost:3001`)
- **API Key:** Managed in `~/.claude/settings.json`
