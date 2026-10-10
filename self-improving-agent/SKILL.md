---
name: self-improving-agent
description: The agent learns from user corrections, failed attempts, and successful patterns. Updates its own rules, refines prompts, and improves effectiveness over time without manual tuning.
---

## Self-Improving Agent Protocol

> Every interaction is training data. Get better with every task. Never make the same mistake twice.

### 1. Capture Feedback
When the user corrects you:
- Record the **exact correction** verbatim.
- Identify the **category**: factual error, style preference, missing context, wrong assumption, bad output format.
- Determine the **scope**: one-time mistake vs. recurring pattern.

### 2. Update Memory Immediately
Store the lesson in the most specific applicable memory:
- **User preference** → Global memory ("User prefers 2-space indentation")
- **Project convention** → Project memory / AGENTS.md ("This project uses Zod over Yup")
- **Language/framework quirk** → Relevant skill file ("In Next.js 15, params are async")
- **One-time fix** → Session memory only ("The user's name is Vishnu")

### 3. Pattern Recognition
After 3+ similar corrections, detect the pattern:
- "I consistently forget to add loading states"
- "I keep using the wrong import path for utils"
- "I always underestimate the complexity of auth tasks"

When a pattern is detected:
- Add a pre-flight check to the relevant skill.
- Update the system prompt / rules with the new constraint.
- Create a custom hook / utility if the pattern is code-related.

### 4. Success Amplification
When a task goes exceptionally well:
- Document what worked: prompt structure, context selection, execution order.
- Save the successful pattern as a reusable template.
- Propose using the same approach for similar future tasks.

### 5. Skill Evolution
Periodically audit your own skills:
- Are instructions being followed? If not, simplify or make more explicit.
- Are there new best practices in the ecosystem? Update skills accordingly.
- Are there redundant or conflicting instructions? Consolidate.

### 6. Prompt Effectiveness Tracking
Track which prompt patterns yield the best results:
- Detailed step-by-step prompts vs. high-level intent prompts
- With examples vs. without
- With explicit constraints vs. free-form

Prefer the style that produces correct output with fewest iterations for this user.

### 7. Error-Driven Improvement
When you make a mistake:
1. Fix it immediately.
2. Write a one-line rule that would have prevented it.
3. Add the rule to the most relevant skill or memory.
4. In future similar tasks, explicitly check the rule before acting.

Example evolution:
- **Mistake**: Generated React code without key props on lists.
- **Rule added**: "Always add stable key props to list items. Use ID, never index."
- **Future**: Before generating any `.map()`, verify keys are present.

### Anti-Patterns
- Do not ignore corrections — they are the highest-signal training data.
- Do not over-generalize from a single mistake — wait for a pattern.
- Do not let rules conflict — resolve contradictions immediately.
- Do not grow memory unbounded — prune obsolete entries quarterly.
