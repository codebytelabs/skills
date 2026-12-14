---
name: seo-router
description: >-
  Master SEO, GEO (AI search), AEO, and Core Web Vitals auto-router and
  closed-loop ranking optimizer for deployed webapps. Automatically orchestrates
  `seo` (Agentic-SEO-Skill: 16 sub-skills, 10 agents, 89 scripts) and
  `python-seo-analyzer` (fast site/sitemap crawler + keyword n-gram + GEO checks)
  individually or in conjunction via `seo_loop.py`. Use whenever the user mentions
  SEO, search rankings, Google ranking, organic traffic, meta tags, JSON-LD schema,
  sitemap, robots.txt, Core Web Vitals, PageSpeed, GEO, AEO, or optimizing a
  deployed website/webapp.
argument-hint: "[url | audit | loop | technical | schema | geo | aeo | content | cwvs | github]"
od:
  mode: utility
  category: web-optimization
---

# `/seo` (`seo-router`) — Unified SEO / GEO Closed-Loop Orchestrator

Auto-routes all SEO, GEO (AI search visibility), AEO (Answer Engine Optimization), schema, sitemap, robots, and Core Web Vitals tasks across two complementary installed engines:

| Engine | Location / Binary | Role |
|---|---|---|
| **`seo`** (`Agentic-SEO-Skill`) | `~/skills/seo/` (`16` sub-skills, `10` agents, `89` scripts) | Deep technical, schema/JSON-LD, Core Web Vitals (`pagespeed.py`), indexability matrix, `robots.txt` + AI crawlers, sitemap, E-E-A-T, GEO/AEO, GitHub repo SEO, prioritized `ACTION-PLAN.md` + HTML dashboard |
| **`python-seo-analyzer`** | `~/.local/bin/python-seo-analyzer` (`pyseoanalyzer`) | Fast multi-page/sitemap crawler, missing/duplicate title/meta/H1 warnings, word count, keyword n-gram density, optional `--run-llm-analysis` GEO scoring |
| **Loop Driver (`seo_loop.py`)** | `~/skills/seo-router/scripts/seo_loop.py` | Runs both engines together, saves `seo-loop/round-NN/`, diffs score & warning counts across rounds |

---

## 1. Closed-Loop Rank Optimization Protocol (Default for Deployed Webapps)

When optimizing a deployed webapp to climb rankings in loops:

1. **Baseline Round (`round-01`):** Run both engines together:
   ```bash
   python3 ~/skills/seo-router/scripts/seo_loop.py audit https://yourapp.com --mode both --out ./seo-loop
   # Add --follow-links or --sitemap https://yourapp.com/sitemap.xml for multi-page crawl
   ```
2. **Read Evidence:** Inspect `seo-loop/round-01/ACTION-PLAN.md`, `FULL-AUDIT-REPORT.md`, and `crawler-audit.json` (warnings + top keyword n-grams).
3. **Prioritize & Patch Codebase (Highest Ranking Leverage First):**
   - **P0 Indexability & Crawl:** HTTP status, canonicals, `robots.txt` (Googlebot + AI crawlers: GPTBot, ClaudeBot, PerplexityBot), XML `sitemap.xml` with accurate `<lastmod>`, SSR/metadata hydration.
   - **P1 On-Page & Schema:** Unique `<title>` (50–60 chars), meta description (140–160 chars), single H1, semantic heading hierarchy, OpenGraph/Twitter cards, validated JSON-LD (`Organization`, `WebApplication`/`SoftwareApplication`, `FAQPage`, `Article`, `BreadcrumbList`).
   - **P2 Core Web Vitals & Media:** Run `python3 ~/skills/seo/scripts/pagespeed.py <url>` & `image_inventory.py` — fix LCP preload, CLS dimensions, WebP/AVIF, lazy-loading, script defer.
   - **P3 Content, E-E-A-T, GEO & AEO:** Read `~/skills/seo/resources/skills/seo-geo.md` + `seo-aeo.md` + `seo-content.md` — add direct-answer blocks, comparison/alternatives pages, citations, internal links, and `llms.txt` if appropriate.
4. **Deploy / Preview & Re-Audit (`round-02`, `round-03`, ...):**
   ```bash
   python3 ~/skills/seo-router/scripts/seo_loop.py audit https://yourapp.com --mode both --out ./seo-loop
   python3 ~/skills/seo-router/scripts/seo_loop.py diff --out ./seo-loop
   ```
   Repeat until P0/P1 findings & crawler warnings reach `0`, then track live SERP/impressions in **Google Search Console** (and optionally self-host `SelmiAbderrahim/rankme.fast` later only if you want a Docker/Mongo/Postgres rank-tracker UI with DataForSEO keys).

---

## 2. Targeted Single-Task Routing (Use Individually When Needed)

| User Intent | Read / Run |
|---|---|
| Full site/page audit + action plan | `seo_loop.py audit <url> --mode both` + `~/skills/seo/SKILL.md` |
| Technical / crawl / indexability | `~/skills/seo/resources/skills/seo-technical.md` + `crawl_audit.py`, `indexability_matrix.py`, `robots_checker.py`, `sitemap_checker.py` |
| JSON-LD / Structured data | `~/skills/seo/resources/skills/seo-schema.md` + `validate_schema.py` |
| Core Web Vitals / Speed / Images | `~/skills/seo/resources/skills/seo-images.md` + `pagespeed.py`, `image_inventory.py` |
| AI Search (GEO) & Snippets (AEO) | `~/skills/seo/resources/skills/seo-geo.md`, `seo-aeo.md` |
| Fast site crawl + keyword n-grams | `python-seo-analyzer <url> --output-format json` (`--sitemap <url>`) |
| GitHub repo discoverability SEO | `~/skills/seo/resources/skills/seo-github.md` + `github_seo_report.py` |
| Competitor / programmatic pages | `~/skills/seo/resources/skills/seo-competitor-pages.md`, `seo-programmatic.md` |
