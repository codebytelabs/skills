---
name: agent-reach
description: >
  Internet eyes for agents — read/search Twitter/X, Reddit, YouTube captions,
  Bilibili, XiaoHongShu, Instagram, Facebook, LinkedIn, V2EX, Xueqiu, RSS,
  GitHub, and clean web pages via Agent Reach CLIs (mostly free, local cookies).
  Auto-use for social research, “what people say”, platform URLs, YouTube/Bilibili
  summarize, Reddit/Twitter search. Complements gstack/agent-browser (limbs).
  NOT for clicking/forms/QA in a real browser, posting/liking, or replacing
  deep-research synthesis. Upstream: https://github.com/Panniantong/Agent-Reach
triggers:
  - twitter / 推特 / x.com / tweet
  - reddit
  - youtube / captions / transcript video
  - bilibili / B站
  - xiaohongshu / 小红书 / xhs
  - instagram / facebook
  - linkedin jobs
  - v2ex / 雪球 / xueqiu
  - “what people say” / social research / 全网调研
  - agent-reach / agent reach
od:
  mode: utility
  category: research
---

# Agent Reach — eyes for the internet

Announce: `[Skill: agent-reach]`

**Capability layer** (select / install / doctor / route). Agent calls upstream
CLIs directly — no wrapper API. Source: [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach).

CLI path: `~/.local/bin/agent-reach` (pipx). Also installed for Claude Code at
`~/.claude/skills/agent-reach/`. This folder is the Cursor/auto-dispatch entry.

## Eyes vs limbs (critical)

| Need | Use |
|------|-----|
| Read tweet / Reddit thread / YT captions / XHS note / clean URL markdown / Exa search | **agent-reach** (this skill) |
| **Watch** a video — on-screen UI, slides, demo, ad hook, screen recording, “what happens at 2:30” | **`watch`** (`~/skills/watch`) — frames + transcript. Transcript-only → yt-dlp here or `watch --detail transcript` |
| Click, fill forms, screenshots, login flows, dogfood UI, E2E | **gstack browse** / `agent-browser` / `cursor-ide-browser` |
| Multi-source research report with citations | **deep-research-agent** + agent-reach for social + **`watch`** when a YouTube/video source needs visual evidence + Brave MCP |

Pairing: Reach gathers text → gstack operates pages when interaction required.

## Before work

```bash
export PATH="$HOME/.local/bin:/opt/homebrew/bin:$PATH"
command -v agent-reach || pipx install "git+https://github.com/Panniantong/agent-reach.git"
agent-reach doctor --json
```

Announce: `using agent-reach, platform X via backend Y`.

## Zero-config quick commands

```bash
curl -sL "https://r.jina.ai/URL"
mcporter call 'exa.web_search_exa(query: "query", numResults: 5)'
gh search repos "query" --sort stars --limit 10
yt-dlp --write-sub --skip-download -o "/tmp/%(id)s" "YOUTUBE_URL"
curl -s "https://www.v2ex.com/api/topics/hot.json" -H "User-Agent: agent-reach/1.0"
```

## Login-backed platforms

Only after user asks. Prefer **alt accounts** (ban risk).

- Twitter: Cookie-Editor → `agent-reach configure twitter-cookies`; set `TWITTER_AUTH_TOKEN` + `TWITTER_CT0` in subprocess for `twitter` CLI — never echo secrets.
- Reddit / FB / IG / XHS: OpenCLI with user-controlled Chrome session, or Cookie-Editor. Do not automate XHS login.

Details / retry chains: [references/](references/) (upstream docs).

| Intent | Doc |
|--------|-----|
| Search | [references/search.md](references/search.md) |
| Social | [references/social.md](references/social.md) |
| LinkedIn | [references/career.md](references/career.md) |
| GitHub | [references/dev.md](references/dev.md) |
| Web / RSS | [references/web.md](references/web.md) |
| Video | [references/video.md](references/video.md) — captions/transcribe; **visual analysis** → stack **`watch`** |

## Apps you build

- **IDE / ADE agents**: yes — CLI + this skill.
- **End-user SaaS backends**: no shared-cookie scraping. Ban risk + ToS. Official APIs or user-local agent sessions only.

## Update

```
Update Agent Reach: https://raw.githubusercontent.com/Panniantong/agent-reach/main/docs/update.md
```

## Standing rules

1. Temp in `/tmp/`; secrets in `~/.agent-reach/` only.
2. Failures → references retry chains.
3. Broad social research → multi-platform parallel, then synthesize.
4. After big jobs: `agent-reach check-update` once.
5. Read-only — never post/like/comment via this skill.
