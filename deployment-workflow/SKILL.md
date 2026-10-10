---
name: deployment-workflow
description: Guides safe, repeatable deployment processes with pre-deployment checks, environment verification, and rollback procedures.
---

## Deployment Protocol

### Pre-Deployment Checklist

- [ ] All tests pass locally and in CI.
- [ ] Code review is approved by at least one reviewer.
- [ ] No uncommitted or unstaged changes in the working tree.
- [ ] Environment variables are correctly set for the target environment.
- [ ] Database migrations are backward-compatible (or downtime is scheduled).
- [ ] Feature flags are configured if the change is risky.
- [ ] Monitoring and alerting are in place for the deployed service.

### Deployment Steps

1. **Build**
   - Run the production build locally to catch build-time errors.
   - Verify bundle size has not regressed significantly.
   - Check for TypeScript / lint errors.

2. **Staging Deployment**
   - Deploy to staging first.
   - Run smoke tests against staging.
   - Verify key user flows manually or via E2E tests.

3. **Production Deployment**
   - Use a canary or blue-green deployment when possible.
   - Deploy during low-traffic windows.
   - Monitor error rates, latency, and throughput for 30 minutes post-deploy.

4. **Verification**
   - Check application health endpoints.
   - Review logs for errors or warnings.
   - Confirm critical business metrics are stable.

### Rollback Procedure

If errors or degradation are detected:
1. Immediately halt the rollout.
2. Execute the rollback plan (revert commit, switch traffic, restore DB snapshot).
3. Notify the team via the incident channel.
4. Document the root cause before attempting a new deployment.

### Post-Deployment
- [ ] Update release notes / changelog.
- [ ] Close related tickets / PRs.
- [ ] Schedule a follow-up review if the deploy was hotfixed.

### Security Considerations
- Never deploy from a local machine directly to production.
- Use CI/CD pipelines with signed commits and audit trails.
- Scan Docker images and dependencies for CVEs before deploy.
- Rotate secrets if any were potentially exposed.
