---
name: api-documentation
description: Guides the creation of clear, maintainable API documentation using OpenAPI, docstrings, and developer-friendly examples for every endpoint and public function.
---

## API Documentation Standards

### Philosophy
- Documentation is a contract — it must be accurate and up to date.
- Write docs for the developer using your API, not for yourself.
- Every public endpoint, function, and type must be documented.

### OpenAPI / Swagger
- Maintain an `openapi.yaml` or `openapi.json` at the project root.
- Document every endpoint with:
  - `summary` — one-line description
  - `description` — detailed explanation, business rules, edge cases
  - `tags` — grouping (e.g., Auth, Users, Orders)
  - `parameters` — path, query, header params with types and constraints
  - `requestBody` — schema with required fields and examples
  - `responses` — all possible status codes with example payloads

### Docstrings / JSDoc
Use consistent docstring style for all public functions:

```typescript
/**
 * Creates a new user account.
 * @param email - The user's email address. Must be unique.
 * @param password - Minimum 8 characters, must include a number.
 * @returns The created user object without the password hash.
 * @throws {ConflictError} If the email already exists.
 * @example
 * const user = await createUser('alice@example.com', 'secure123');
 */
```

### Request / Response Examples
- Provide realistic examples for every request body and response.
- Include both success and error examples.
- Use the same examples in tests, docs, and Postman collections.

### Authentication Documentation
- Clearly describe the auth scheme (Bearer, API Key, OAuth2).
- Provide a step-by-step guide for obtaining tokens.
- Document token expiry and refresh flows.
- Include example cURL commands for authentication.

### Error Documentation
- List all possible error codes and their meanings.
- Provide a consistent error response schema:
  ```json
  {
    "error": "ValidationError",
    "message": "Email is required",
    "field": "email",
    "code": "ERR_VALIDATION"
  }
  ```
- Explain retry strategies for rate limits and transient errors.

### Changelog & Versioning
- Use semantic versioning for the API (`/v1/`, `/v2/`).
- Maintain a `CHANGELOG.md` with breaking vs. non-breaking changes.
- Deprecate endpoints gracefully: announce, maintain for 90 days, then remove.

### SDK & Client Generation
- If applicable, auto-generate TypeScript / Python clients from OpenAPI.
- Document how to install and configure the SDK.
- Provide quickstart guides with copy-pasteable code.

### Anti-Patterns
- Do not let docs drift from implementation — auto-generate where possible.
- Do not use internal jargon or acronyms without explanation.
- Do not omit error cases or edge cases.
- Do not require authentication for health-check or public docs endpoints.
