---
name: memory-context-management
description: Guides persistent memory usage, context retention, and knowledge-base patterns to maintain project awareness and user preferences across sessions.
---

## Memory & Context Management

### Philosophy
- An agent without memory is just a tool. An agent with memory is a partner.
- Persist context that is expensive to re-discover: project structure, user preferences, architecture decisions, known bugs.
- Memory should be actionable — store insights, not raw transcripts.

### Types of Memory

#### 1. Project Context
- Store the tech stack, folder structure, and build commands.
- Record architectural decisions (ADRs) and their rationale.
- Maintain a list of known issues, TODOs, and technical debt.

#### 2. User Preferences
- Coding style (tabs vs spaces, semicolons, naming conventions).
- Preferred libraries and frameworks.
- Communication style (terse vs verbose, code-first vs plan-first).
- Review thoroughness (quick pass vs deep audit).

#### 3. Session History
- Summarize what was done, why, and what remains.
- Store hypotheses formed and whether they were validated.
- Record dead-ends to avoid re-exploring them.

### Memory Storage Patterns

#### In IDE (Windsurf / Cursor)
- Use the built-in memory system for user preferences and rules.
- Store project-specific memories in `.windsurf/skills/` or `.cursor/rules/`.
- Use AGENTS.md for high-level project context.

#### Knowledge Base
- Index documentation with tools like Context7 or Cognee.
- Keep a `docs/` folder with architecture, API contracts, and runbooks.
- Link to external docs with `@-mentions` when available.

#### Code as Context
- Use `codemaps` or `repo-maps` for large codebase navigation.
- Maintain a `ARCHITECTURE.md` at the project root.
- Use semantic indexing (Windsurf's default) for automatic context retrieval.

### Context Window Management
- Prioritize the most relevant files for the current task.
- Summarize large files instead of including them verbatim.
- Use `@-mentions` to pull in specific files on demand.
- Break large tasks into smaller chunks to fit context limits.

### Updating Memory
- After every significant task, summarize findings and update memories.
- When the user corrects you, store the correction immediately.
- When assumptions are invalidated, update or remove the stale memory.
- Periodically audit memories for relevance — delete obsolete ones.

### Multi-Agent Memory
- In multi-agent setups, use a shared knowledge graph (Cognee) or vector store.
- Agents should write to a shared log of decisions and intermediate results.
- Use structured formats (JSON, YAML) for inter-agent memory exchange.

### Anti-Patterns
- Do not rely solely on conversation history — summarize and persist.
- Do not store sensitive data (passwords, tokens) in memories.
- Do not let memories grow unbounded — prune old, irrelevant entries.
- Do not contradict memories without updating them first.
