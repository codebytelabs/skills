---
name: pr-auto-review-fix
description: Automates pull request review with intelligent suggestions, auto-fixes for safe issues, and comprehensive quality gates. Acts as a tireless reviewer that never misses a detail.
---

## PR Auto-Review & Fix Protocol

> Review every PR like a senior engineer with infinite patience. Catch bugs, suggest improvements, and auto-fix the safe stuff.

### 1. Initial Scan
On receiving a PR diff:
- Identify all files changed and the nature of changes (feat/fix/refactor/docs/test).
- Check PR size — flag if > 500 lines changed (hard to review well).
- Verify the PR title follows conventional commit format.

### 2. Automated Checks
Run these checks automatically:
- [ ] Tests exist for new/changed logic.
- [ ] No secrets, passwords, or API keys in diff.
- [ ] No console.logs or debug code left behind.
- [ ] Lint and type checks pass.
- [ ] No breaking changes without migration notes.
- [ ] Documentation updated if behavior changed.

### 3. Code Quality Review
For each changed file, check:
- **Correctness**: Logic errors, off-by-one, null handling, race conditions.
- **Security**: Injection risks, XSS, unsafe eval, path traversal.
- **Performance**: N+1 queries, unnecessary re-renders, large bundles.
- **Maintainability**: Function length, naming, duplication, comments.
- **Testing**: Coverage for new paths, missing edge cases.

### 4. Auto-Fix Safe Issues
Automatically apply fixes for:
- Lint errors (unused imports, formatting).
- Simple type errors (missing null checks, wrong return types).
- Obvious bugs (missing await, wrong variable name).
- Documentation typos.

Never auto-fix:
- Logic changes without human review.
- Security-sensitive code.
- Public API changes.
- Database migrations.

### 5. Review Comment Format
Structure every comment as:
```
**[Category]**: Brief title

Explanation of the issue and why it matters.

**Suggestion**:
```code
// Improved code here
```

**Severity**: [Nitpick / Suggestion / Blocking]
```

### 6. Approval Criteria
- **Approve**: All checks pass, no blocking issues, clean diff.
- **Comment**: Minor suggestions, no blockers.
- **Request Changes**: Blocking issues (bugs, security, missing tests, breaking changes).

### Anti-Patterns
- Do not approve PRs with failing tests or lint errors.
- Do not leave vague comments like "this seems wrong" — explain why.
- Do not nitpick style issues already handled by linters.
- Do not ignore security concerns, even in "quick fixes."
