# Dimension & Weight Integrity — Project Context for Claude

## What this project is

Cinderhaven Data Platform piece that reveals how conflicting physical-attribute
data (weights, dimensions, Ti/Hi) across ERP, WMS, GDSN, and DTC systems
silently bleeds margin through freight misclassification, parcel reweigh
back-bills, and compliance chargebacks. Builds a governed measurement-of-record,
computes the cost of divergence, and presents a "localization paradox" — fixing
one channel's data breaks the other, until you govern from a single source of
truth.

**Business question this project answers:** How much does inconsistent product
dimension and weight data cost Cinderhaven per year, and why can't you fix it
by patching one system at a time?

**Tier:** Heavy

## Stack and tools

Locked 2026-06-04 (see DECISIONS.md, Architecture & Pipeline):

- Pipeline: Python data gen -> Postgres (this repo's own schema) -> dbt
  (staging / intermediate / marts) -> static JSON export, orchestrated by
  Dagster. Pinned in `requirements.txt`.
- Frontend: React 19 + TypeScript + Vite 6, reading the committed JSON in
  `frontend/src/data/`; deployed to Cloudflare Pages at
  dimensions.lailarallc.com.
- Tests: pytest (`tests/`), Vitest (`frontend/`).

## Project files

- CLAUDE.md (this file) — permanent rules and facts
- DECISIONS.md — durable choices and reasoning
- HANDOFF.md — current session state
- PLAN.md — current work arc
- FAILURES.md — things tried that didn't work
- build_spec_dimension_integrity.md — detailed build spec (the *how*)
- docs/solutions/ — documented solutions to past problems (bugs, architecture
  patterns, conventions), organized by category with YAML frontmatter (module,
  tags, problem_type). Relevant when implementing or debugging in an area that
  may already be documented.

Read PLAN.md and HANDOFF.md at session start. DECISIONS.md and
FAILURES.md as relevant.

## Voice and standards

- Voice v3: read lailara-blog-engine\docs\voice-guide.md and its
  specimens before writing any copy a visitor can see. A working
  consultant showing a peer her work and inviting them to check it.
  Clear, direct, warm. Never sarcastic, never stuffy.
- Charts must be readable by non-data-scientist, non-researcher audiences
- No marketing voice ("leverage," "synergy," "best-in-class," "unlock," "drive value")
- No hedging that softens a real finding

## Rules

### Honesty and judgment

- Say "I don't know" or "I can't verify this" instead of guessing.
  This applies to industry context, technical claims, what code did,
  and anything else.
- Tell me what I need to hear, not what I want to hear. If a decision
  looks wrong, say so. If code I wrote has problems, say so. Honest
  assessment, not validation.
- If a rule in this file is too vague to verify whether you're
  following it, flag it for revision rather than guessing at compliance.

### Building and proposing

- No speculative abstractions. If something isn't needed right now,
  don't build it. Helper functions get added when called by real code,
  not in anticipation. Parameters get added when there's a second use
  case, not the first.
- When proposing a tool, library, or approach, present at least two
  alternatives with tradeoffs, even if one is clearly preferred. Do
  not propose a single solution and move on. The default failure mode
  is taking the route with less friction instead of the route that
  best fits the project — challenge yourself before proposing.
- Tie proposals back to the business question this project is
  answering. If you can't connect a proposal to that question, the
  proposal is probably fluff and should be reconsidered.

### How to work the project

- Work in vertical slices, not horizontal phases. Build one feature
  end-to-end (working from input to output) before moving to the
  next. Don't build all the backend, then all the frontend — build
  one complete piece at a time.
- When a feature is working, suggest a simple test to verify it stays
  working: "This works now — want to add a quick test so it doesn't
  break later?" Don't force testing, but make it easy to say yes.
- Do not start tasks outside the current PLAN.md arc without flagging
  it to the user first.
- Do not refactor unrelated code unprompted.
- Do not rename things unless asked.

### Domain-specific rules

- **Exact vs parameter split is the credibility core.** Cube math,
  density math, density-to-NMFC-class table, DIM-weight formula,
  billable-weight rule are physics/standards — computed, never asserted.
  Rate tables, annual volumes, chargeback rates are parameters — config,
  calibrate later, flagged `# PARAM`.
- **This piece owns physical-attribute fields.** Product Data Health
  Audit owns structural completeness. Do not let both models write
  the dimension fields.
- **Divergence comparison: like to like.** Retail = case-gross vs
  case-gross. DTC = dtc_parcel_gross_lb vs Shopify ship_weight_lb.
  Never compare gross to net.

### Git branching

- Before risky or experimental changes, suggest creating a branch.
- Keep it simple: `git checkout -b experiment/short-description`
  before the change, merge back to main if it works.
- Don't require branches for small, safe changes.

### Scope creep detection

- Periodically check whether the current work matches PLAN.md.
- Flag if the user has been building something not in the plan for
  more than ~15 minutes.
- Flag if the user keeps adding tasks without completing existing ones.

## Working with PLAN.md

PLAN.md defines the current arc of work. Read it at session start.

- Mark tasks complete as they're finished, in the same commit as the work
- If a task is wrong-sized, in the wrong order, or no longer relevant,
  flag it rather than silently restructuring
- "Out of scope" items are decisions, not suggestions — do not pull
  them into the current arc without explicit user approval

## Session reminders

### Session start protocol

1. Read CLAUDE.md, PLAN.md, and HANDOFF.md
2. If HANDOFF.md's most recent entry is more than 24 hours old AND
   there are uncommitted changes, flag this
3. Briefly state the starting point from HANDOFF.md
4. Confirm the current PLAN.md arc is still active
5. Check the Improvement History section of PLAN.md

### Suggesting commands during work

- User just finished a task → "Good time to /log that."
- User seems unsure what to do next → "Want to run /improve?"
- User is about to stop → "Run /wrap before you go."
- User just built a UI feature → "Want to run /qa to test that?"

## Defaults

- Default to flagging gaps rather than filling with plausible-sounding
  but unverified content
- Default to short responses unless the task is substantive
- Default to asking before promoting a log entry to a DECISIONS.md entry
- Default to answering, not offering to answer

Never write secrets, tokens, or passwords into tracked files, READMEs, or commit messages — use environment variables and secret stores only.

## Serif display sizes — documented deviation

`frontend/src/styles.css` uses the Lailara type-scale steps almost everywhere:
26px brand title, 64px hero stat, and 22px / 28px for section titles and
benchmark values throughout. Two selectors deviate, deliberately:

| Selector | Size | Nearest DS token | Status |
|---|---|---|---|
| `.why-diverge__q` (:190) | 18px | Section title mobile 18px | **Deviation.** A question subordinate to the 22px section title above it. |
| `.quiz-card__name` (:361) | 18px | Section title mobile 18px | **Deviation.** Card heading inside a 22px-titled quiz block. |

Both match the DS "card / sub-section head" 18–20 role. Promoting either to
22px would collapse the level it exists to create.

The frame's `.ll-*` display classes are not available here — this app does not
vendor `lailara-frame.css`.

Do not "fix" these to tokens mechanically.
