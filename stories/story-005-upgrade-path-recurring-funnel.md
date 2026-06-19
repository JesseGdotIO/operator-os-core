# Story 005: Add explicit upgrade path and position as recurring funnel entry

## Context
PRODUCT-STANDARDS.md requires "An upgrade path. v1 ships with a written v1.1 plan: what the next paid tier unlocks." and "Recurring revenue with retention" (one-time only as funnel feeding recurring). Primary engine is recurring (Shopify Billing or later Plant subs).

Current state (from files):
- CHANGELOG.md:17 "Not yet included (honest backlog) ... Pro / rolling-updates tier — deferred until there's an entitlement path (Plant subscriptions don't gate content)."
- SALES.md:29-30 "Launch: **$97 one-time** ... Founding price; raise after the first cohort of real buyers." — no next tier details.
- No UPGRADE.md, no section titled "upgrade", "pro", "future", "recurring", "subscription" in README, GETTING-STARTED, USAGE, marketing/landing-copy.md, index.html, or LAUNCH.
- prd.json stories: only onboarding.
- IMPROVEMENT.md gap #2 and #6 document this fail. It also hurts checkout conversion: $97 buyers see no path forward, lowering perceived ongoing value and justification.

Pack is positioned as "the 30-Minute Revenue Week" ritual that compounds (GETTING:51). This is the on-ramp.

This story writes the missing plan (text/docs only) and surfaces it in buyer + seller copy without creating new paid product or violating no-fab.

## Scope
- Create UPGRADE.md at root (include in future buyer pack + dist like other md files).
  - State clearly: current = one-time Core. v1.1 paid (Pro or subscription when entitlement) unlocks: rolling prompt updates, additional steps (time + client + finance expanded), dashboard automation templates, quarterly deep-dive pack, priority support or live review examples.
  - Note entitlement reality: "Until Plant subscriptions gate content or Shopify Billing lane is used, updates delivered as new one-time packs or manual refresh for prior buyers."
  - Honest: "Founding buyers of Core get [X] discount/early access on v1.1 if policy adopted."
- Update copy to reference upgrade:
  - SALES.md: price section + "What this is NOT" + add "Upgrade path" bullet.
  - marketing/landing-copy.md and product blurb: add one sentence "Founding price. Upgrade path inside for ongoing updates."
  - README.md: after "What's inside" add "Upgrade path" line + link to UPGRADE.md.
  - GETTING-STARTED.md "After week 1" or end: "See UPGRADE.md for the next tier when available."
  - LAUNCH-ASSETS.md: include in announcement and beta DM variants (light mention).
  - index.html: CTA area mention "includes upgrade path note".
- Update CHANGELOG.md to reference the new UPGRADE.md as the plan (not implementation of paid).
- Do not implement any paid gating, new files in prompts, or change price.
- Keep all language honest; no promises of delivery date.

## Acceptance
- UPGRADE.md exists and contains:
  - Current offer recap.
  - Concrete v1.1 unlocks (list 4+ items).
  - Current limitations on recurring (entitlement).
  - How founding buyers are treated.
- SALES.md, README.md, marketing/landing-copy.md, GETTING-STARTED.md, LAUNCH-ASSETS.md, index.html each contain at least one reference or sentence about the upgrade path / future paid tier.
- No new paid offer is shipped or claimed buyable.
- `pytest -q` and `python -m pytest -q` pass (update pack integrity test to require UPGRADE.md in REQUIRED_FILES if it ships to buyers; acceptance requires gates green).
- Gate: pytest -q

## Implementation Notes for Agent (full context)
- Keep tone consistent with LICENSE and SALES "Proof policy".
- UPGRADE.md example outline:
  ```
  # Upgrade Path — Operator OS Core to Pro / Recurring

  Core (this) is the complete weekly operating system you can run forever.

  v1.1 paid unlocks (when available):
  - ...
  ```
- When editing pack files that ship (README, GETTING, UPGRADE), ensure they stay in test_pack_integrity REQUIRED lists.
- This story depends on story-002 (FULFILLMENT) and 003 (copy) for consistent voice; order after them.
- Positions the pack correctly per north star: "funnel, not destination".

## Testing Criteria
- Gates pass after edits.
- A buyer reading UPGRADE.md + GETTING can answer "is there more later and what does it give me?"
- New integrity test (if added): assert "UPGRADE.md" in required files and "v1.1" or "upgrade" appears in it.
