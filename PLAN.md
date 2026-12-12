# Dimension & Weight Integrity — Current Work Plan

The current arc of work. Updated when the arc changes, not every
session. For session-by-session state, see HANDOFF.md.

---

## Current arc: Improvement pass 2026-12-11 (overdue /improve)

**Goal:** Improvement pass: make the Python suite run clean on a fresh clone and gate it in CI.

**Why this arc, why now:** Scheduled /improve was due 2026-10-25 (overdue). Run unattended by the 2026-12-11 batch; no owner interview, so HANDOFF.md open items stood in for owner concerns (none were code items). Audit found: the full suite errored on a fresh clone (1 failed, FAILURES 2026-12-06); CI ran only 17 of 104 Python tests (golden + client-mode); CLAUDE.md still said the stack was TBD. Published figures re-checked against the shipped JSON: portfolio $208,310.87 = sum of 50 SKU totals, every driver = per_unit_delta x annual_units, hero $4,865.89, KPIs 27 / 48 / 43 unchanged.

**Tasks:**
- [x] Skip the class-mismatch test when `data/generated/gdsn_published.csv` is absent (`e3ef271`)
- [x] Add `.github/workflows/tests.yml` running `python -m pytest tests -q -rs` (`4dd850c`)
- [x] Replace the TBD stack section in CLAUDE.md (`aea71ae`)
- [x] Drop the hard-coded skip count flagged by code review (`5205a85`)
- [ ] Follow-up for the new skip (tests/CLAUDE.md requires one): make the CSV-gated tests run in CI. Options: commit a small fixture of the four extracts, or teach the generator to run from a committed product-master snapshot without a DB. Until then `test_published_class_mismatch_count_is_the_true_count` and the five CSV checks in `test_data_gen.py` run only where `data/generated/` exists.

**Out of scope (deferred):**
- `npm audit fix` for 12 dev-only advisories: dependency versions are not changed in an unattended pass (Needs you).
- README Deploy section vs `deploy.yml`: can't verify the Cloudflare dashboard from here (Needs you).
- Vitest in CI: not added this pass; it changes no figure and the deploy job already type-checks and builds.
- CSV formula-injection hardening in `client_mode.py` output: client-local data, low risk.

**Definition of done:**
- `python -m pytest tests -q` passes with and without `data/generated/` (104 passed / 98 passed + 6 skipped).
- `tests.yml` exists and runs that command without secrets or a database; first ubuntu run confirms it.
- CLAUDE.md stack section names the locked stack.

---

## Previous arc (complete 2026-07-28)

## Goal

Build the dimension & weight integrity piece: synthetic data generation,
dbt pipeline, cost computation, and discovery-narrative frontend.

## Why this arc, why now

Brainstorm and plan are complete. The piece is ready to build.
Implementation plan at `docs/plans/2026-06-04-001-feat-dimension-weight-integrity-plan.md`.

## Business question this arc answers

How much does inconsistent product dimension and weight data cost
Cinderhaven per year, and why can't you fix it by patching one system
at a time?

## Tasks

- [x] Run `/ce:brainstorm` to challenge and refine the build spec
- [x] Run `/ce:plan` to create an implementation plan
- [x] Lock stack decisions in DECISIONS.md
- [x] Run `/ce:work` to implement (15 units: U1–U15)
- [x] Run `/ce:review` — 17 findings, all resolved

### Un-pinned defects — resolved 2026-07-28

- [x] **LTL delta was priced against a pallet count, not annual cases.**
      Resolved in `879bb40`. `per_unit_delta` is a $/case figure but was
      multiplied by `annual_pallet_shipments_per_sku` — a unit mismatch.

      **The originally recorded diagnosis was wrong** and is kept here
      because it nearly drove a much larger, unnecessary change. It called
      for repricing the delta onto a pallet *weight* (8.60 cwt), which
      would have required generating a `ti`/`hi`/`cases_per_pallet` field
      that exists nowhere. But LTL bills per hundredweight, so the penalty
      falls on tonnage shipped and `cases_per_pallet` cancels out of the
      product entirely:

          (cases_per_pallet × case_lb/100) × rate_delta × pallets_per_year
            == (case_lb/100) × rate_delta × annual_cases

      `per_unit_delta` was therefore already correct; only the multiplier
      was wrong. No new physical field was introduced.

      The 52-vs-520 question was also the wrong axis: both are asserted
      pallet counts with no source, which is why they compounded. Annual
      cases are now derived from disclosed figures ($25M ÷ 50 SKUs ÷
      `wholesale_price_per_unit` ÷ `case_pack_qty`) — one calibratable
      price replacing two unsourced volumes.

      Hero LTL $20.28 → $4,231.89/yr; portfolio $17,533.48 → $208,310.87.
      The two strict-xfail placeholders encoded the wrong diagnosis and
      were replaced by tests pinning the actual unit contract.

## Arc status

