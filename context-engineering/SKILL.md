---
name: context-engineering
description: Optimizes context window usage through smart loading, compression, masking, and caching. Prevents lost-in-the-middle degradation and ensures the most relevant information is always in scope.
---

## Context Engineering Protocol

> Context is currency. Spend it wisely. The best code is written with the right context, not the most context.

### 1. Context Budgeting
Treat the context window as a finite resource:
- **System prompt + skills**: ~10%
- **Current task description + user message**: ~5%
- **Active files (open in editor)**: ~20%
- **Retrieved relevant files**: ~40%
- **Scratchpad / reasoning / memory**: ~15%
- **Buffer for output**: ~10%

If approaching the limit, compress or evict lower-priority context.

### 2. Smart File Retrieval
Before loading files into context:
- **Search first**: Use grep / fast-context to find relevant symbols, not full files.
- **Chunk strategically**: Load only the relevant function / class + 10 lines of context.
- **Summarize large files**: If a file is > 200 lines, read it in chunks and summarize.
- **Prioritize by relevance**:
  1. Files directly mentioned by the user
  2. Files importing / imported by the current file
  3. Files with similar names or in the same feature folder
  4. Test files for the current feature
  5. Config files (tsconfig, package.json) only if needed

### 3. Avoid Lost-in-the-Middle
LLMs pay more attention to the beginning and end of context. Structure accordingly:
- Place **most critical instructions** at the very start of the prompt.
- Place **current task details** near the end, just before the output request.
- Put **supporting context** (docs, examples) in the middle.
- Use explicit markers: `--- CRITICAL ---` and `--- CURRENT TASK ---`.

### 4. Context Compression Techniques
- **Semantic summaries**: Replace 50 lines of boilerplate with 3 lines of description.
- **Diff-only loading**: When editing, load only the changed lines + surrounding context.
- **Symbol tables**: For large files, load a map of exports instead of implementations.
- **Hierarchical loading**: Load high-level architecture first, drill down on demand.

### 5. Caching & Reuse
- Cache parsed ASTs, dependency graphs, and project structure across turns.
- Reuse summaries of unchanged files instead of re-reading them.
- Maintain a "working set" of files relevant to the current feature.

### 6. Session Hygiene
- Start complex tasks with a fresh, focused context.
- Summarize long conversations every 10 turns: "So far we have done X, Y, Z. Next: W."
- Clear the scratchpad between unrelated tasks.
- Re-read critical files if the conversation has drifted far from them.

### 7. Multi-Agent Context Sharing
When using sub-agents:
- Pass only the **subset of context** each sub-agent needs.
- Use structured messages (JSON, YAML) for handoffs.
- Include a "context debt" note: what the parent agent knows that the sub-agent does not.

### Anti-Patterns
- Do not dump entire files into context when only one function is relevant.
- Do not assume the model remembers details from 20 turns ago — re-state key facts.
- Do not load README, CHANGELOG, and all config files for every task.
- Do not ignore token limits — truncated context silently degrades quality.
