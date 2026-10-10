---
name: security-review
description: Enforces OWASP-aligned security checks for code review, input validation, secret management, and common vulnerability prevention.
---

## Security Review Protocol

Apply this protocol to all code that handles user input, authentication, authorization, or sensitive data.

### Input Validation
- [ ] All user inputs are validated on the server, never trust client-side validation alone.
- [ ] Use strict schemas (Zod, Joi, Pydantic, OpenAPI) for API payloads.
- [ ] Reject unexpected fields — do not silently ignore them.
- [ ] Sanitize file uploads: validate MIME type, extension, and size.

### Authentication & Authorization
- [ ] Use established libraries (Passport, Auth0, Clerk, Firebase Auth) — do not roll your own auth.
- [ ] Passwords are hashed with bcrypt, Argon2, or PBKDF2 (not MD5 or SHA1).
- [ ] Implement JWT with short expiry and secure refresh tokens.
- [ ] Enforce principle of least privilege for all API endpoints.
- [ ] Use RBAC or ABAC for resource access control.

### Injection Prevention
- [ ] SQL queries use parameterized statements or ORM — never string concatenation.
- [ ] No eval(), new Function(), or dynamic code execution.
- [ ] Command injection: avoid shell execution; if necessary, use safe APIs with arg arrays.
- [ ] LDAP, XPath, and XML injection risks are mitigated.

### XSS & CSRF
- [ ] All output rendered in HTML is escaped (React does this by default; beware of dangerouslySetInnerHTML).
- [ ] CSP headers are configured to restrict inline scripts.
- [ ] CSRF tokens are used for state-changing operations.
- [ ] Cookies use Secure, HttpOnly, and SameSite=Strict.

### Secrets Management
- [ ] No API keys, passwords, or tokens in source code.
- [ ] Use environment variables or secret managers (AWS Secrets Manager, 1Password, Doppler).
- [ ] Rotate secrets immediately if accidentally committed.
- [ ] Scan repos with tools like GitLeaks or TruffleHog.

### Dependency Security
- [ ] Run `npm audit`, `pip-audit`, or `snyk test` regularly.
- [ ] Pin dependency versions and use lockfiles.
- [ ] Review changelogs before major version upgrades.
- [ ] Remove unused dependencies promptly.

### Logging & Monitoring
- [ ] Never log sensitive data (PII, passwords, tokens, credit cards).
- [ ] Log authentication failures, access denials, and anomalies.
- [ ] Set up alerts for repeated failed login attempts.
- [ ] Maintain audit logs for sensitive operations.

### Rate Limiting & DDoS
- [ ] Implement rate limiting on all public APIs.
- [ ] Use CAPTCHA or proof-of-work for high-risk actions.
- [ ] Protect against replay attacks with nonce or timestamp validation.

### Security Headers
Ensure these headers are present:
- `Content-Security-Policy`
- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY` or CSP frame-ancestors
- `Strict-Transport-Security` (HSTS)
- `Referrer-Policy: strict-origin-when-cross-origin`
