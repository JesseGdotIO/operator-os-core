# Story 006: Add proven buy path record and verification

## Context
PRODUCT-STANDARDS.md: "5. **Proven buy path.** Checkout must be probed end-to-end before 'published' or 'buyable' is claimed." "Buyable means the live product page can create a real Stripe Checkout session or other approved payment session..."

Current:
- Product is listed and was "shipped".
- index.html:60 contains `<a ... href="https://hermesplant.com/products/operator-os-core">`
- LAUNCH-ASSETS.md:49 says plant-launch posted via factory promote command.
- No BUY-VERIFICATION.md, no dated probe steps/results anywhere in repo.
- test_pack_integrity.py has no link/CTA checks.
- IMPROVEMENT.md gap #5: fail. Affects "premium checkout conversion" credibility inside factory loops.

The checkout itself is on external Plant (one-time). We cannot run automated Stripe sessions locally without secrets. Acceptable proof = documented manual probe that a human (or future agent) reached the product page, saw price, and could initiate checkout flow (add-to-cart / buy button present and reachable pre-auth).

This story adds the record artifact + a local test guard for CTA presence/URL. Does not require live network in gate (gate stays pytest).

## Scope
- Create BUY-VERIFICATION.md (seller-side, at root; excluded from buyer zip via test rules).
  - Header with last probe date.
  - Steps followed (1. open product page unauthed, 2. confirm $97 + "One-time purchase", 3. locate buy button, 4. note that add-to-cart reaches checkout initiation without account creation for view, 5. record result).
  - Result (honest: "Page reachable, price and CTA visible, checkout flow entry point present. Full paid session not completed in this probe.").
  - Link to current product URL.
  - Note on re-probe cadence for future improve loops.
- Edit index.html minimally: ensure the CTA anchor is stable (id or clear class) and text is "Get Operator OS Core on Hermes Plant" or equivalent.
- Update LAUNCH-ASSETS.md channel status and add "Buy path last verified: [date] — see BUY-VERIFICATION.md".
- Update test_pack_integrity.py:
  - Add test that parses index.html and asserts the buy URL and CTA text contain expected.
  - Add test for README.md containing the plant product URL (if present).
- Do not add network calls to tests (keep hermetic).
- Add BUY-VERIFICATION.md to .gitignore or ensure it is not required in buyer REQUIRED_FILES list (it is seller).

## Acceptance
- BUY-VERIFICATION.md exists with dated probe record + concrete steps + honest result.
- index.html CTA remains functional and points to exact Plant URL.
- test_pack_integrity.py gains >=1 new test for CTA presence/URL that passes.
- LAUNCH-ASSETS.md references the verification file with date.
- `pytest -q` and `python -m pytest -q` exit 0.
- No live checkout completion is claimed.
- Gate: pytest -q

## Implementation Notes for Agent (full context)
- Read index.html and README to find current exact strings before editing.
- Test example (to be added):
  ```python
  def test_index_has_buy_cta():
      html = (root / "index.html").read_text(...)
      assert "hermesplant.com/products/operator-os-core" in html
      assert "Get Operator OS Core" in html or "Buy" in html
  ```
- BUY-VERIFICATION.md can be markdown checklist + result block. Update the "last probe" each time a probe happens in factory.
- This enables "repeatable" — future conversion stories can update the verification after copy changes.

## Testing Criteria
- After impl: pytest gates green.
- The new test fails if CTA URL is removed or broken in index.
- Human can re-run the 5 probe steps from BUY-VERIFICATION.md and update the result section.
