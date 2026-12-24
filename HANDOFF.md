# Dimension & Weight Integrity — Handoff Log

Session-by-session state. Updated by /log mid-session and /wrap at
session end.

For durable choices, see DECISIONS.md.
For the current work arc, see PLAN.md.
For things that didn't work, see FAILURES.md.

---

## 2026-12-11 — /improve batch (unattended): fresh-clone suite + CI gate

**Branch / worktree:** `claude/improve-2026-12-11` at `C:\Users\mssha\projects\published\dimension-weight-integrity-improve-2026-12-11`. Local commits only: not pushed, not merged.

**Did:** Skipped the class-mismatch test when the gitignored CSV is absent (the suite went 1 failed -> clean on a fresh clone). Added `tests.yml` so CI runs the whole Python suite, not just golden + client-mode. Filled the TBD stack section in CLAUDE.md. Ran ce-code-review: 1 P2 (dangling PLAN reference, fixed by the PLAN.md arc) and 2 P3 (hard-coded skip count, fixed; CSV-gated tests never run in CI, deferred to the PLAN follow-up). Gitleaks: 0 findings in 122 commits and the tree. Published figures re-checked against shipped JSON: unchanged.

**Tests:** CI commands (drift gate, engagement guard, golden 10, client-mode 7) all pass before and after. Full Python suite: baseline 98 passed / 1 failed / 5 skipped on a fresh clone, 104 passed with `data/generated/` copied in; final 98 passed / 6 skipped without data, 104 passed with it. Vitest 45 passed; build clean.

**Needs you:**
- 12 npm advisories (3 moderate, 9 high), all dev-only (`npm audit --omit=dev` clean). Run `npm audit fix` in `frontend/` if you want them gone.
- README Deploy says Cloudflare's Git integration deploys on push; `deploy.yml` also deploys with wrangler. Check the Pages dashboard: if both are live, every push deploys twice.
- `tests.yml` has not run on ubuntu yet. The first PR run is the check; merging is yours.

**Next:** Owner merges the branch after the ubuntu run. Then the PLAN.md follow-up: let the CSV-gated tests run in CI (fixture or DB-free generator).

---

## 2026-12-06 — SESSION CLOSE (wrap): four-system counts merged and live

**Started from:** Branch `feat/four-system-counts` ready, awaiting "merge it".

**Did:** Owner said merge after a Linux golden run. Opened PR #4; golden, client-mode and drift all passed on ubuntu. Merged as `f72016e`; Pages deploy succeeded and main-branch checks re-passed. Live bundle `index-BaGmKdaU.js` matches the local build and contains 48, 43 and 27. Worktree, branch (local + remote) and the temporary `launch.json` preview entry removed.

