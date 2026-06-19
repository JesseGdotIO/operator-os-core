# IMPROVEMENT.md — Operator OS Core to PRODUCT-STANDARDS bar + conversion loops

Status: planning (re-plan of shipped v0.1.0). Focus: onboard into repeatable factory conversion improve loops. Improve premium checkout conversion ($97 one-time pack) by tightening operator-proof copy, reducing buyer hesitation, clarifying fulfillment confidence, strengthening launch/distribution assets. Strict no-fabrication proof policy preserved at all times. No code changes here; planning artifacts only. Existing tests must remain green.

This document is the gap analysis. Evidence pulled directly from files in this repo (read before planning) and the live product page.

## North Star and Portfolio Context
- North star: $10k+ MRR via retained recurring (Shopify Billing primary; Plant one-time only as funnel).
- Current: one-time $97 Plant pack. See SALES.md:28 (`Launch: **$97 one-time**`), product page [web:0] ("One-time purchase", "$97.00"), CHANGELOG.md:20 (`Not yet included ... Pro / rolling-updates tier — deferred until there's an entitlement path`).
- One-time packs permitted only as lead-magnet feeding recurring. Current does not state a retention reason or upgrade path.

## Bar Item Gap Analysis

### 1. A paid offer exists at launch
- **Current**: Pass (minimal).
- **Evidence**: Product listed at https://hermesplant.com/products/operator-os-core (one-time $97, "download"). marketing/landing-copy.md:6 lists contents. index.html:60 links to it. LICENSE.md:5 grants single-seat. zip exists (`operator-os-core-v0.1.0.zip`).
- **v-next changes**: Keep paid offer. Add explicit "what you receive on purchase + delivery steps" in buyer docs and seller assets to convert at $97 price point. Update index.html CTA and description. No price change.

### 2. Recurring revenue with retention
- **Current**: Fail.
- **Evidence**:
  - SALES.md:28-31 explicitly one-time, no recurring language or "keeps paying" reason.
  - CHANGELOG.md:20-21 defers Pro tier.
  - prd.json: only onboarding story; no monetization or upgrade stories.
  - README.md:58, USAGE.md, GETTING-STARTED.md:50 describe ritual/value but no "why renew or upgrade later".
  - product page: "One-time purchase". LAUNCH-ASSETS.md and marketing/landing-copy.md make no mention of path to ongoing.
  - LANE: `agent-goods` (one-time digital).
- **Why hurts conversion**: Buyers at premium $97 see "buy once, done" with no expressed ongoing operator value or future paid unlock → higher hesitation vs tools positioned as "start of system".
- **v-next changes**: Position Core explicitly as funnel entry to future recurring (when Plant entitlement or Shopify lane available). Add UPGRADE.md + inline sections in SALES, README, marketing, LAUNCH. State concrete "v1.1 paid unlocks" (prompt updates, expanded loops, dashboard automation, live review templates). Update all buyer-facing descriptions. Add to prd.json.

### 3. Depth: solve the whole job, not a demo of it
- **Current**: Partial fail (content depth good; buyer journey edges weak).
- **Evidence**:
  - Strong: prompts/ all have "Notes & limitations", worked examples (illustrative labeled), GETTING-STARTED.md provides first-run, USAGE.md cheat sheet, templates/ paste-ready, notion/NOTION-SETUP.md duplicate steps.
  - Weak edges:
    - No post-purchase fulfillment checklist or "verify you received everything" (zip contents, PDF, Notion link, how to access). notion/NOTION-SETUP.md:29-34 has seller notes at bottom ("For the seller (remove before delivery)").
    - index.html:56-59 is factory-loop placeholder text, not buyer sell depth.
    - marketing/landing-copy.md:1-7 is 3 sentences; no "exact files", no "instant", no "support path".
    - No documented input-boundary handling surfaced to buyer pre-purchase (prompts say "vague → vague" but not in sales pages).
    - No export/integration beyond notion mention and optional Zap note in templates/revenue-command-center.md:36.
    - Sales copy part of v1: thin on problem→proof→pricing in assets.
  - test_pack_integrity.py:4-18 only checks file/dir presence and README strings; no depth/fulfillment assertions.
- **v-next changes**: Add FULFILLMENT.md (included in pack + referenced in GETTING-STARTED) with exact manifest, verification steps, troubleshooting. Tighten all sales/landing/readme copy to include depth framing. Strengthen "what you get" + "first value in 30 min". Add integration note depth. Update test to assert fulfillment doc presence and key phrases.

### 4. Demand evidence with willingness to pay
- **Current**: Fail (weak).
- **Evidence**:
  - SALES.md:37-40 and LAUNCH-ASSETS.md:6-7 and README.md:53-55 strictly no fab, "sell on the system's clarity", "worked examples are the demo".
  - No section or copy citing adjacent paid solutions people already buy (Notion templates, revenue dashboards, accountability tools, bookkeepers for solos) even at high level.
  - No "signals" recorded (e.g. from Reddit/IndieHackers where people complain about missing revenue ritual or pay for similar).
  - marketing/landing-copy and product page description are feature lists, no demand framing.
- **v-next (no fab)**: Add honest demand framing only where evidence-based and non-claim ("Solopreneurs already invest in Notion systems and weekly review tools; this supplies the missing revenue-specific loop"). Source from observable public patterns only. Keep worked examples as primary proof. Do not add testimonials/metrics. Record any real adjacent signals in future GROWTH-style notes (not in buyer copy). Update stories enforce this.
- **Conversion impact**: Buyers hesitate at $97 without any "others solve parts of this with paid tools" context.

