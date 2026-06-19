# Story 007: Add copy honesty and no-fabrication test gates for conversion loops

## Context
Strict "no-fabrication proof policy" is repeated across AGENTS.md, README.md:53, SALES.md:35-40, LAUNCH-ASSETS.md:6, PRODUCT-STANDARDS, and IMPROVEMENT.md. "Real results get added only when real, named users report them." "Any 'X hours saved' number you see in an example is illustrative and labeled as such."

Current enforcement: human discipline + file presence. No automated guard in tests/test_pack_integrity.py (only checks "30-Minute Revenue Week" and "Revenue Solopreneur Core").

For repeatable factory conversion improve loops (focus): when we tighten copy (story-003), strengthen launch (004), add fulfillment/upgrade (002,005), future cycles will edit the same files. Without a gate, risk of accidental violation rises.

This story adds lightweight pytest checks that scan key buyer-facing and seller-facing copy files for forbidden patterns and for presence of required honesty language. Gate stays `pytest -q`.

Preserves everything: no new buyer claims, tests are additive.

## Scope
- Extend tests/test_pack_integrity.py (or add tests/test_copy_integrity.py if cleaner; prefer extend existing for minimal surface).
  - Add `test_no_fabricated_metrics_or_testimonials()`:
    - Scans SALES.md, marketing/landing-copy.md, README.md, GETTING-STARTED.md, USAGE.md, LAUNCH-ASSETS.md, index.html, FULFILLMENT.md (after 002), UPGRADE.md (after 005).
    - Forbids patterns (case-insensitive, with word boundaries where sensible): r"\b(saved?|save)\s+\d+\s*(hours?|hrs?|minutes?|min)\b", r"\b\d+%\s*(more|increase|growth|revenue|conversion)\b", r"testimonials?", r"\breal (customer|buyer|user)s? (report|said|achieved)\b" (unless inside "illustrative" or "no fabricated" context sentences).
    - Requires presence of honesty markers in at least the main files: "zero fabricated", "illustrative — not a real customer", "no fabricated testimonials or metrics", "Proof policy".
  - Add `test_key_buyer_phrases_present()` (after prior stories): e.g. after story-002 "What you receive", after 005 "upgrade path" or "v1.1", after 003/004 specific tightened value language if stable.
  - Keep existing 3 tests intact.
- Update REQUIRED_FILES or add assertions only for files that exist after the preceding stories (002,005 etc).
- Do not scan prompts/ or templates/ for these (their worked examples are intentionally labeled and allowed).
- Add a short comment block in the test file explaining the policy.
- If a new dedicated test file, update test discovery (pytest auto) and ensure root pytest -q still covers it.

## Acceptance
- New test function(s) exist that would catch a fabricated "saved 5 hours" claim in buyer/sales copy.
- Tests pass on current (honest) content: `pytest -q` and `python -m pytest -q` exit 0.
- The tests reference the files edited by stories 002-005 so they act as regression guards for future conversion experiments.
- No false positives on existing labeled illustrative examples inside prompts/ (tests skip those dirs).
- Gate: pytest -q

## Implementation Notes for Agent (full context)
- Use pathlib + re for scanning.
- Be conservative on forbidden: only clear metric promises and direct testimonial language. Allow "30-minute" (time estimate of ritual, not result claim).
- Example scan:
  ```python
  FORBIDDEN = [re.compile(r'save \d+ hours', re.I), ...]
  HONESTY_REQUIRED = ["zero fabricated testimonials or metrics"]
  ```
- Run the new test locally before claiming done.
- Because stories 002-005 add files, make the scans defensive (use .exists()).
- This story can be last; depends on earlier story files having landed so the integrity test can reference them.

## Testing Criteria
- Exact gate command: `pytest -q` (covers new + old).
- After adding test: run it; it passes today and would fail on injection of forbidden claims.
- Existing pack integrity tests continue to pass unchanged.
