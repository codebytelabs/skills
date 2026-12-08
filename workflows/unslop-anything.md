---
description: Audit, scan, or fix AI-generated UI/UX tells across web and mobile (SwiftUI, UIKit, Compose, Flutter, React Native, React, Next.js, Vue, Svelte, Tailwind) using unslop-anything's 45-rule detector and wiring recorder.
---

# /unslop-anything — UI/UX Anti-Slop Audit & Treatment

Read and follow `~/skills/unslop-anything/SKILL.md`.

## Quick Execution
1. Announce `[Skill: unslop-anything]`.
2. Pick the command matching user intent (`review`, `treat`, `style <material-you|ios-native|monochrome|editorial>`, `scan`, `chart`, `follow-up`).
3. Before any code-only or mixed diagnosis, run the 45-rule detector (no network/deps):
   ```bash
   node ~/skills/unslop-anything/scripts/detect.js <source-dirs> --json
   ```
4. Before `treat` or `style` edits, record all existing routes, links, handlers, and test IDs so nothing breaks silently:
   ```bash
   node ~/skills/unslop-anything/scripts/record.js <paths>
   ```
   After edits, verify with `node ~/skills/unslop-anything/scripts/record.js --check` and re-run `detect.js`.
5. Respect `.unslop-anything/chart.md` if present; never swap one generic aesthetic for another.
