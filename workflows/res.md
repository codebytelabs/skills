# /res — Reverse-Engineer & Clone a Live SaaS Product

Read and follow `~/skills/reverse-engineering-saas/SKILL.md`.

## Workflow
1. Announce `[Skill: reverse-engineering-saas]`.
2. **Enforce safety first:** Confirm trial/sandbox account & separate browser profile (`references/safety.md`, `references/tools.md`). Never touch production data or notify real users.
3. **Initialize or resume KB:**
   ```bash
   node ~/skills/reverse-engineering-saas/scripts/init-kb.mjs --product "<ProductName>" --git
   ```
   (Or resume existing `re-<product>/` by reading `STATUS.md`, `sandbox/environment.md`, and open `sandbox/ledger.csv` rows.)
4. **Explore & extract:** Map screens, states, flows, business rules (Given/When/Then), data model (`entities/`, `erd.mmd`, `types.ts`), API shapes (`scripts/page/api-shapes.js`), design tokens (`scripts/page/tokens.js`), and launch barriers (`references/barriers.md`). Pair with `reverse-engineer-anything` (`rea`) if JS bundles/binaries/feature flags need technical inspection.
5. **Validate & package:**
   ```bash
   node ~/skills/reverse-engineering-saas/scripts/check-kb.mjs re-<product>
   node ~/skills/reverse-engineering-saas/scripts/build-report.mjs re-<product>
   node ~/skills/reverse-engineering-saas/scripts/pack-kb.mjs re-<product>
   ```
   Deliver `REPORT.html` and the handoff zip (`BUILD.md` — ready for `product-factory`).
