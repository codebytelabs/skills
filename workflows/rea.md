# /rea — Reverse Engineer Anything (`rea-agents@7.2.0`)

Read and follow `~/skills/reverse-engineer-anything/SKILL.md`.

## Workflow
1. Announce `[Skill: reverse-engineer-anything]`.
2. **Route by target:**
   - Electron / ASAR / JS tree: CLI fallback `npx -y rea-agents@7.2.0 analyze-javascript-application <path> --json` (no MCP or Ghidra needed).
   - Native binary / APK / IPA / DMG / firmware / VB6 OCX: use connected `rea` MCP tools or `npx -y rea-agents@7.2.0` CLI with available engines (Hopper, Ghidra, IDA, JADX).
   - Live web app or Linux desktop AgentEnv capture: read `references/environments.md` or `references/desktop-build.md`.
3. For studying a live SaaS product to clone/rebuild UX, business rules, data model, tokens, and launch barriers, pair with `reverse-engineering-saas` (`/res`).
