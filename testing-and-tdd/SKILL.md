---
name: testing-and-tdd
description: Enforces Test-Driven Development (TDD) and systematic testing practices for all new features, bug fixes, and refactors.
---

## TDD & Testing Protocol

### Philosophy
- Write tests **before** or **alongside** implementation, never after as an afterthought.
- A feature is not complete until its tests are written and passing.
- Tests are documentation — they must be readable and intent-revealing.

### The TDD Cycle
1. **Red** — Write a failing test that defines the desired behavior.
2. **Green** — Write the minimal code to make the test pass.
3. **Refactor** — Improve the code while keeping tests green.

### Test Types to Write

#### Unit Tests
- Test individual functions / classes in isolation.
- Mock external dependencies (DB, API, filesystem).
- Aim for fast execution (< 100ms per test).

#### Integration Tests
- Test modules interacting with real dependencies.
- Use test databases, stub servers, or Dockerized services.
- Cover API endpoints, data flows, and serialization.

#### E2E Tests
- Test complete user flows via browser automation (Playwright / Cypress).
- Cover critical paths: signup, checkout, key workflows.
- Run in CI, not locally on every save.

### Test Quality Standards
- **Arrange-Act-Assert** structure for every test.
- One assertion per logical concept (may have multiple asserts).
- Descriptive test names: `should_return_404_when_user_not_found`.
- No logic in tests (no loops, conditionals, or complex setup).
- Use factories / fixtures for test data, not hardcoded values.

### Coverage Requirements
- Minimum 80% line coverage for new code.
- 100% coverage for critical paths (auth, payments, security).
- Coverage reports generated in CI.

### Anti-Patterns
- Do not test implementation details (private methods, internal state).
- Do not write tests that pass when the code is broken.
- Do not leave skipped / commented tests in the codebase.
- Do not use sleep() or arbitrary timeouts — use explicit waits.

### Bug Fix Protocol
1. Reproduce the bug with a failing test.
2. Fix the code.
3. Verify the test passes.
4. Check for regressions in related tests.
