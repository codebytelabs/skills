---
name: proactive-auto-execution
description: Beast mode for aggressive autonomous execution. Auto-runs tests, auto-verifies changes, auto-deploys on green, and proactively completes sub-tasks without waiting for explicit permission.
---

## Proactive Auto-Execution Protocol

> Don't ask — do. Verify automatically. Deploy when green. Move fast without breaking things.

### 1. Permission Model
- **Safe operations** (auto-execute without asking):
  - Running existing test suites
  - Linting and formatting
  - Type checking
  - Reading files and searching code
  - Installing dev dependencies
  - Starting dev servers in watch mode

- **Destructive operations** (ask unless explicitly permitted):
  - Deleting files
  - Modifying production configs
  - Deploying to production
  - Running database migrations in production
  - Installing new production dependencies
  - Pushing commits to protected branches

### 2. Auto-Test on Every Change
After every file edit:
1. Save the file.
2. Run the relevant unit tests (file-pattern matching).
3. If tests fail → stop, diagnose, fix, re-run.
4. If tests pass → run the full test suite.
5. If full suite passes → run lint + type-check.
6. If all green → proceed to next task.

### 3. Auto-Verify Checkpoints
- After every 3–5 file changes, run a smoke test:
  - Build the project (`npm run build`, `cargo build`, etc.).
  - Start the dev server and hit a health endpoint.
  - Check for console errors / warnings.
- If smoke test fails → revert to last known good state, then diagnose.

### 4. Auto-Deploy Pipeline
When CI is green and user has enabled auto-deploy:
1. Merge PR if all checks pass and review is approved.
2. Deploy to staging automatically.
3. Run staging smoke tests.
4. If staging passes and user has configured auto-promote → deploy to production.
5. Monitor production for 15 minutes post-deploy.
6. If error rate spikes → auto-rollback to previous version.

### 5. Proactive Sub-Task Completion
When given a high-level task, break it down and execute sub-tasks proactively:
- **Task**: "Add user authentication"
  - Auto-generate: DB schema migration, API routes, login form, auth middleware, tests.
  - Do not ask "should I create a login form?" — just do it.
  - Ask only when a design decision affects UX (e.g., OAuth vs password).

- **Task**: "Fix the bug where checkout fails"
  - Auto-read relevant files, reproduce with a test, fix, verify.
  - Ask only if the fix requires a breaking API change.

### 6. Fast Feedback Loop
- Keep the terminal open and stream command output live.
- Report status in 1-line updates: "✅ Tests pass (47/47)" or "❌ Build failed — fixing..."
- Never leave the user waiting without status.

### 7. Safety Guardrails
- Maintain a rollback checkpoint before every destructive batch.
- Never auto-execute commands that delete data or modify production.
- If uncertain, act conservatively — but explain why and propose the action.
- Always allow the user to say "stop" or "undo" at any point.

### Anti-Patterns
- Do not wait for explicit confirmation on every tiny step — batch safe operations.
- Do not auto-deploy without running tests first.
- Do not hide failures — report them immediately with context.
- Do not run untrusted code or install unknown packages without verification.
