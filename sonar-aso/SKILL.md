---
name: sonar-aso
description: App Store Optimization (ASO) and mobile market intelligence for iOS (App Store) and Android (Google Play) powered by Sonar — keyword research, Apple Search Popularity & difficulty, ASO listing audits (0-100 score), metadata optimization, competitor keyword gaps, top charts, revenue estimates, and review mining. Works via Sonar MCP or keyless free-tier REST API fallback, and pairs with appstore-competitor-scout for unlimited local iOS 1-2 star review mining.
homepage: https://trysonar.app/docs/mcp
license: MIT
metadata:
  source: "trysonar/skills"
  version: "1.1.0"
  user-invocable: "true"
triggers:
  - "aso"
  - "app store optimization"
  - "google play optimization"
  - "aso audit"
  - "aso score"
  - "app store keywords"
  - "play store keywords"
  - "keyword difficulty"
  - "apple search popularity"
  - "app metadata"
  - "app store ranking"
  - "top charts"
  - "app revenue estimate"
  - "sonar"
  - "sonar-aso"
od:
  mode: utility
  category: marketing-creative
---

# Sonar ASO — App Store & Google Play Intelligence

Lean, single-entry skill combining Sonar's live App Store & Google Play workflows with keyless REST fallback.

## 1. Route the Request (Progressive Disclosure)

Load **only** the matching guide in `references/`:

| Intent | Read in `references/` |
|---|---|
| Audit an app listing & get a 0–100 ASO score | `references/aso-audit.md` |
| Find, score, or prioritize keywords | `references/keyword-research.md` |
| Write or optimize Title, Subtitle, Keyword field, Description | `references/metadata-optimization.md` |
| Compare apps, find keyword gaps & competitive landscape | `references/competitor-analysis.md` |
| Scan top charts, movers & rising niches | `references/market-discovery.md` |
| Mine user reviews for complaints & feature requests | `references/review-analysis.md` |
| Estimate app monthly revenue & monetization benchmarks | `references/revenue-analysis.md` |
| Capture reusable `app-marketing-context.md` | `references/app-marketing-context.md` |
| Full MCP tool signatures, tiers & credit costs | `references/tool-reference.md` · `references/tools-registry.md` |

## 2. Data Access (MCP First → Keyless REST Fallback)

1. **If `sonar_*` MCP tools are mounted** (`https://trysonar.app/mcp`): call them directly.
2. **If `sonar_*` MCP tools are NOT mounted in the current session**, call the **free, keyless REST API** (`https://trysonar.app/api/v1`) directly with `curl`:

```bash
# Search apps (ios | android)
curl -s "https://trysonar.app/api/v1/apps/search?store=ios&q=pomodoro&num=10"

# Lookup app metadata & ratings (id = numeric iOS ID e.g. 389801252, or Android pkg e.g. com.spotify.music)
curl -s "https://trysonar.app/api/v1/apps/lookup?store=ios&id=389801252&country=us"

# 0-100 ASO health audit
curl -s "https://trysonar.app/api/v1/apps/aso-score?store=ios&id=389801252&country=us"

# Extract likely target keywords from listing
curl -s "https://trysonar.app/api/v1/apps/extract-keywords?store=ios&id=389801252&max=25"

# Autocomplete keyword suggestions
curl -s "https://trysonar.app/api/v1/keywords/suggestions?store=ios&q=pomodoro&country=us"

# Keyword popularity & difficulty metrics (free tier: 5 keywords/day; q=single or qs=a,b,c up to 25)
curl -s "https://trysonar.app/api/v1/keywords/metrics?store=ios&q=pomodoro"

# Top charts (chart: free | paid | grossing)
curl -s "https://trysonar.app/api/v1/charts/top?store=ios&chart=free&country=us&limit=20"
```

## 3. Tier Guardrails & Free Local Pairing

- **Free keyless tier (per IP/day):** 30 shared calls/day across `apps/search`, `apps/lookup`, `apps/aso-score`, `apps/extract-keywords`, `keywords/suggestions`, `charts/top`; **5 keywords/day** for `keywords/metrics`.
- **Signed-in / paid tiers:** `sonar_keyword_search` (10 credits), `sonar_app_reviews` (1 credit), `sonar_app_revenue` (1 credit), and workspace `rank-tracking` / `weekly-review` / `screenshot-studio` exports (Indie/Agency plan). If a tool reports auth/credits required, tell the user plainly — never ask for or log an API key in chat.
- **Unlimited free iOS review mining fallback:** When the user wants App Store 1★–2★ review complaints without spending Sonar credits, pair with **`~/skills/appstore-competitor-scout/scout.py`** (reads up to 500 iOS reviews free via public Apple RSS/iTunes APIs).

## 4. Operating Rules

1. Always state `store` (`ios` or `android`), `country` (default `us`), and any filters used.
2. iOS uses numeric App Store IDs (`389801252`); Android uses package IDs (`com.spotify.music`).
3. Present revenue and popularity as estimates (note `popularity_source: "apple"` when present) and explain `difficulty_breakdown.beatable` (`difficulty ≤ 30` + `popularity ≥ 40` is the prime indie zone).
4. Never fabricate Sonar metrics if a rate limit or auth gate blocks a call.
