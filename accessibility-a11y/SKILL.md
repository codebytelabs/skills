---
name: accessibility-a11y
description: Enforces WCAG 2.1 AA compliance, keyboard navigation, screen reader support, focus management, and inclusive design patterns for all frontend code.
---

## Accessibility (a11y) Standards

### WCAG 2.1 AA Compliance
All new and modified UI must meet these criteria:

#### Perceivable
- [ ] Color contrast ratio is at least 4.5:1 for normal text, 3:1 for large text.
- [ ] Information is not conveyed by color alone — use icons, labels, or patterns.
- [ ] All images have meaningful `alt` text; decorative images use `alt=""`.
- [ ] Videos have captions and transcripts.
- [ ] Text can be resized up to 200% without breaking layout.

#### Operable
- [ ] All functionality is available from a keyboard (Tab, Enter, Space, Arrow keys).
- [ ] No keyboard traps — users can Tab in and out of all interactive areas.
- [ ] Focus order follows visual order logically.
- [ ] Skip links are provided for repetitive content (navigation, sidebars).
- [ ] No content flashes more than 3 times per second.

#### Understandable
- [ ] Form errors are identified in text, not just color.
- [ ] Form labels are programmatically associated with inputs (`for` / `aria-labelledby`).
- [ ] Language of the page is declared (`<html lang="en">`).
- [ ] Unusual words or abbreviations are explained.

#### Robust
- [ ] Markup validates without errors.
- [ ] ARIA roles, states, and properties are used correctly.
- [ ] Custom components expose correct semantics to assistive tech.

### Keyboard Navigation
- Ensure all interactive elements are focusable (`<button>`, `<a>`, inputs).
- Custom widgets must have `tabindex="0"` and JavaScript key handlers.
- Use `role`, `aria-expanded`, `aria-selected`, `aria-hidden` appropriately.
- Trap focus inside modals and dropdowns while they are open.

### Focus Management
- Visible focus indicators must be present and styled (never remove outline without replacement).
- Focus must move to new content when it appears (modals, toasts, route changes).
- Focus must return to the trigger when a modal or menu closes.

### Screen Reader Testing
- Test critical flows with NVDA (Windows) or VoiceOver (macOS).
- Use semantic HTML first, ARIA only when HTML is insufficient.
- Avoid `role="presentation"` on interactive elements.
- Announce dynamic updates with `aria-live` regions.

### Form Accessibility
- Every input must have an associated `<label>`.
- Use `<fieldset>` + `<legend>` for grouped inputs (radio, checkbox).
- Provide inline error messages linked with `aria-describedby`.
- Use `aria-required="true"` or native `required` attribute.

### Component Patterns

#### Modal Dialog
- `role="dialog"` or `role="alertdialog"`
- `aria-modal="true"`
- Focus trap + ESC to close + return focus on close

#### Dropdown Menu
- `role="menu"`, items have `role="menuitem"`
- Arrow keys navigate, Enter/Space selects, ESC closes
- `aria-expanded` toggles on the trigger

#### Tabs
- Container: `role="tablist"`
- Tabs: `role="tab"`, `aria-selected`, `aria-controls`
- Panels: `role="tabpanel"`, `aria-labelledby`

#### Accordion
- Trigger: `role="button"`, `aria-expanded`, `aria-controls`
- Panel: `role="region"`, `aria-labelledby`

### Testing
- Run automated a11y scans with axe-core, Lighthouse, or Pa11y.
- Include a11y checks in CI (jest-axe for React, cypress-axe for E2E).
- Perform manual keyboard-only testing for every new feature.
- Conduct screen reader walkthroughs quarterly.

### Anti-Patterns
- Do not use `<div>` or `<span>` for buttons — use `<button>`.
- Do not use `outline: none` without a visible replacement.
- Do not rely solely on hover for critical information.
- Do not auto-play audio or video without user control.