### 5. Proven buy path
- **Current**: Fail.
- **Evidence**:
  - "Proven buy path. Checkout must be probed end-to-end before 'published' or 'buyable' is claimed." (PRODUCT-STANDARDS.md:69).
  - index.html:60-62 has live link only. No BUY-VERIFICATION.md, no record of probe steps/results, no date of last test.
  - LAUNCH-ASSETS.md:49 notes plant-launch posted via factory command (no output captured here).
  - No test asserts link liveness or checkout reachability (tests are local file only).
  - prd.json stories have no buy-path story.
  - product page exists but no internal evidence of "create real checkout session" probe.
- **v-next changes**: Create BUY-VERIFICATION.md (seller-side) with concrete probe steps, last-probe date, result ("was able to reach product page and initiate checkout flow without login required pre-purchase"). Add minimal test that validates presence of buy CTA + expected URL in index.html and README. Update LAUNCH-ASSETS with "last verified" notes. Gate remains local but records proof.

### 6. An upgrade path
- **Current**: Fail.
- **Evidence**:
  - "An upgrade path. v1 ships with a written v1.1 plan: what the next paid tier unlocks." (PRODUCT-STANDARDS.md:71).
  - CHANGELOG.md:17-21 lists "Not yet included (honest backlog)" only the deferred Pro.
  - SALES.md, README, marketing/landing-copy, LAUNCH-ASSETS, GETTING-STARTED, USAGE: no "v1.1" or "upgrade" or "next tier".
  - No UPGRADE.md or section.
- **v-next changes**: Write UPGRADE.md (included or referenced) describing concrete next paid (e.g. "Operator OS Pro: rolling prompt updates + expanded 12-step loop + automation templates + quarterly review pack"). Update SALES, marketing, LAUNCH, README to mention "founding price; upgrade path inside". Add to buyer GETTING-STARTED "after you run 4 weeks, see upgrade note". Position Core as on-ramp.

## Conversion-Specific Gaps (Focus Area)
- **Operator-proof copy**: Current buyer copy is honest but sometimes soft ("Rough is fine for week 1" GETTING-STARTED.md:11, "A realistic expectation (not a promise)" line 50, marketing one-liner vague on output contract). SALES.md good structure but can be tighter, imperative, decision-oriented language matching the prompts themselves. LAUNCH-ASSETS post drafts are good but can remove any residual hype.
- **Buyer hesitation reducers missing**:
  - Exact "you will receive" manifest + file count + sizes not listed anywhere pre-purchase.
  - No statement of "instant download after payment" or "Notion duplicate works immediately".
  - No explicit "no login / no app / works in any chat model you already pay for".
  - Price justification thin: $97 anchors vs $19 PDF but no value breakdown (8 prompts + dashboard + pdf + license + worked examples).
  - Post-purchase anxiety: no "what to do in first 5 min after download".
- **Fulfillment confidence**: Delivery described as "download" only (product page). Notion link is public but buried. Zip structure not documented for buyers. No support path stated (email? via Plant?).
- **Launch/distribution assets strength**:
  - LAUNCH-ASSETS.md:11-44 has good skeleton (lead magnet = prompt 06, X thread, beta DM, IH post) but not all bodies are copy-paste ready (relies on "paste the prompt body"), channel status mostly OFF, no A/B variants or conversion notes.
  - marketing/landing-copy.md: very short, not used in index or plant (plant uses its own).
  - index.html: minimal, factory-focused text instead of conversion-focused.
  - No repeatable loop artifacts (e.g. logged experiments, copy variants tracked) for factory `improve`.
- **Evidence locations**: All above files + test_pack_integrity.py:33-37 (only positioning strings, no conversion guards), dist/ copies mirror root (so edits must propagate or be source of truth).

## What v-next Does Not Change
- Pack structure (`prompts/`, `templates/`, `notion/`, core docs) preserved exactly.
- Strict no-fabrication: no new testimonials, metrics, "X saved", revenue claims. All worked examples stay labeled "illustrative — not a real customer".
- Honesty language and disclaimers retained and strengthened where they reduce over-promise.
- Existing tests must stay green; new gates added are additive (e.g. `pytest -q` still passes; new tests added for copy presence + honesty phrases).
- One-time price and Plant as primary for now (Shopify path deferred per factory).
- No new paid offer created in this cycle (upgrade path is v1.1 plan only).

## Planned Story Summary (appended after story-001)
- story-002: Add FULFILLMENT.md + update references (clarify fulfillment, reduce hesitation, depth).
- story-003: Tighten operator-proof copy in SALES.md, marketing/landing-copy.md, index.html, relevant README/GETTING sections.
- story-004: Strengthen launch/distribution assets (LAUNCH-ASSETS.md expansions, lead magnet ready-to-use, more variants, channel notes).
- story-005: Add UPGRADE.md + recurring funnel positioning across buyer/seller copy + update prd context.
- story-006: Add BUY-VERIFICATION.md + minimal CTA test + last-probe record (proven buy path).
- story-007: Add copy/no-fab integrity checks to test harness (repeatable conversion loop guard).

All stories carry full context, self-contained, ordered for unblock (fulfillment + copy first, then launch/upgrade, then verification/gates). Each will append acceptance that references exact files + `pytest -q`.

## Success for This Re-Plan
- prd.json has original story-001 untouched + 002-007 appended with passes=false and real gates.
- IMPROVEMENT.md + story files written.
- All `python -m pytest -q` and `pytest -q` continue to exit 0 (no breakage to existing 3 tests).
- Future improve loops can iterate on copy/launch using the new guard assets and gates.
- Every change traceable to a specific bar item or conversion focus item above.

(End of gap analysis. Next personas would have produced PRD/ARCH but per task, only these planning artifacts are emitted now.)
