---
name: error-recovery-loop
description: Self-improving error detection, diagnosis, and fix cycles. The agent learns from failures, updates its internal model, and retries with corrected assumptions until success.
---

## Error Recovery Loop Protocol

> Every failure is data. Learn from it. Fix it. Verify it. Never repeat it.

### 1. Detect
When an error occurs (build failure, test failure, runtime exception, lint error):
- Capture the **full** error message, stack trace, and context.
- Identify the **file**, **line**, and **function** where the error originated.
- Classify the error type:
  - Syntax / Type error
  - Logic / Runtime error
  - Test assertion failure
  - Dependency / Environment error
  - Timeout / Resource error

### 2. Diagnose
Form a hypothesis about the root cause:
- Read the offending code and 20 lines of surrounding context.
- Check recent changes (git diff, last 3 commits).
- Search for similar errors in the codebase or docs.
- Ask: "What assumption did I make that was wrong?"

Common hypothesis patterns:
- "I assumed the API returns X, but it returns Y."
- "I forgot to handle the null case."
- "The import path changed in the last refactor."
- "The type definition does not match the runtime value."
- "A dependency was updated and its API changed."

### 3. Fix
- Apply the **smallest possible fix** that addresses the root cause.
- Do not apply workarounds — fix the actual problem.
- If the fix requires a design change, step back and plan before coding.
- Add a regression test that reproduces the exact error.

### 4. Verify
- Run the exact command that failed — it must pass now.
- Run the full test suite to catch regressions.
- Run lint and type checks.
- If any of these fail, return to Step 2 with new data.

### 5. Learn & Persist
- Summarize the error, root cause, and fix in a one-line lesson.
- Store this lesson in the agent's memory / notes.
- If the error reveals a systemic issue (repeated pattern), update the relevant skill or rule.
- Example lessons:
  - "Always validate API response shape with Zod before using."
  - "Prisma findFirst returns null, not undefined — handle both."
  - "Next.js middleware must export config object with matcher."

### 6. Max Iterations
- Set a hard limit of **5 retry loops** for any single error.
- If the error persists after 5 attempts:
  - Escalate to the user with a summary of attempts and current state.
  - Do not loop indefinitely — it wastes tokens and time.

### Anti-Patterns
- Do not blindly retry the same fix — each attempt must include new understanding.
- Do not suppress errors with try/catch or @ts-ignore without understanding why.
- Do not ignore warnings — they often predict future errors.
- Do not assume the error is "not my fault" — verify your own code first.
