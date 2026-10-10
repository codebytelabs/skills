---
name: debugging-systematic
description: Enforces a systematic, evidence-based debugging methodology to identify root causes quickly and avoid symptom-chasing or over-engineered fixes.
---

## Systematic Debugging Protocol

### 1. Reproduce the Bug
- Identify the exact steps to reproduce the issue.
- Confirm the bug exists in a clean environment (no cached state).
- Document the expected vs. actual behavior.
- Capture error messages, stack traces, and screenshots.

### 2. Isolate the Scope
- Determine which component, file, or function is responsible.
- Use binary search: comment out half the code to narrow the culprit.
- Check recent commits — when did the bug first appear?
- Verify if it is environment-specific (OS, browser, Node version).

### 3. Form a Hypothesis
- Based on evidence, guess the root cause.
- Do not guess randomly — each hypothesis must be testable.
- Consider the simplest explanation first (Occam’s Razor).

### 4. Test the Hypothesis
- Add logging, breakpoints, or temporary asserts to verify.
- Modify one variable at a time.
- If the hypothesis is wrong, discard it and form a new one.

### 5. Implement the Fix
- Apply the minimal change that resolves the root cause.
- Do not add workarounds — fix upstream.
- Ensure the fix does not introduce new bugs.

### 6. Verify the Fix
- Re-run the reproduction steps — the bug should be gone.
- Run the full test suite to catch regressions.
- Test edge cases around the fix.

### 7. Document & Prevent
- Add a regression test that would have caught this bug.
- Update runbooks or docs if the issue was due to a common trap.
- Share findings with the team if the bug was subtle or systemic.

### Debugging Anti-Patterns
- Do not fix symptoms without understanding the root cause.
- Do not sprinkle random console.logs — use structured logging.
- Do not change multiple things at once.
- Do not blame the compiler, framework, or OS without evidence.
- Do not skip writing a regression test.

### Tools & Techniques
- Use debugger breakpoints over print statements when possible.
- Use git bisect for regressions in large codebases.
- Use network / request tracing for distributed bugs.
- Use memory profilers for leaks and CPU profilers for slowness.
