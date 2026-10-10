---
name: zero-boilerplate-setup
description: Eliminates repetitive project setup. Auto-configures linting, formatting, testing, CI/CD, TypeScript, Tailwind, and auth for any new project with sensible defaults.
---

## Zero-Boilerplate Setup Protocol

> Stop configuring. Start building. Every new project should be runnable in < 2 minutes.

### 1. Detect Project Type
Infer the framework and stack from existing files or user intent:
- `package.json` with `next` → Next.js project
- `package.json` with `react-scripts` or `vite` → React SPA
- `pyproject.toml` / `requirements.txt` → Python (FastAPI / Flask / Django)
- `Cargo.toml` → Rust
- `go.mod` → Go
- No files → Ask user for intent, then scaffold from scratch

### 2. Auto-Configure Tooling (One-Shot)
Generate or update all config files in a single pass:

#### TypeScript / JavaScript
- `tsconfig.json` — strict mode, exact module resolution
- `.eslintrc` / `eslint.config.mjs` — recommended + prettier integration
- `prettier.config.mjs` — single quotes, trailing commas, 100 width
- `vitest.config.ts` — unit test runner with coverage
- `playwright.config.ts` — E2E tests (if web project)

#### Python
- `pyproject.toml` — ruff, black, mypy, pytest
- `.python-version` — pinned Python version
- `pytest.ini` — test discovery and coverage

#### General
- `.editorconfig` — consistent indentation across editors
- `.gitignore` — comprehensive, framework-aware
- `lefthook.yml` or `.husky/` — pre-commit hooks (lint + test + type-check)
- `.github/workflows/ci.yml` — lint → type-check → test → build
- `docker-compose.yml` — local PostgreSQL + Redis (if backend)
- `.env.example` — all required env vars documented

### 3. Dependency Installation
- Install all tooling dependencies with exact versions.
- Pin versions in lockfiles (`package-lock.json`, `poetry.lock`, `Cargo.lock`).
- Add only dev dependencies for tooling — keep production deps minimal.

### 4. Template Injection
Inject starter files that actually work:
- **Next.js**: `app/layout.tsx`, `app/page.tsx`, `app/globals.css`, `middleware.ts`
- **FastAPI**: `main.py`, `routers/`, `models/`, `schemas/`, `tests/`
- **React + Vite**: `src/main.tsx`, `src/App.tsx`, `src/components/`, `src/hooks/`

Each starter file must:
- Compile / run without errors.
- Include a working example (e.g., a todo list, a health check endpoint).
- Be properly typed.
- Follow the project's style conventions.

### 5. Verification
After setup, run:
```bash
# TypeScript
npm run lint && npm run type-check && npm run test

# Python
ruff check . && mypy . && pytest

# Go
go vet ./... && go test ./...
```
All checks must pass before declaring setup complete.

### 6. README Generation
Generate a `README.md` with:
- One-line project description
- Tech stack table
- Setup commands (copy-pasteable)
- Dev server command
- Test command
- Deploy instructions
- Architecture diagram (ASCII or Mermaid)

### Anti-Patterns
- Do not leave config files empty or with placeholder values.
- Do not install tools the project does not need (e.g., Playwright for a CLI tool).
- Do not generate 20 empty folders — generate working starter files.
- Do not skip the README — it is the user's first impression.
