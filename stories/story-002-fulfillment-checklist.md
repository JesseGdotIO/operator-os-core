# Story 002: Add buyer fulfillment checklist and post-purchase confidence assets

## Context
Operator OS Core is a shipped $97 one-time digital pack (agent-goods) sold via Hermes Plant: 8 AI prompts (prompts/), paste-ready trackers (templates/), duplicatable Notion dashboard (notion/), GETTING-STARTED.md, USAGE.md, PDF/MD/HTML editions in dist, and single-seat LICENSE.md. Current prd.json contains only story-001 (onboard factory repo). The pack is already in dist/ and root zip.

Per PRODUCT-STANDARDS.md the bar requires:
- Depth: "onboarding, persistence, input-boundary errors, export/integration paths, and sales copy are part of v1 quality."
- Sellable definition includes "support path, refund policy, and a checkout path".
- IMPROVEMENT.md identifies this as a fail on "Depth" and "Fulfillment confidence": no manifest of exact deliverable, no "verify after download", thin "Delivery: download" on product page, seller notes left in notion/NOTION-SETUP.md, no post-purchase first actions.

Current buyer hesitation signals (from SALES.md, GETTING-STARTED.md:11 "Rough is fine", :50 "A realistic expectation (not a promise)", marketing/landing-copy.md brief "What you get", index.html placeholder):
- "Did I get everything?"
- "How do I start the Notion part?"
- "Is support included or just the files?"

Focus: clarify fulfillment confidence and reduce hesitation while preserving strict no-fab policy and pack structure (prompts/, templates/, notion/, docs). This is seller + buyer-facing doc work only; core prompt content unchanged.

Existing tests (tests/test_pack_integrity.py) check only required files/dirs + positioning strings and must remain green.

## Scope
- Create new buyer-facing FULFILLMENT.md (at root, so it ships in future zip like GETTING-STARTED/USAGE; included in Operator-OS-Core.md concatenation logic if exists).
- FULFILLMENT.md must contain:
  - Exact "What you receive" manifest (files + folders + PDF + license).
  - Delivery mechanism (download link from Plant, instant, no account needed for content).
  - Immediate verification steps (unzip, open Notion duplicate link, run first prompt).
  - Common issues + fixes (missing file? re-download; Notion link 404? use public; vague output? paste more data).
  - Support path (via Plant order page or seller contact stated in LICENSE style).
  - Refund note (platform policy; 30-day or as applicable, honest, no invented guarantee).
- Update references so buyers discover it:
  - GETTING-STARTED.md: add 30s step "Read FULFILLMENT.md included in your download".
  - README.md: add to "What's inside" table and "How to use it".
  - USAGE.md: cross ref.
  - notion/NOTION-SETUP.md: remove or comment the seller-only section (lines ~29-34) for buyer version; keep instruction for seller.
- Update test_pack_integrity.py (in future impl) to assert FULFILLMENT.md exists and contains key phrases ("What you receive", "verify", "instant").
- Update dist/ copies? No — dist is output of pack; source changes at root, future ship regenerates.
- Do not alter prompt content, prices, or add testimonials.
- Preserve all existing honesty language.

## Acceptance
- FULFILLMENT.md exists at root with clear manifest + verification + support.
- GETTING-STARTED.md, README.md, USAGE.md contain 1-line reference to "FULFILLMENT.md (in your download)" near first steps.
- notion/NOTION-SETUP.md buyer instructions are clean (seller note removed or clearly marked "remove before delivery").
- `python -m pytest -q` (and `pytest -q`) still exit 0 with original 3 tests plus any new assertions added for this story; no breakage.
- No fabricated claims added anywhere.
- Gate: pytest -q

## Implementation Notes for Agent (full context)
- Use exact language style from existing prompts: direct, operator, "paste this", lists, no hype.
- Manifest example (update to actual):
  ```
  Your download contains:
  - prompts/ (8 files: 00-...07-*.md)
  - templates/ (4 trackers)
  - notion/NOTION-SETUP.md + public duplicate link
  - Operator-OS-Core.pdf
  - GETTING-STARTED.md, USAGE.md, README.md, LICENSE.md, FULFILLMENT.md
  - ...
  ```
- Add to FULFILLMENT: "The Notion link works immediately after duplicate; no login to view the template page."
- Link from product page copy will be handled in other stories.
- This unblocks later stories on copy tightening (they can reference the new checklist).

## Testing Criteria
- After changes: run `pytest -q` and `python -m pytest -q` —  all pass.
- Manual: open FULFILLMENT.md and confirm a buyer could answer "what did I just buy and how do I start?" in <60s.
- New test assertions (added in test_pack_integrity.py):
  - test_fulfillment_doc_exists_and_complete()
  - test_getting_started_references_fulfillment()
