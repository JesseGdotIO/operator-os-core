# Story 003: Tighten operator-proof copy across sales and marketing assets

## Context
Operator OS Core sells a $97 one-time premium pack on clarity of system (see IMPROVEMENT.md). Buyer-facing assets live in:
- SALES.md (seller guide + landing copy source)
- marketing/landing-copy.md (short marketing blurb)
- index.html (web target + CTA)
- README.md (shipped with pack, buyer sees)
- LAUNCH-ASSETS.md (post copy drafts)
- GETTING-STARTED.md and USAGE.md (experience copy)

Current state (evidence):
- marketing/landing-copy.md:3 sentences total; ends with "$97 one-time."
- index.html:52-55 thin description + factory meta text ("This deploy exists to keep the pack in the factory improve loop...").
- SALES.md good structure but uses softer phrasing in places; one-liner and hook can be more decision-oriented and match prompt voice ("Be concise and decision-oriented").
- GETTING-STARTED: disclaimers ("Rough is fine", "not a promise") without enough offsetting concrete first-value framing.
- All assets correctly follow no-fab (README:53, SALES:35, LAUNCH:6).

Per PRODUCT-STANDARDS bar and IMPROVEMENT focus: "tightening operator-proof copy, reducing buyer hesitation". Operator-proof = language an operator would write: imperative, specific output contracts, concrete actions, no marketing adjectives, direct on what moves the numbers.

Existing story-001 only onboarded repo. No prior copy stories. Preserve pack files and no-fab policy. Changes are text only in docs/marketing.

## Scope
- Edit SALES.md:
  - Tighten one-liner, hook, promise, "What you get" to use same structure as prompt outputs (bullets, "exact", "one", "paste").
  - Add explicit value stack breakdown justifying $97 (8 full operator prompts with examples + dashboard structures + PDF + license + first-run guide).
  - Keep and strengthen proof policy section.
- Edit marketing/landing-copy.md:
  - Expand to 1 tight paragraph + bullet "exact contents" + CTA line. Remove vague "no fluff".
  - Make it usable as plant description update source.
- Edit index.html:
  - Replace factory meta sentence with operator-focused problem + outcome + link.
  - Keep CTA. Add "Instant download. Works in any chat model."
- Lightly edit README.md (buyer intro sections) and GETTING-STARTED.md (first para + prerequisites) for consistency of voice: replace soft qualifiers with "You bring X; you get Y decision in Z minutes."
- Do not touch prompt bodies, templates, or core logic.
- No new claims; only rephrase existing honest statements for clarity/precision.
- Update any cross-refs if filenames change (none here).

## Acceptance
- SALES.md, marketing/landing-copy.md, index.html, README.md (intro), GETTING-STARTED.md (setup) use tighter operator language: shorter sentences, "Paste ... Get ...", specific numbers (30 min, 8 prompts), fewer adverbs.
- marketing/landing-copy.md now has "exact" list of deliverables.
- index.html description focuses on buyer job-to-be-done + outcome, not factory internals.
- All changes preserve "zero fabricated testimonials or metrics" and "worked example (illustrative — not a real customer)" language where present.
- `pytest -q` (and `python -m pytest -q`) exit 0. The existing positioning test in test_pack_integrity.py may need update if README strings change (e.g. still contain "30-Minute Revenue Week" and "Revenue Solopreneur Core"); acceptance requires the test passes.
- Gate: pytest -q

## Implementation Notes for Agent (full context)
- Tone reference: prompts/02-mrr-pulse.md:17 ("Be concise and decision-oriented"), 07:20 ("Cut through it and force a single decision. Be direct."), 06:19 ("Your job is to find discrepancies, not to reassure.").
- Example tightened promise: "Paste your revenue numbers and client list once a week. In ~30 minutes you have the movement, the at-risk flags, the leaks, and the single priority."
- Value stack example in SALES: 
  - 8 prompts with worked examples
  - 4 ready trackers
  - Notion + Sheet + PDF
  - 30-min first-run path
  - Commercial license
- For index.html keep dark theme, keep the CTA URL exact.
- When editing README, only buyer sections (top ~half); leave "Honesty" and "License" intact.
- If test string asserts break, update the assert to still-true strings or add || condition while keeping test intent (positioning).

## Testing Criteria
- Run full gates after edits: `pytest -q` and `python -m pytest -q` must pass (including updated or still-passing positioning test).
- Visual/read: open SALES + marketing + index and confirm no hype, every sentence could be said by a founder to another founder.
- New optional: a future copy-review test (see story-007) will scan for forbidden patterns.