**Complete as of 2026-07-28.** All tasks above are done and the un-pinned
defect is resolved, shipped, and verified live. No open tasks; the project is
in maintenance. Next scheduled `/improve` is 2026-10-25.

Highest-leverage open assumption is `annual_wholesale_revenue_per_sku`, which
spreads $25M evenly across 50 SKUs. This is **not** size-neutral to redistribute,
as first assumed. Only 20 of 50 SKUs carry any LTL cost and their cost-per-
revenue-dollar spans 5.1x, so against an 80/20 Pareto split the total ranges
$48k–$548k (0.25x–2.86x) depending on whether volume lands on divergent or
clean SKUs — and even at zero correlation the realized total carries a 30%
standard deviation ($101k–$291k at the 5th–95th percentile). The mean is
preserved only in expectation. Measure the volume/divergence correlation before
quoting the portfolio figure. Second is `annual_dtc_orders_per_sku` (one unit
per DTC order), which moves the parcel lane.

## Out of scope for this arc

- Real client data (synthetic only)
- Mobile-first design
- User-adjustable rate parameters
- Multi-tenant / SaaS architecture

## Definition of done for this arc

- [x] Brainstorm doc produced and reviewed
- [x] Implementation plan produced with task breakdown
- [x] Stack decisions locked in DECISIONS.md
- [x] All 15 implementation units complete and verified
- [x] dbt tests pass, frontend deploys to Cloudflare Pages

---

## Arc history

### 2026-06-04 — Brainstorm + Plan arc (completed)
- Brainstormed from build spec → requirements doc at `docs/brainstorms/dimension-weight-integrity-requirements.md`
- Planned from requirements → plan at `docs/plans/2026-06-04-001-feat-dimension-weight-integrity-plan.md`
- Doc review applied 2 fixes, surfaced 22 findings (10 P1 decisions, 2 proposed fixes, 10 P2 decisions, 2 FYI)

---

## Improvement history

<!-- Entries are added by /improve — don't delete this section -->

### 2026-06-05 — Improvement pass
- **Trigger:** First /improve — just-shipped project, live-readiness check
- **What was reviewed:** Dependencies, index.html meta tags, README accuracy, DECISIONS.md accuracy, font bundle size, git hygiene
- **What was fixed:** Vitest critical vulnerability (3.x → 4.1.8), added meta description + OG tags to index.html, added live URL to README, corrected Workers → Pages in README/DECISIONS/PLAN, corrected Vite 8 → Vite 6 in DECISIONS.md, subset fonts to latin-only (CSS 22.5 KB → 13.0 KB), ran npm audit + pip-audit (both clean)
- **Deferred:** None — all 8 findings resolved
- **Next review:** 2026-07-05

### 2026-07-27 — Improvement pass (/improve + /code-review + /ui-review)
- **Trigger:** User-initiated combined pass. User concerns: (1) a CEO/CFO should grasp the tool's purpose in ≤30s, (2) confidence in AI-written code quality, (3) do not touch the Postgres source-of-truth DB.
- **What was reviewed:** 4 parallel reviewers (correctness, maintainability, testing, security-sentinel) + manual audit + UI review against the 30-second-CFO bar. Full pytest run surfaced a pre-existing broken test.
- **What was fixed (12 items, 12 commits):**
  - **#0** Restored green Python baseline — `test_data_gen` helper generated `CHP-{i:04d}` SKUs that never matched `HERO_SKU_ID` "CHP-AS-002" → `StopIteration` errored all 10 tests.
  - **#1** Stale NMFC freight-class table in `test_cost_math.py` asserted wrong classes (3.5→200, 0.5→400 vs correct 250/500); synced to canonical dbt/domain table.
  - **#2** DTC parcel DIM-weight used case dims as the single-unit box → overstated portfolio total; now uses `dtc_parcel_box_in` PARAM. **Rebuilt** against a throwaway local pg16 DB (native Postgres per documented workaround — Docker is broken here) from the committed raw CSVs: portfolio aggregate corrected **$20,213 → $17,533** (~$2,680 / 13% overstatement removed). all_skus.json regenerated; hero unaffected.
  - **#3** Removed dead client-side physics layer in `domain.ts` (8 unused fns + NMFC_BANDS) and the unused `rate_tables` payload from hero.json/export/types.
  - **#5** Added NMFC Python↔dbt drift guard + flagged-tolerance data test.
  - **#7** Removed dead imports/constant + duplicated `chapterIndex` helper.
  - **#8** Deduped raw-load routine (script vs Dagster asset) into `shared.load_csvs_to_raw`; consolidated 4 `query_*` fns; fixed a connection leak.
  - **#9** Dropped an inert test (asserted Python's own KeyError).
  - **#10** New test enforces `cost_params.yml` ↔ `dbt_project.yml` stay in sync.
  - **#11** `npm audit fix` (7 dev-only advisories → 0); added pinned `requirements.txt`.
  - **#4/#6/#12** Reworked hero: annual cost is now a 64px headline number (bound to data), Red-42 eyebrow, leads with the finding, and a new "Why would four systems disagree?" explainer up front (the user's #12 addition). Verified desktop + mobile against Lailara design system.
