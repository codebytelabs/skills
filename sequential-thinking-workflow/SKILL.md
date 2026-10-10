---
name: sequential-thinking-workflow
description: Enforces multi-step reasoning, hypothesis generation, evidence gathering, and verification before drawing conclusions or implementing solutions.
---

## Sequential Thinking Workflow

### Philosophy
Complex problems cannot be solved in a single leap. Break them down into a chain of thought steps, each building on the last, with room to revise and backtrack.

### The Process

#### 1. Define the Problem
- Restate the problem in your own words.
- Identify what is known, unknown, and assumed.
- Define success criteria and constraints.

#### 2. Decompose
- Break the problem into smaller, independent sub-problems.
- Identify dependencies between sub-problems.
- Estimate complexity for each part.

#### 3. Generate Hypotheses
- Propose at least 2–3 possible approaches or explanations.
- For each hypothesis, list supporting evidence and potential refutations.
- Do not commit to the first idea — explore alternatives.

#### 4. Gather Evidence
- Search docs, code, logs, and tests for relevant data.
- Run experiments or write small test scripts to validate assumptions.
- Consult existing issues, PRs, and commit history.

#### 5. Evaluate & Select
- Score each hypothesis against success criteria.
- Consider second-order effects: maintenance cost, performance, security.
- Choose the simplest viable solution (Occam’s Razor).

#### 6. Draft an Action Plan
- List steps in execution order.
- Identify risks and contingency plans.
- Define how to verify each step.

#### 7. Execute & Verify
- Implement one step at a time.
- Verify each step before moving to the next.
- If a step fails, return to step 3 with new evidence.

#### 8. Reflect & Document
- Summarize what worked, what did not, and why.
- Update memories / docs with lessons learned.
- Write regression tests for bugs discovered during reasoning.

### Revision Policy
- Thoughts are not final. Revisit earlier steps when new evidence arises.
- Mark revised thoughts clearly: "Revising Thought 3: ..."
- Do not stubbornly stick to a disproven hypothesis.

### Tools for Sequential Thinking
- Use the sequential-thinking MCP when available.
- Write reasoning in a scratchpad file (`reasoning.md`) for complex tasks.
- Use checklists to track progress through steps.

### Anti-Patterns
- Do not jump to implementation without a plan.
- Do not ignore evidence that contradicts your hypothesis.
- Do not treat the first working solution as the best solution.
- Do not skip verification — every step must be validated.
