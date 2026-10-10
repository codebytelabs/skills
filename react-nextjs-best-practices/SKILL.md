---
name: react-nextjs-best-practices
description: Enforces modern React and Next.js best practices including App Router, Server Components, caching strategies, and performance optimization.
---

## React & Next.js Best Practices

### Component Architecture
- Prefer **Server Components** by default in Next.js App Router.
- Use **Client Components** only when interactivity (useState, useEffect, events) is needed.
- Keep components small and single-responsibility.
- Co-locate related components, hooks, and tests.

### Data Fetching
- Fetch data in Server Components directly — no need for useEffect + fetch.
- Use `async / await` in Server Components.
- For Client Components, use SWR or TanStack Query for caching.
- Prefer streaming with `Suspense` and `loading.js` for progressive rendering.

### Caching & Performance
- Use `fetch` with `next.revalidate` or `cache: 'force-cache'` wisely.
- Implement `generateStaticParams` for dynamic routes when possible.
- Use React.memo for expensive pure components.
- Lazy-load heavy components with `next/dynamic`.

### State Management
- Start with React built-in state (useState, useReducer, Context).
- Move to Zustand or Jotai only when prop drilling becomes painful.
- Avoid Redux for new projects unless complex middleware is needed.
- Never put non-serializable data in the URL or localStorage.

### Routing & Navigation
- Use the App Router (`app/` directory) for all new projects.
- Use `Link` from `next/link` for client-side navigation.
- Implement proper `not-found.js` and `error.js` boundaries.
- Use `middleware.ts` for auth, redirects, and A/B testing.

### Styling
- Use Tailwind CSS or CSS Modules for scoped styles.
- Avoid global CSS that leaks across components.
- Use `clsx` or `cn` utility for conditional class names.
- Prefer CSS variables for theming over JS-based theme objects.

### Forms & Validation
- Use React Server Actions for form submissions in Next.js.
- Validate with Zod on both client and server.
- Show field-level errors immediately; show global errors on submit.
- Use `useFormStatus` and `useFormState` for progressive enhancement.

### SEO & Metadata
- Export `metadata` object from page layouts.
- Use `generateMetadata` for dynamic titles and OpenGraph tags.
- Implement structured data (JSON-LD) for rich search results.
- Ensure canonical URLs and proper hreflang for i18n.

### Anti-Patterns
- Do not use `useEffect` for data fetching in Server Components.
- Do not mix App Router and Pages Router in the same project.
- Do not put heavy computation in render — use memoization or Web Workers.
- Do not ignore Next.js warnings about large bundle sizes.
