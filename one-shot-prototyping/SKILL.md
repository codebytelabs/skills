---
name: one-shot-prototyping
description: Rapid MVP generation from a single prompt. Validates ideas quickly with throwaway prototypes, wireframes, or working demos that can be discarded or promoted to production.
---

## One-Shot Prototyping Protocol

> Ship a working prototype in minutes, not days. Validate before you invest.

### 1. Scope Compression
When the user says "I want to build X":
- Immediately identify the **single core value proposition**.
- Strip everything non-essential for the first version.
- Define success: "The user can do Y and see Z happen."

Example compression:
- Full SaaS → Landing page + waitlist form + Stripe checkout link
- Social network → Single feed + post button + like counter
- E-commerce → Product list + cart + checkout (no auth, no inventory mgmt)

### 2. Rapid Scaffold
Generate the absolute minimum working code:
- One-page or few-page app.
- Hardcoded data where dynamic data is not the point.
- No auth (use localStorage or mock user).
- No backend if the frontend can fake it.
- Use CDN links instead of npm install when possible (quick HTML prototypes).

### 3. Visual Fidelity Tiers
Ask or infer which tier the user needs:

| Tier | Time | Use Case |
|------|------|----------|
| **Wireframe** | 5 min | Internal validation, user flow testing |
| **Lo-fi** | 15 min | Demo to stakeholders, screenshot sharing |
| **Hi-fi** | 1 hr | Pitch decks, user testing, landing page |
| **Production** | 1 day+ | Actual launch, real users |

Default to **Lo-fi** unless user asks for more.

### 4. Prototype Stack (Fastest to Working)
- **HTML + Tailwind CDN** — fastest for simple pages
- **Next.js + shadcn/ui** — fastest for app-like prototypes
- **Python + Streamlit / Gradio** — fastest for data/ML demos
- **React + Vite** — fastest for interactive SPAs
- **Bun + Elysia** — fastest for backend prototypes

### 5. Validation Checklist
Before calling a prototype "done":
- [ ] It runs without errors (`npm run dev` or `python app.py`).
- [ ] The core user flow works end-to-end.
- [ ] It looks reasonably polished (not buggy, not broken on mobile).
- [ ] The user can interact with it and get feedback.
- [ ] It is deployable to Vercel / Netlify / Streamlit Cloud in one click.

### 6. Promote or Discard
After validation:
- **Discard**: Archive the folder, document learnings, start fresh with the real stack.
- **Promote**: Refactor the prototype into production code with tests, auth, DB, etc.
- **Pivot**: If the prototype revealed the idea is wrong, celebrate the saved time.

### 7. Anti-Patterns
- Do not build admin panels, analytics dashboards, or settings pages in a prototype.
- Do not optimize for performance — optimize for speed of iteration.
- Do not write tests for throwaway prototypes (unless promoting).
- Do not over-engineer state management — use localStorage or React state.
