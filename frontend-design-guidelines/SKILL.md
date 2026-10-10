---
name: frontend-design-guidelines
description: Provides UI/UX design standards, component design patterns, accessibility requirements, and design system consistency for frontend development.
---

## Frontend Design Guidelines

### Design System Principles
- Maintain a single source of truth for colors, typography, and spacing.
- Use design tokens (CSS variables or Tailwind config) for all visual values.
- Document every component in Storybook or equivalent.
- Ensure components are composable, not configurable with endless props.

### Typography
- Use a maximum of 2–3 font families per project.
- Establish a clear type scale (xs, sm, base, lg, xl, 2xl, etc.).
- Minimum readable font size: 14px (16px for body text on mobile).
- Line height: 1.5 for body text, 1.2 for headings.

### Color & Contrast
- Follow WCAG 2.1 AA standards: minimum 4.5:1 contrast for normal text.
- Never rely on color alone to convey meaning — use icons + labels.
- Support dark mode via `prefers-color-scheme` or manual toggle.
- Limit the active palette to 3 primary + 2 neutral + 1 semantic (success, warning, error).

### Spacing & Layout
- Use a consistent spacing scale (4px base: 4, 8, 12, 16, 24, 32, 48, 64).
- Prefer gap over margin for component spacing.
- Use container queries or max-width wrappers for readable line lengths (60–75ch).
- Ensure touch targets are at least 44x44px on mobile.

### Component Design
- Design mobile-first, then enhance for larger screens.
- Every interactive element must have hover, focus, active, and disabled states.
- Loading states are required for all async actions.
- Empty states should be helpful, not just blank.

### Accessibility (a11y)
- All images must have meaningful `alt` text.
- Use semantic HTML: `<nav>`, `<main>`, `<article>`, `<button>`, not `<div onclick>`.
- Ensure full keyboard navigation for all interactive features.
- Use ARIA attributes only when HTML semantics are insufficient.
- Test with a screen reader (VoiceOver, NVDA) for critical flows.

### Animation & Motion
- Respect `prefers-reduced-motion` — disable non-essential animations.
- Keep transitions under 300ms for responsiveness.
- Use CSS transitions over JS animations for simple effects.
- Never animate layout properties (width, height, top) — use transform.

### Responsive Breakpoints
- Mobile: < 640px
- Tablet: 640px – 1024px
- Desktop: > 1024px
- Use Tailwind defaults or define custom breakpoints in the design system.

### Iconography
- Use a single icon library (Lucide, Heroicons, Phosphor).
- Icons should be SVG, not images or icon fonts.
- Provide text labels alongside icons for clarity (or use aria-label).

### Anti-Patterns
- Do not use px units for font sizes — use rem or the design token scale.
- Do not hardcode colors outside the design token system.
- Do not create one-off breakpoint overrides — extend the system.
- Do not ignore focus rings — style them to match the brand.
