---
name: plan-before-code
description: Enforces planning, edge-case analysis, and design-before-implementation for all coding tasks to prevent costly rewrites and bugs.
---

## Plan-Before-Code Protocol

Always follow this protocol before writing or editing any code.

### 1. Understand the Request
- Re-read the user prompt carefully.
- Identify the core goal, constraints, and success criteria.
- Ask clarifying questions if the scope is ambiguous.

### 2. Brainstorm & Edge-Case Analysis
- List at least 3 possible approaches.
- For each approach, note pros, cons, and risks.
- Identify edge cases, failure modes, and security implications.
- Consider backwards compatibility and breaking changes.

### 3. Select the Best Approach
- Choose the simplest solution that meets all requirements.
- Prefer minimal, upstream fixes over downstream workarounds.
- Document why the chosen approach was selected.

### 4. Draft an Implementation Plan
- Break the task into small, verifiable steps.
- Identify which files need to change and in what order.
- Plan tests before implementation (TDD mindset).
- Estimate complexity and flag if the plan exceeds reasonable scope.

### 5. Present the Plan to the User
- Summarize the chosen approach in 2–3 sentences.
- List the step-by-step plan with file names.
- Ask for user confirmation before proceeding to code.

**Exception — Product Factory hands-off:** If `product-factory` is active (or user said hands-off / `/ship-product` without `ask-once`), state the plan briefly and **execute without waiting** for approval. `ask-once` mode = one confirmation after spec+plan only.

### 6. Execute Only After Approval
- Do not write code until the user confirms or says "proceed".
- If the user asks to skip planning, note the risk and proceed cautiously.
- Product Factory exception above applies.

### Anti-Patterns to Avoid
- Do not start coding immediately without a plan.
- Do not ignore edge cases or error handling.
- Do not introduce new dependencies without justification.
- Do not refactor unrelated code in the same task.