**State:** Live and correct at dimensions.lailarallc.com. `main` also carries `e5113c3` (PR #5, chargeback label) from another session. The shared checkout `published/dimension-weight-integrity` is still at `de97ad1`, behind origin/main; left untouched.

**Next:** Owner pushes the corrected blog post `gdsn-attribute-errors-retailer-rejection` (48/50, 43/50, all 50 differ at exact compare; no "where the error entered" claim). Optional: fast-forward the shared checkout once no session is using it. The counts were never checked against the production DB — only the extracts.

---

## 2026-12-06 21:30 — /wrap: unsourced claims, retailer names, kit removal (batch rulings)

**Started from:** Job 2: the Walmart SQEP / Surpass citation under the $200 chargeback.

**Did:** PR 5 (merged and deployed tonight by Shawn): the Surpass source (domain no longer resolves) was replaced. The chargeback line now reads as a model assumption ($ per event and events per year are modeled, not a published rate for dimension mismatches); footer Sources cites SPS Commerce "Calculating SQEP Fines by Defect" (no retailer name on the page). Footer (ruling 3) says freight and parcel are computed from physics and published benchmarks and the chargeback cost is a model assumption. New test pins the label and the absence of partner names. 45 frontend + 104 Python tests pass.

**State:** main has PR 5. Local branch `fix/chargeback-assumption-source` deleted, worktree removed.

**Next:** Nothing open from this session.

---

## 2026-12-05 — Four-system export + two counts (branch feat/four-system-counts, NOT merged)

**Did:** Exported all 50 SKUs' warehouse/ERP/GDSN/Shopify values to `frontend/src/data/four_system.json` and added one Portfolio KPI card: published record differs from ERP for **48 of 50**; ERP differs from warehouse measurement for **43 of 50** (tolerance 0.5 lb / 0.5 in). `hero.json` and `all_skus.json` are byte-identical; 27 and 20 unchanged.

**State:** 104 Python + 44 frontend tests pass, golden (10) and build clean, drift gate clean. The new file is stored LF and marked -text so its hash holds on the Linux golden CI. Checked in the browser at 1440 and 375. Awaiting owner's "merge it"; not deployed.

**Open:** The file came from the raw extracts, not the DB (see DECISIONS 2026-12-05). The two counts are not a propagation chain: GDSN is generated from the physical case, not from ERP. The blog post wording needs that.

---

## 2026-07-28 18:31 — SESSION CLOSE (wrap): post-wrap sensitivity deep-dive

**Started from:** First wrap had closed the session at `bf980e7` (LTL unit
mismatch fixed, portfolio $17,533 -> $208,311, deployed). User feedback then
reopened work: verify the encoding claim, and measure the revenue-split
assumption instead of asserting it was size-neutral.

**Did:** Three commits after the wrap (`e6ed5c8`, `410fa4f`, `f47c96f`).
`/ce-compound` wrote the unit-mismatch learning to a new `logic-errors/`
category and added a discoverability clause to CLAUDE.md. Measured the revenue
split: not size-neutral — 20 of 50 SKUs carry LTL cost, w spans 5.1x, so even
uncorrelated the total has a 30% SD and across an 80/20 Pareto split the LTL
lane ranges $48K-$548K (portfolio $64.4K-$565K). Rewrote the SENSITIVITY config
block to match the `dtc_parcel_box_in` convention, promoted the band into real
config keys, and added a range line under the headline bound to those keys by
four tests (one self-expiring if the split stops being load-bearing). The guard
caught two real drifts on the way in (sim vs shipped centre; `$64K` vs
`$64.4K`).

**Corrected:** the "committed CSVs break on clone" claim — `data/generated/` is
gitignored; real exposure is a Windows-written file reaching a Linux reader
outside git. Also nearly reported a false layout bug from an unlaid-out
(`innerWidth: 0`) browser tab.

**State:** 76 Python + 42 frontend tests pass, build clean, tree clean, `main`
== `origin/main` at `f47c96f`. Live and verified (asset-hash match).

**Next:** Nothing outstanding here. If real per-SKU volume arrives, measure the
volume/divergence correlation before requoting. Carry to the other open repos
(Void Finder, Spin Rate, Trial vs Repeat): rank parameter risk by
reorder-vs-rescale, and frame-check a finding before implementing it — a
refuter confirms the assertion, not the question. Next `/improve` due
2026-10-25.

---

## 2026-07-27 22:02

**What changed:** Recorded the review pattern that actually works on this project — both wrong published numbers were found by verifying claims against the data, not by reading code.

**Why:** The $20,213 overstatement and the 20-vs-27 KPI both survived multiple careful code reviews. Neither was a code defect a reader could spot; each was a mismatch between what the code computed and what the label or prose claimed. Recomputing the published figures independently from source data caught both in minutes.

**State:** All fixes shipped and verified live. 57 Python + 41 frontend tests pass. Tree clean, main in sync with origin.

**Next:** On the next review pass, start by recomputing every published figure from `data/generated/*.csv` before reading any code.

---

## 2026-07-27 — SESSION CLOSE (wrap)

**Started from:** Stable v1.0.0, deployed, `/improve` overdue since 2026-07-05, no active arc.

**Did:** Three review passes in one session — `/improve` + code review + UI review (12 items), a 35-agent adversarial re-review after the data changed (3 important fixes), then the nice-to-have sweep (10 items). Rebuilt the pipeline twice via throwaway pg16. Two published numbers were corrected: the portfolio total ($20,213 → $17,533) and the class-mismatch KPI (20 → 27). See the two detailed entries below.

**State:** 57 Python + 41 frontend tests pass, build clean, `npm audit` 0. Tree clean, `main` == `origin/main`. Deploy verified live by content-hash match (local build == served asset).

**Next:** Nothing outstanding. Highest-leverage open assumption is one-unit-per-DTC-order (`annual_dtc_orders_per_sku`) — calibrating it against real order composition moves the parcel number more than the box size does. Next `/improve` due 2026-10-25.

---

## 2026-07-27 — Post-change re-review (3 more fixes, incl. a wrong live KPI)

**Started from:** All 12 improvement items shipped and deployed. User asked to re-run improve + code review + UI review now that the data and dbt had changed.

**Did:**
- Ran a 35-agent workflow: 7 review dimensions, every finding adversarially verified, then synthesized. **27 raised → 14 refuted → 13 survived.** Verified the top 3 myself before acting.
- Walked the full chapter flow in the browser: quiz reveal, both paradox toggles (mirror-image behavior confirmed), resolution, portfolio, nav locking, mobile. **All 50 portfolio rows sum to exactly $17,533.48**, matching the hero.
- Fixed 3 important findings (one commit each):
  1. **`skus_with_class_mismatch` published 20; truth is 27.** It counted costly mismatches only — 7 downward class shifts floor to $0 but are real mismatches. Now counted from the freight-class mart; marts rebuilt (throwaway pg16, dbt PASS=47 ERROR=0); exactly one line of `all_skus.json` changed.
  2. **"Red Stag Fulfillment rate index"** removed — config says those rates are a modeled stand-in. Parcel discount now labelled modeled too.
  3. **Portfolio table keyboard access** — headers are real buttons with `aria-sort`, rows focusable with Enter/Space + `aria-expanded`, focus ring added, 3 tests.

**Caveat found and recorded:** `dtc_parcel_box_in` is currently inert — max unit weight is 1.99 lb, so actual parcel weight always dominates the 1.554 lb DIM weight (the param only binds at ~7in). The earlier fix's value was removing the case dimensions, not the specific 6.0.

**Note on tooling:** the Browser pane isn't compositing in this session, so screenshots and synthetic key presses don't work. Keyboard operability was proven instead with real tests (`userEvent.keyboard`), which is durable anyway.

**Then swept all remaining nice-to-haves** (5 more commits, 87824e7..feb8efc): dead import + stale docstring + 2 unused pinned deps removed; 4 unwired PARAMs relabelled REFERENCE ONLY; parcel-box cliff and one-unit-per-order assumption documented in config; NMFC drift guard hardened (now checks the compared expression, branch count, and ordering — verified against 3 sabotaged macros); 5 new tests over all_skus.json; data.ts guards deepened; ERP quiz annotation corrected; cost-driver prose bound to `driver.basis` so copy can't drift from data again.

**Answered along the way — should `dtc_parcel_box_in` change?** No. DIM weight only bills below 12.43 lb/ft³ (1728/139) and these jars run 11.6–24.4, so actual weight correctly wins. It's a cliff: 5in and 6in both yield $9,988; 7in $13,228; 8in $19,372. The shipped number is the conservative floor. Left at 6.0 and documented rather than changed, since moving it without evidence would manufacture cost. The bigger uncertainty is the one-unit-per-DTC-order assumption.

**State:** 57 Python + 41 frontend tests pass, build clean. Commits 185d562, ead74cb, 2652c3f, then 87824e7..feb8efc.

---

## 2026-07-27 — /improve + code review + UI review (12 items fixed)

**Started from:** Stable v1.0.0, deployed. User asked to run improve + code review + UI review together. Concerns: CEO/CFO must get the purpose in ≤30s; unsure of AI-written code quality; do NOT touch the Postgres source-of-truth DB.

**Did:**
- Ran 4 parallel reviewers (correctness, maintainability, testing, security) + manual audit + UI review. Security clean.
- Fixed 12 items across 12 commits (54b114d → f767971). Highlights: restored a pre-existing broken Python baseline (test_data_gen StopIteration), fixed a stale NMFC table asserting wrong physics, removed a whole dead client-side physics layer + rate_tables payload, deduped load logic, added drift-guard + config-sync tests, `npm audit fix` (→0 vulns), pinned requirements.txt, and reworked the hero to lead with a 64px cost number + a "why 4 systems diverge" explainer.
- Verified: Python 51 pass, frontend 38 pass, build clean, npm audit 0, hero checked desktop + mobile.

**Pipeline rebuild (done):** Docker is broken on this machine (memory: crash-loops on stale sockets). Used the documented workaround — native pg16 at `C:\Users\mssha\tools\pg16` on **port 5433**. Created a **throwaway `dwi_rebuild` DB** (to leave the real `cinderhaven` SSOT untouched), loaded the 4 committed raw CSVs, `dbt build` (PASS=47, ERROR=0), re-exported JSON, then dropped the DB and stopped pg16 (it wasn't running before). dbt only sources the 4 raw system tables, so no product_master / Fly DB needed — the rebuild is fully offline from committed CSVs.
- Result: #2 fix realized. Portfolio aggregate `$20,213 → $17,533`. Only `all_skus.json` changed; hero.json untouched (hero unaffected). Data-bound hero now shows $17,533.

**State:** All 12 items + the #2 data regen committed on main (not pushed). Working tree clean. Python 51 + frontend 38 tests green, build clean, 0 npm vulns.

**Next:**
- Redeploy to Cloudflare Pages (the corrected all_skus.json needs to ship).
- Push commits to GitHub (`dc78b12..HEAD`, 13 commits).

---

## 2026-06-05 — First /improve pass complete

**Started from:** Arc done, deployed, tagged v1.0.0. First-ever /improve for live-readiness.

**Did:**
- Full audit: 1 critical, 5 important, 2 nice-to-have findings
- Fixed all 8: vitest CVE (3→4.1.8), meta/OG tags, README live URL, Workers→Pages in 3 files, Vite 8→6 in DECISIONS, latin-only font subsetting (CSS −42%), dep audits clean
- Redeployed to Cloudflare Pages with all fixes live

**State:** Stable. 81 tests pass, build clean, deployed, all docs accurate. No active arc.

**Next:** No active work. Next /improve due 2026-07-05, next dep audit 2026-08-04.

---

## 2026-06-04 — QA, compound, deploy complete — arc done

**Started from:** Code review complete, all 17 findings resolved, 99 tests green.

**Did:**
- Ran `/qa` — browser-tested all 5 chapters, nav locking, mobile viewport, design system compliance. All passed.
- Ran `/ce:compound` (Full + session history) — produced architecture pattern doc at `docs/solutions/architecture-patterns/exact-vs-parameter-split-2026-06-04.md`
- Fixed dead `RateTables` import in `domain.ts` (broke production build, caught by compound's TypeScript reviewer)
- Deployed to Cloudflare Pages (`dimension-weight-integrity.pages.dev`)
- Registered `dimensions.lailarallc.com` custom domain, created CNAME record via Cloudflare API
- Added `docs/solutions/` to CLAUDE.md project files for discoverability
- Updated project-health.md (Tests + code-review now marked "yes")
- Tagged `v1.0.0`, pushed to GitHub

**State:** All 11 workflow steps complete. Deployed and live at `dimensions.lailarallc.com`. Tagged `v1.0.0`.

**Next:** Consider `/improve` for first maintenance pass, and optionally document secondary learnings (discovery narrative pattern, Vitest globals, DIM weight ceiling).

---

## 2026-06-04 — Code review complete, all findings resolved

**Started from:** Implementation complete (U1–U15), all tests passing, pushed to GitHub.

**Did:**
- Ran `/ce:code-review` — 9 reviewer agents dispatched in parallel (correctness, testing, maintainability, project-standards, agent-native, learnings-researcher, adversarial, kieran-python, kieran-typescript)
- Review surfaced 17 findings (0 P0, 7 P1, 9 P2, 1 P3), 5 suppressed below confidence threshold
- Applied 8 safe_auto fixes automatically, then fixed all 8 remaining manual findings
- Key fixes: 3 wrong dbt test assertions corrected, vacuous/inert Python tests rewritten to validate actual data, business parameters extracted from SQL to dbt vars via new `rate_lookup.sql` macro, `as unknown as T` replaced with runtime assertions, DB connection and CHAPTER_ORDER deduplicated, `if True` bug fixed, lookupRate fallback removed, dagster loader hardened
- All 99 tests pass (50 frontend + 49 Python), TypeScript compiles clean, browser preview verified

**Commits this session:**
1. `fix: resolve 17 code review findings — tests, type safety, parameter extraction, deduplication`

**Decisions logged:**
- All business parameters sourced from dbt vars, not hard-coded in SQL
- Runtime type assertions for JSON imports, not `as unknown as T`
- DB connection factory lives in data_gen/shared.py only

**Failures logged:**
- Runtime assertion broke app by assuming all_skus.json is an array (fixed)

**State:** Code review complete. All findings resolved. Pushed to GitHub.

**Next:** Run `/qa` for browser testing, then `/ce:compound` to extract learnings.

---

## 2026-06-04 — Implementation complete (U1–U15)

**Started from:** Plan complete, ready to implement.

**Did:**
- Ran `/ce:work` across two sessions (context compaction between U9 and U10)
- **Session 1 (U1–U9):** Pipeline — data gen, dbt models, cost computation, JSON export
- **Session 2 (U10–U15):** Frontend scaffold, 4 chapter components (parallel subagents), E2E tests, README
- All 15 implementation units complete and verified
- 99 tests passing: 50 frontend (Vitest) + 36 Python (pytest) + 13 E2E reconciliation
- Browser-verified all 5 chapters end-to-end via preview tools
- Production build passes (`npm run build`)
- Pushed to GitHub on main

**Key implementation details:**
- Hero SKU CHP-0009 overridden with build spec values (21.5 lb, 11.25×8.5×5.25″, 12-count)
- DIM weight uses per-dimension ceiling before computing cubic volume
- Frontend uses import-time JSON from `src/data/` (Pattern A), not fetch from `public/`
- Vitest requires `globals: true` for @testing-library/react cleanup hooks
- Parallel subagent dispatch (U11–U14) used shared-directory mode — worktree isolation unavailable

**Commits this session:**
1. `feat(frontend): add React scaffold with domain logic, formatting, and chapter navigation` (U10)
2. `feat(frontend): add Quiz, Cost Reveal, Paradox Toggle, and Portfolio views` (U11–U14)
3. `feat: add E2E reconciliation tests, production build verification, and README` (U15)

**State:** Implementation complete. All units done, all tests green, pushed to GitHub.

**Next:** Run `/ce:review` (reviewer ensemble), then `/qa` for browser testing, then `/ce:compound` to extract learnings.

---

## 2026-06-04 — Brainstorm + Plan complete

**Started from:** Scaffolded project with build spec.

**Did:**
- Ran `/ce:brainstorm` → requirements doc at `docs/brainstorms/dimension-weight-integrity-requirements.md`
- Ran `/ce:plan` → implementation plan at `docs/plans/2026-06-04-001-feat-dimension-weight-integrity-plan.md`
- Plan has 15 units (U1–U15), traces R1–R17, covers all 3 flows and 4 acceptance examples
- Doc review applied 2 safe_auto fixes (missing files in Output Structure)
- Doc review surfaced 22 findings — 10 P1 decisions, 2 proposed fixes, 10 P2 decisions, 2 FYI

**Key review findings to address during implementation:**
- Hero SKU CH-MAR-16 doesn't exist in platform (uses CHP-XX-NNN format) — map or create
- product_master lacks ti/hi columns — add to seed or generate synthetically
- JSON location (public/data/) conflicts with import-time loading (needs src/data/)
- 18/50 SKUs have NULL dimensions in seed data — data gen must handle
- Paradox toggle DTC fix worsening, quiz reveal trigger, chapter nav sequencing, portfolio row interaction — all need design decisions during implementation
- dim_weight_lb macro should round each dimension up before computing cubic volume
- Chargebacks context section has incorrect schema claims — verify during U1

**State:** Plan complete. Ready to implement.

**Next:** Run `/ce:work` to begin implementation starting at U1.

---

## 2026-06-04 — Project initialized

**Started from:** New project setup via `/new-project`.

**Did:** Scaffolded repo with state files (CLAUDE.md, PLAN.md,
HANDOFF.md, DECISIONS.md, FAILURES.md). Build spec already existed
at `build_spec_dimension_integrity.md`.

**State:** Foundation in place. PLAN.md arc defined. Ready to
brainstorm.

**Next:** Run `/ce:brainstorm` to challenge and refine the build spec.

---

---

## 2026-07-28 18:11 — SESSION CLOSE (wrap): Tier C fix list

*(Detail below; full journal in the wrap commit body.)*

### Tier C fix list: LTL unit mismatch, UTF-8 IO, UI/doc sweep

**Started from:** Clean tree at `cffdd59`, two strict-xfail tests waiting on
the "LTL priced on a case, not a pallet" defect in PLAN.md.

**Did (4 commits):**

1. `5e6d600` — **UTF-8 IO.** The generator wrote `data/generated/*.csv` with
   the platform default (cp1252 on Windows), so "Mango Jalapeño Salsa" held a
   lone `0xf1` byte that failed to decode anywhere defaulting to UTF-8 —
   including `load_csvs_to_raw`, the production loader. Every CSV/JSON read and
   write is now explicit; the four local CSVs were transcoded in place. Two
   guards added, both verified against the pre-fix bytes.

2. `879bb40` — **The LTL fix, and the recorded diagnosis was wrong.** See
   PLAN.md for the full correction. Short version: `per_unit_delta` is $/case
   and was multiplied by a *pallet* count. The fix list said to reprice onto a
   pallet weight and generate a `ti`/`hi` field; but LTL bills per
   hundredweight, so `cases_per_pallet` cancels out and `per_unit_delta` was
   already right. Only the multiplier was wrong. Annual cases are now derived
   ($25M ÷ 50 SKUs ÷ `wholesale_price_per_unit` $3.84 ÷ `case_pack_qty`),
   replacing two unsourced pallet counts with one sourced price.
   **Hero $654.28 → $4,865.89. Portfolio $17,533.48 → $208,310.87.**
   Rebuilt offline via throwaway pg16 (dbt PASS=47 ERROR=0); rows reconcile to
   the aggregate to the cent, no negatives, class-mismatch KPI still 27.

3. `804ed91` — **UI.** Content width 900→1200px and body 620→660px per the
   Lailara contract. Both status pills failed AA at 12px (4.02:1 and 2.53:1);
   fixed to 6.18:1 and 5.33:1. Synthetic-data disclosure moved from the footer
   up beside the headline stat.

4. `f0f5903` — **Docs.** Three stale references corrected.

**Two review claims that did not survive checking:**
- *"All four committed CSVs break any Linux/macOS checkout."* `data/generated/`
  is gitignored and was never committed — a fresh checkout has no CSVs at all.
  The encoding fix is still right, but the stated blast radius was not.
- *"Status pills should use HK-5 text on HK-35."* That measures **3.03:1**,
  worse than the 4.02:1 white it would replace. Darkening the fill to HK-25
  and keeping white text is what actually resolves it.

**State:** 72 Python + 42 frontend tests pass, build clean, tree clean.
Verified live at 1440px and 375px — no horizontal scroll, pill contrast
confirmed from computed styles, cost line reads
"$0.39/case × 10,851 cases/yr = $4,231.89/yr".

**Then:** Pushed all 9 commits and confirmed the deploy. `npm run deploy`
failed (wrangler OAuth expired, non-interactive shell) but proved redundant --
the Pages project is Git-connected and had already shipped the push. Verified
live: served asset hash matches the local build, bundle contains 208310.87 /
cases/yr / 10851 and zero occurrences of 17533.48 or "pallet shipments".
Documented that deploy path in the README and wrangler.jsonc (`6a59181`).

**State:** 72 Python + 42 frontend tests pass, build clean, tree clean,
`main` == `origin/main` at `6a59181`. Live and correct.

**Next:** Nothing outstanding. Largest remaining soft spot is the even revenue
split across 50 SKUs (`annual_wholesale_revenue_per_sku`) -- real per-SKU
velocity would redistribute the portfolio total without much changing its
size. Next `/improve` due 2026-10-25.

## 2026-12-17 19:11

**What changed:** `data_gen/shared.py` now load secrets from this repo's gitignored `.env` (PR #14).

**Why:** Secrets come from the repo's own `.env`, never from Windows variables (global CLAUDE.md, 2026-12-17). CI and live apps keep their own secrets.

**State:** This repo uses its own database login, so today's superuser rotation did not touch it; one script was proven to connect from `.env` alone.

**Next:** Nothing open from this change.

---

## 2026-12-20 16:13

**What changed:** frontend npm audit 13 findings to 0, lockfile only (PR #16, de966d7)

**Why:** OPEN-ITEMS #37: dev-only findings, 1 critical (vite).

**State:** Deployed. Built dist is byte-identical, so live serves the same hashed assets; checked at 375 with no console errors.

**Next:** Nothing open from this change.

---

## 2026-12-20 16:51

**What changed:** README names the Actions workflow as the deploy path (PR #18, aa2cdfd)

**Why:** OPEN-ITEMS #36: it said the Cloudflare Git integration deploys.

**State:** Wording only; the README-only push skips the deploy workflow by design.

**Next:** Nothing open from this change.

---

## 2026-12-21 12:24

**What changed:** pytest 8.4.2 to 9.0.3; `permissions: contents: read` in every workflow that lacked it.

**Why:** OPEN-ITEMS #74 and #75. PYSEC-2026-1845; the workflows now say how little access their token needs.

**State:** No app code or figure changed.

**Next:** Nothing open from this change.

---

## 2026-12-23 23:06

**What changed:** Voice v3 replaces the Economist style bullet.

**Why:** Shawn approved voice v3 on 2026-12-23; it replaces the Economist voice.

**State:** `CLAUDE.md` only; no code or figure changed.

**Next:** Nothing open from this change.

---