- **Deferred:** None — all 12 items resolved, including #2's rebuild (done via throwaway pg16 DB same session).
- **Next review:** 2026-10-25 (project is stable/shipped — 90-day cadence)

### 2026-07-27 — Post-change re-review (workflow: 35 agents)
- **Trigger:** User asked to re-run improve + code review + UI review after the dbt/data/frontend changes landed.
- **Method:** 7 parallel reviewers (data integrity, dbt correctness, Python, frontend, tests, security, narrative), every finding adversarially verified by an independent skeptic, then synthesized. **27 findings raised, 14 refuted, 13 survived** (7 severities corrected downward). Browser flow verified separately by hand.
- **Confirmed clean:** aggregate reconciles to the cent (50 SKU totals = 17533.48; 0 mismatches across 150 driver rows); the parcel fix is surgical (exactly 9 rows changed, summing to exactly $2,680.00); billable-weight distribution {2:20, 3:28, 4:2} with nothing at 5 lb (no case-box residue); physics computed not asserted; like-to-like holds; zero nulls/NaN/negatives. Full chapter flow, both paradox toggles, nav locking, and mobile all verified live.
- **What was fixed (3 important):**
  - **KPI was wrong on the live site.** `skus_with_class_mismatch` counted costly mismatches (20) not actual ones (**27**) — 7 downward class shifts are real mismatches floored to $0. Now counted from `fct_freight_class_by_system`, with a test recomputing it from the GDSN CSV.
  - **Modeled rates attributed to a third party.** CostReveal claimed a "Red Stag Fulfillment rate index"; config calls those rates a modeled stand-in. Corrected (and the parcel discount is now labelled modeled).
  - **Portfolio table was mouse-only.** Sorting/row-expansion had no keyboard path (WCAG 2.1.1). Headers are now real buttons with `aria-sort`; rows are focusable with Enter/Space and `aria-expanded`. 3 tests added.
- **Nice-to-have sweep (all cleared, same session):**
  - Removed unused `import os` and the stale export-script docstring; unpinned `dagster-dbt`/`dagster-postgres` (nothing imports them, no `dagster.yaml`).
  - Relabelled four unwired PARAMs as REFERENCE ONLY and documented why divergence flagging is absolute-tolerance only.
  - **Documented the parcel assumptions.** `dtc_parcel_box_in` is a cliff, not a dial: DIM weight only bills below `1728/139 = 12.43 lb/ft³` and these jars are denser, so 5in and 6in both give $9,988 while 7in gives $13,228 and 8in $19,372 — the shipped figure is the DIM-never-binds floor. Also flagged `annual_dtc_orders_per_sku`'s one-unit-per-order assumption as the highest-leverage uncertainty in that lane. Value deliberately left at 6.0 (changing it without evidence would manufacture cost).
  - **Hardened the NMFC drift guard.** It scanned for the right numbers only; it now strips Jinja comments and asserts a single compared expression, no extra `when` branches, and strictly descending thresholds. Verified against three sabotaged macros the old version accepted. (Note: the reviewer's claimed false-green vectors were mostly already caught — the real gap was that it never checked *what* was being compared.)
  - Added 5 tests covering `all_skus.json` (aggregate reconciliation, per-row driver sums, driver math, no negative costs, no SKU reaching the class-500 null-density fallback).
  - Deepened `data.ts` import-time guards to validate the shapes components actually index into.
  - **Corrected the ERP quiz annotation** — it claimed "net weight stored in gross field" beside a card showing 20.00 lb, which is neither the unit net (1.00) nor case net (12.00); the hero takes the "biased low ~7% + rounded dims" path.
  - **Bound the cost-driver prose to `driver.basis`** so the explanations can no longer drift from the numbers — the same failure mode behind the $20,000 lede and the wrong hero SKU name.
- **Final state:** 57 Python + 41 frontend tests pass, build clean.

### 2026-12-11 — Improvement pass (unattended batch, overdue since 2026-10-25)
- **Trigger:** Scheduled review, overdue; run by the 2026-12-11 /improve batch without owner questions.
- **What was reviewed:** Workflow files, Python + frontend tests, CI workflows, dependencies (npm audit, pinned requirements), gitleaks over 122 commits + tree, prod_guard wiring, published figures vs shipped JSON, ce-code-review (6 reviewers) on the diff.
- **What was fixed:** fresh-clone test failure (skip guard); full Python suite added to CI (`tests.yml`); CLAUDE.md stack section; hard-coded skip count removed after review.
- **Deferred:** CSV-gated tests in CI (needs a fixture or DB-free generator); 12 dev-only npm advisories (owner); README deploy description vs `deploy.yml` (owner); Vitest in CI.
- **Next review:** 2027-01-08 (commits in the last two weeks: active cadence, 4 weeks)
