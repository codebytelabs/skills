---
name: subagent-driven-development
description: Orchestrates multiple sub-agents for parallel task execution. Delegates specialized work to focused agents while coordinating results, resolving conflicts, and maintaining consistency.
---

## Subagent-Driven Development Protocol

> One brain is good. A team of specialists is better. Delegate, parallelize, synthesize.

### 1. Task Decomposition
When given a complex task, break it into independent sub-tasks:
- Identify **natural boundaries**: frontend vs backend, auth vs database, API vs UI.
- Estimate complexity of each sub-task.
- Group dependent tasks into sequential chains.
- Group independent tasks into parallel batches.

Example: "Build a user profile page"
- Sub-agent A: Database schema + API endpoint
- Sub-agent B: Frontend component + form validation
- Sub-agent C: Unit tests + integration tests
- Run A → then B + C in parallel → then final review

### 2. Sub-Agent Roles
Define clear roles with scope boundaries:
- **Architect**: Designs data models, API contracts, and folder structure.
- **Implementer**: Writes the actual code based on the architect's plan.
- **Tester**: Writes tests, verifies edge cases, runs coverage.
- **Reviewer**: Checks for bugs, security issues, and style violations.
- **Documenter**: Updates README, API docs, and changelogs.

### 3. Context Handoff
When passing work between sub-agents:
- Include the **minimal necessary context** — not the entire codebase.
- Pass a **specification** (interface, expected behavior, constraints).
- Include **examples** of input/output or usage.
- Reference shared files by path, but do not include their full content unless needed.

### 4. Conflict Resolution
When sub-agents produce conflicting output:
- Identify the source of conflict (naming, interface, approach).
- Apply the project's existing conventions as the tie-breaker.
- If no convention exists, choose the simpler/more standard approach.
- Document the decision for future consistency.

### 5. Synthesis & Integration
After sub-agents complete their work:
- Verify that all pieces fit together (imports, types, contracts).
- Run the full test suite to catch integration issues.
- Check for code duplication between sub-agent outputs.
- Ensure consistent naming, error handling, and logging across all files.

### 6. Coordination Patterns

#### Sequential Pipeline
Use when tasks have strict dependencies:
```
Design schema → Build API → Build UI → Write tests → Review
```

#### Parallel Fan-Out
Use when tasks are independent:
```
          ┌→ Build Auth Service
Design →  ├→ Build User API
          ├→ Build Profile UI
          └→ Write Test Plan
                  ↓
            Integration & Review
```

#### Map-Reduce
Use for bulk operations:
- Map: Process each item independently (e.g., migrate 50 files).
- Reduce: Combine results into a summary report or unified output.

### Anti-Patterns
- Do not create sub-agents for trivial tasks (< 5 min of work).
- Do not let sub-agents modify the same file simultaneously.
- Do not lose track of which sub-agent owns which decision.
- Do not skip integration testing after parallel work.
