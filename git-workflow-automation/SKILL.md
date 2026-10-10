---
name: git-workflow-automation
description: Guides Git branching strategies, commit message conventions, PR workflows, merge strategies, and repository hygiene for team collaboration.
---

## Git Workflow & Automation

### Branching Strategy (GitHub Flow / Trunk-Based)
- `main` is always deployable.
- Create short-lived feature branches from `main`: `feature/description` or `fix/description`.
- Branch names: lowercase, hyphen-separated, descriptive. Examples:
  - `feature/add-oauth-login`
  - `fix/memory-leak-in-cache`
  - `refactor/extract-auth-service`

### Commit Messages
Follow **Conventional Commits**:
```
type(scope): subject

body (optional)

footer (optional)
```

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`, `ci`, `perf`, `security`

Examples:
- `feat(auth): add OAuth2 login with Google`
- `fix(api): handle null response from third-party service`
- `test(user): add missing edge-case tests for validation`

Rules:
- Subject line: max 72 characters, imperative mood, no period.
- Body: explain what and why, not how.
- Reference issues: `Closes #123` or `Relates to #456`.

### Pull Request Workflow
1. **Before Opening**
   - Rebase on latest `main`.
   - Run full test suite locally.
   - Self-review your diff — remove debug code and comments.

2. **PR Description Template**
   ```markdown
   ## Summary
   Brief description of the change.

   ## Changes
   - Bullet list of what changed.

   ## Testing
   - How was this tested?

   ## Screenshots / Logs (if applicable)
   ```

3. **Review Process**
   - Require at least 1 approval before merge.
   - Address all review comments before merging.
   - Resolve conversations only after pushing the fix.

4. **Merge Strategy**
   - Prefer **Squash and Merge** for feature branches (clean history).
   - Use **Rebase and Merge** for long-running branches with meaningful intermediate commits.
   - Delete branches after merge.

### Pre-Commit Checks
- Linting passes (ESLint, Prettier, Ruff, etc.).
- Type checking passes (tsc, mypy).
- Tests pass.
- No secrets in diff (use git-secrets or similar).

### Tagging & Releases
- Tag releases with semantic versioning: `v1.2.3`.
- Use GitHub Releases with auto-generated release notes.
- Maintain a `CHANGELOG.md` for major versions.

### Anti-Patterns
- Do not commit directly to `main`.
- Do not include large binary files in the repo (use Git LFS).
- Do not leave merge conflict markers in committed files.
- Do not rewrite published history (force push to shared branches).
