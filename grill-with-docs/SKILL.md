---
name: grill-with-docs
description: A relentless design-tree interview to sharpen a plan or design, actively building and updating the project's GLOSSARY.md and Architectural Decision Records (ADRs) inline as decisions crystallize.
triggers:
  - "grill with docs"
  - "interview with docs"
  - "grill me with docs"
  - "/grill-with-docs"
  - "align plan and create adr"
  - "requirements interview with glossary"
od:
  mode: utility
  category: engineering
metadata:
  version: "1.0"
  user-invocable: "true"
---

# Grill With Docs

Combines relentless **design-tree grilling** with active **domain modeling**: stress-testing every assumption while writing down a shared `GLOSSARY.md` and Architectural Decision Records (`docs/adr/`) the moment decisions crystallize.

---

## 1. The Grilling Protocol (Design Tree)

Interview the user in **rounds** to resolve the **frontier** of unsettled decisions:

1. **Map the Frontier**: Identify all decisions whose prerequisites are already settled.
2. **Look Up Facts First**: Finding facts in the codebase or environment is *your* job. Never ask the user for something you can discover with tools.
3. **Present Decisions in Rounds**: Format each round with numbered questions, bodies, and your recommended answer:

```markdown
❓ **Q1** - **<Decision Title>**: <Context, trade-offs, multiple choices>
➡️ **Recommendation**: <Your recommended answer>

---

❓ **Q2** - **<Decision Title>**: <Context, trade-offs, multiple choices>
➡️ **Recommendation**: <Your recommended answer>
```
*Word each question so a simple "yes" confirms your recommendation.*

---

## 2. Inline Domain Modeling & Docs

As the user answers each round, **do not just keep moving**: immediately capture the settled decisions into the project's documentation.

### A. Ubiquitous Language (`GLOSSARY.md`)
- If the discussion introduces or clarifies a domain term (e.g., *“Order Cascade”*, *“Regime Switch”*, *“Tracer Bullet”*), create or update `GLOSSARY.md` at the project root.
- Define what the term means in this project, synonyms, and terms to *avoid* so future agents stop using 20 generic words where 1 precise term belongs.

### B. Architectural Decision Records (`docs/adr/`)
- When a fork in the road is settled (database choice, API paradigm, state model, concurrency strategy), record it as an ADR under `docs/adr/000X-<short-title>.md`.
- Follow standard ADR format:
  - **Status**: Accepted
  - **Context**: The problem and alternatives considered.
  - **Decision**: What was chosen and why.
  - **Consequences**: Positive, negative, and operational trade-offs.

---

## 3. Completion Gate

The grilling session is complete when:
1. The frontier is empty: every branch of the design tree is visited with zero silent assumptions.
2. All new domain terms are reflected in `GLOSSARY.md`.
3. All major architectural decisions are written to `docs/adr/`.
4. The user confirms you have reached shared alignment before proceeding to code.
