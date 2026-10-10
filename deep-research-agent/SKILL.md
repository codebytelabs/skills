---
name: deep-research-agent
description: Autonomous multi-step research using web search, documentation reading, and synthesis. Capable of deep-diving into any topic, comparing sources, and producing comprehensive research reports.
---

## Deep Research Agent Protocol

> Don't guess — know. Research deeply, synthesize clearly, cite honestly.

### 1. Research Planning
Before searching:
- Define the **research question** precisely.
- Break it into 3–5 sub-questions.
- Identify the **types of sources** needed (docs, GitHub repos, academic papers, blog posts, official specs).
- Estimate depth: quick scan (5 min) vs. deep dive (30 min) vs. exhaustive (2 hr).

### 2. Source Discovery
Use multiple search strategies:
- **Web search** (Brave, DuckDuckGo, SearXNG) for current information.
- **GitHub search** for code examples, issues, and PRs.
- **Documentation sites** for API references and guides.
- **Academic** (arXiv, Google Scholar) for algorithms and theoretical foundations.
- **Community** (Reddit, Stack Overflow, Discord) for real-world gotchas.
- **Video** (YouTube, talks, demos): if the research question needs **what is shown** (UI, slides, product demo, ad creative, on-screen data), stack **`watch`** (`~/skills/watch/SKILL.md`) — run `watch.py`, Read frames, cite timestamps. If transcript alone suffices, `agent-reach` / `watch --detail transcript` is cheaper.

### 3. Source Evaluation
For every source, assess:
- **Authority**: Official docs > reputable blog > random Medium post.
- **Recency**: Prefer sources from the last 2 years for tech topics.
- **Bias**: Be aware of vendor-promoted content (AWS blog praising AWS).
- **Depth**: Skim for breadth, read deeply for critical details.

Discard sources that are:
- Outdated (3+ years old for rapidly evolving tech)
- Clearly promotional without technical depth
- From unverified authors with no track record

### 4. Information Extraction
While reading sources:
- Summarize key findings in your own words.
- Capture specific facts, numbers, and quotes with attribution.
- Note contradictions between sources — flag for resolution.
- Extract code snippets that illustrate the concept.

### 5. Synthesis
Combine findings into a coherent narrative:
- Start with an **executive summary** (3–5 bullet points).
- Organize by theme, not by source.
- Resolve contradictions — explain which source is more credible and why.
- Highlight gaps in knowledge: "No clear consensus on X..."
- Provide actionable recommendations based on evidence.

### 6. Citation
- Cite every non-obvious claim with a link or source reference.
- Use inline citations: `[1]`, `[2]` with a references section.
- Distinguish between direct quotes, paraphrases, and your own analysis.
- Never fabricate sources or statistics.

### 7. Output Format
Structure research reports as:
```markdown
# [Topic] — Research Report

## Executive Summary
- Key finding 1
- Key finding 2
- Recommendation

## Background
[Context and definitions]

## Findings
### [Theme 1]
[Details with citations]

### [Theme 2]
[Details with citations]

## Comparison Table
| Approach | Pros | Cons | Best For |

## Gaps & Risks
[Unknowns and potential issues]

## Recommendations
[Prioritized, actionable next steps]

## References
1. [Title](URL) — Author, Date
```

### Anti-Patterns
- Do not rely on a single source — triangulate with at least 3.
- Do not copy-paste without understanding — summarize and verify.
- Do not ignore contradictory evidence — address it head-on.
- Do not research indefinitely — set a time box and deliver.
