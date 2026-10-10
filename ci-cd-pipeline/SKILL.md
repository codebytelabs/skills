---
name: ci-cd-pipeline
description: Guides CI/CD pipeline configuration with GitHub Actions, testing gates, build optimization, security scanning, and automated deployment practices.
---

## CI/CD Pipeline Standards

### Pipeline Stages
Every pipeline must include these stages in order:

1. **Checkout & Setup**
   - Checkout code with full history (for affected checks).
   - Set up language runtime (Node, Python, Go, etc.) with exact version.
   - Cache dependencies aggressively (node_modules, pip cache, cargo registry).

2. **Lint & Format**
   - Run ESLint / Prettier / Ruff / Black / golangci-lint.
   - Fail on warnings — do not allow PRs with lint errors.
   - Check formatting with `--check` mode; do not auto-fix in CI.

3. **Type Check**
   - Run `tsc --noEmit` for TypeScript.
   - Run `mypy` or `pyright` for Python.
   - Type checking is a required gate before tests.

4. **Unit Tests**
   - Run unit tests in parallel shards when possible.
   - Upload coverage reports to Codecov or Coveralls.
   - Fail if coverage drops below the project threshold.

5. **Build**
   - Build the production bundle / Docker image.
   - Verify the build completes with zero warnings.
   - Run bundle size analysis; flag if size increases > 10%.

6. **Integration Tests**
   - Spin up test DB / Redis / mock services (use Docker Compose or Testcontainers).
   - Run API tests, contract tests, and service integration tests.

7. **Security Scan**
   - Run `npm audit`, `pip-audit`, or `snyk test`.
   - Scan Docker images with Trivy or Snyk Container.
   - Run secret scanning (GitLeaks, TruffleHog).
   - Fail on HIGH and CRITICAL CVEs.

8. **Deploy to Staging**
   - Deploy automatically on every merge to `main`.
   - Run smoke tests against staging environment.

9. **Deploy to Production**
   - Require manual approval or automated canary analysis.
   - Use blue-green or rolling deployment.
   - Monitor for 30 minutes post-deploy before marking success.

### GitHub Actions Best Practices
- Pin action versions to commit SHAs, not tags (security).
- Use reusable workflows for common jobs across repos.
- Set `timeout-minutes` on every job to prevent runaway builds.
- Use concurrency groups to cancel outdated runs on new pushes.
- Store all secrets in GitHub Secrets — never in workflow files.

### Docker in CI
- Build images with layer caching (`cache-from`, `cache-to`).
- Tag images with git SHA and `latest`.
- Push to registry only after all tests pass.
- Scan images before push.

### Deployment Gates
- **Staging**: Automatic, no approval needed.
- **Production**: Require:
  - All CI checks passing
  - At least one code review approval
  - No open security alerts
  - Feature flags ready (if applicable)

### Rollback
- Keep the previous Docker image tagged for instant rollback.
- Maintain DB migration reversibility for 24 hours.
- Document rollback runbook in the repo.

### Monitoring & Alerts
- Send build failure notifications to Slack / Discord / PagerDuty.
- Track pipeline duration — alert if it increases > 20% week over week.
- Log all deployments to an audit trail.

### Anti-Patterns
- Do not deploy directly from a developer's machine.
- Do not skip tests to "fix it faster."
- Do not store secrets in environment variables in workflow files.
- Do not allow pipelines to run indefinitely — always set timeouts.
