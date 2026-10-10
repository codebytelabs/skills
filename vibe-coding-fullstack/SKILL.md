---
name: vibe-coding-fullstack
description: Enables one-shot fullstack application scaffolding from a single prompt. Zero-boilerplate setup, hot reload, opinionated defaults, and rapid prototype-to-production pipelines.
---

## Vibe Coding — Fullstack Scaffolding Protocol

> Build entire applications from a single prompt. No setup friction. No configuration hell. Just describe it and ship it.

### 1. Prompt Parsing & Scope Detection
- Parse the user's intent into: **Frontend**, **Backend**, **Database**, **Auth**, **Storage**, **Real-time**, **Deploy**.
- Infer the stack from keywords:
  - "dashboard", "admin" → Next.js + shadcn/ui + Prisma/Supabase
  - "API", "microservice" → FastAPI / Express + PostgreSQL + Redis
  - "mobile app" → React Native / Expo + Firebase / Supabase
  - "landing page" → Next.js / Astro + Tailwind + Framer Motion
  - "real-time", "chat" → Next.js + Socket.io / PartyKit + Redis

### 2. Zero-Boilerplate Project Generation
- Generate the full folder structure in one shot.
- Include all config files pre-wired:
  - `package.json` with exact versions
  - `tsconfig.json` with strict mode
  - `tailwind.config.ts` with design tokens
  - `.env.example` with all required variables
  - `docker-compose.yml` for local dev stack
  - `README.md` with setup instructions and architecture diagram
- Pre-configure linting, formatting, and pre-commit hooks.

### 3. Opinionated Defaults (No Decision Fatigue)
| Layer | Default Choice | Override Trigger |
|-------|---------------|----------------|
| Framework | Next.js 15 (App Router) | "Vue", "Svelte", "Astro" |
| Styling | Tailwind CSS + shadcn/ui | "CSS Modules", "Styled Components" |
| ORM | Prisma + PostgreSQL | "Drizzle", "TypeORM", "MongoDB" |
| Auth | NextAuth.js / Clerk | "Firebase Auth", "Supabase Auth" |
| API | tRPC or Server Actions | "REST", "GraphQL" |
| Deploy | Vercel (frontend) + Railway/Render (backend) | "AWS", "GCP", "Self-hosted" |
| Testing | Vitest + Playwright | "Jest", "Cypress" |

### 4. Hot Reload & Fast Feedback Loop
- Ensure dev server starts with a single command (`npm run dev` or `docker-compose up`).
- Configure HMR for both frontend and backend.
- Add `nodemon` / `tsx watch` for API auto-reload.
- Set up file watching for test auto-run.

### 5. Scaffolding Checklist
- [ ] Project structure generated
- [ ] Dependencies installed and lockfile created
- [ ] Database schema stubbed with migrations
- [ ] Auth flow scaffolded (login / register / logout / middleware)
- [ ] Base layout + navigation component created
- [ ] API routes / tRPC routers stubbed
- [ ] Environment variables documented in `.env.example`
- [ ] Docker Compose for local PostgreSQL + Redis
- [ ] CI/CD workflow pre-configured (GitHub Actions)
- [ ] README with architecture diagram and setup steps

### 6. From Prototype to Production
- After scaffolding, immediately identify the MVP feature set.
- Build core CRUD + auth first (Day 1 ship-able).
- Add polish (animations, error states, loading skeletons) on Day 2.
- Deploy to staging after every major feature.
- Add analytics, error tracking (Sentry), and logging before production.

### 7. Anti-Patterns
- Do not ask the user to choose between 5 ORMs — pick one and let them override.
- Do not generate empty files — every file should have working code.
- Do not skip the README — it is the contract between you and the user.
- Do not require manual database setup — use Docker Compose or Supabase.
