---
name: playwright-testing
description: Guides end-to-end testing with Playwright including test organization, page object models, visual regression, CI integration, and best practices for reliable browser automation.
---

## Playwright Testing Best Practices

### Project Setup
- Initialize with `npm init playwright@latest` or equivalent.
- Store tests in `e2e/` or `tests/e2e/` separate from unit tests.
- Use TypeScript for type safety and autocompletion.
- Configure `playwright.config.ts` for all environments (dev, staging, prod).

### Test Organization
- Group tests by feature or page: `auth/login.spec.ts`, `checkout/flow.spec.ts`.
- Use `test.describe()` for logical grouping.
- Keep tests independent — no shared state between tests.
- Use `test.beforeEach()` for common setup (login, page navigation).

### Selectors
- Prefer user-facing selectors over CSS or XPath:
  1. **Role + Name**: `page.getByRole('button', { name: 'Submit' })`
  2. **Label**: `page.getByLabel('Email address')`
  3. **Placeholder**: `page.getByPlaceholder('Search...')`
  4. **Text**: `page.getByText('Welcome back')`
  5. **Test ID**: `page.getByTestId('shopping-cart')` (last resort)
- Avoid brittle selectors like nested CSS classes or auto-generated IDs.

### Page Object Model (POM)
- Create a POM class for each major page or component:

```typescript
export class LoginPage {
  constructor(private page: Page) {}
  
  readonly emailInput = this.page.getByLabel('Email');
  readonly passwordInput = this.page.getByLabel('Password');
  readonly submitButton = this.page.getByRole('button', { name: 'Sign in' });
  
  async login(email: string, password: string) {
    await this.emailInput.fill(email);
    await this.passwordInput.fill(password);
    await this.submitButton.click();
  }
}
```

### Assertions
- Use web-first assertions that auto-retry:
  - `await expect(page.getByText('Success')).toBeVisible()`
  - `await expect(page).toHaveURL(/dashboard/)`
- Avoid arbitrary `page.waitForTimeout()` — use explicit waits.

### Test Data
- Use isolated test accounts and databases.
- Seed data via API calls before tests, not through UI clicks.
- Clean up after tests using `test.afterEach()` or global teardown.

### Authentication
- Use `storageState` to persist login session across tests:
  ```typescript
  // global-setup.ts
  export default async function globalSetup(config: FullConfig) {
    const page = await browser.newPage();
    await login(page);
    await page.context().storageState({ path: 'auth.json' });
  }
  ```

### Visual Regression
- Use `toHaveScreenshot()` for critical UI components.
- Maintain baseline screenshots in version control.
- Run visual tests in CI with identical OS/browser versions.
- Mask dynamic content (timestamps, random IDs) with `mask` option.

### Network & API
- Mock API responses with `page.route()` for unstable third-party services.
- Verify network requests with `page.waitForRequest()` or `page.waitForResponse()`.
- Block unnecessary resources (analytics, ads) to speed up tests.

### CI Integration
- Run Playwright in CI with `npx playwright test`.
- Use Docker image `mcr.microsoft.com/playwright` for consistent browsers.
- Upload test artifacts (screenshots, videos, traces) on failure.
- Shard tests across multiple workers for parallel execution.

### Performance
- Run tests in headless mode in CI.
- Reuse browser context between related tests.
- Disable animations with `prefers-reduced-motion` in test environment.

### Anti-Patterns
- Do not use `page.waitForTimeout()` — it makes tests slow and flaky.
- Do not write tests that depend on execution order.
- Do not test implementation details — test user-visible behavior.
- Do not skip failing tests without creating a ticket to fix them.
