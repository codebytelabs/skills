---
name: domain-name-brainstormer
description: >-
  Generate domain variants and check availability via RDAP + Vercel MCP across
  .com .io .dev .ai .app and more. Use for domain check, TLD availability,
  startup domain, is X.com free, brand domain clearance.
od.mode: design-system
od.category: marketing-creative
triggers: domain name, domain check, domain available, tld check, is .com free, startup domain, brand domain
---

# Domain Name Brainstormer

Announce: `[Skill: domain-name-brainstormer]`

> Clearance + variant generation for brand shortlists.  
> Prefer **RDAP** and **Vercel MCP** — not macOS `whois` (false positives on many TLDs).

## Inputs

- Candidate names (from `brand-naming` or user)
- Preferred TLDs (default: `.com`, `.io`, `.ai`, `.dev`, `.app`)
- Whether alt-TLDs are OK if `.com` is taken

## Variant patterns (optional expansion)

For each stem, optionally try: exact, `getX`, `useX`, `Xhq`, `Xapp`, doubled letter removals — **rank exact brand stem highest**. Do not recommend ugly hacks if a clean alt-TLD exists.

## Availability checks (mandatory order)

### 1. Vercel MCP (when available)

```
check_domain_availability_and_price
names: ["example.com", "example.io", ...]  # max 10 per call
```

Batch in groups of ≤10. Record available / taken / price when returned.

### 2. RDAP batch (always corroborate or fallback)

Use script:

```bash
~/skills/scripts/rdap-check.sh example.com example.io example.ai
```

Or inline:

```bash
for d in name.com name.io; do
  c=$(curl -sL -o /dev/null -w "%{http_code}" "https://rdap.org/domain/$d" --max-time 8)
  case "$c" in
    404) echo "AVAIL  $d" ;;
    200) echo "taken  $d" ;;
    *)   echo "?$c    $d" ;;  # retry 429 — never treat as taken
  esac
done
```

**Rules:**
- `404` ≈ available (screening)
- `200` ≈ registered
- `429` / timeout → retry; **never** mark taken
- Prefer `xargs -P 4` then sequential retry for 429s

### 3. Optional social / prior-art flags

Quick Brave / web search: `"Name" app`, `"Name" software`, GitHub org collision.  
USPTO search only if user asks — label as **risk flag**, not clearance.

Handles (best-effort): check obvious patterns on X/GitHub/Instagram via search — note “unverified live”.

## Output

```markdown
## Clearance matrix
| Name | .com | .io | .ai | .dev | Handles | TM risk | Notes |
|------|------|-----|-----|------|---------|---------|-------|
| … | AVAIL/taken | … | … | … | … | low/med/high | … |

### Recommendation
Primary: **name.tld** — why.
Backup: …
```

## Honest limits

RDAP/Vercel = availability **screening**, not a purchase guarantee or legal opinion. Confirm in registrar checkout before announcing publicly.

## Anti-patterns

- macOS `whois` as sole source  
- Declaring “clear” after one Google hit  
- Choosing a worse name only because `.com` is free
