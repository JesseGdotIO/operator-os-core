# Story 004: Strengthen launch and distribution assets for conversion loops

## Context
Factory requires distribution as a deliverable (PRODUCT-STANDARDS.md). LAUNCH-ASSETS.md and marketing/landing-copy.md are the current seller-side assets for promoting Operator OS Core ($97 one-time pack on Plant). Current state:
- LAUNCH-ASSETS.md:4 has Notion link and product URL. Sections 1-4 draft X post, thread, beta DM, IH/Reddit post. Lead magnet = prompt 06 (good choice: "the step most solopreneurs skip"). But bodies say "[paste the prompt body]"; no ready-to-post file. Channel status shows only plant posted; X/PH/Moltbook OFF.
- marketing/landing-copy.md is 7 lines, not integrated into index or launch.
- LAUNCH notes "use the drafts above as the post copy".
- IMPROVEMENT.md calls out: "strengthening launch/distribution assets", "repeatable factory conversion loops".
- No tracked variants, no "last promoted", no conversion notes section.

Existing test does not touch launch assets. story-001 only ensured repo state.

Goal of this story (per focus): make launch assets stronger for checkout conversion — concrete, copy-paste ready, honest, and structured so factory improve loop can iterate (e.g. add new variants, record results without fab claims).

Preserve: no fab, pack structure, buyer files unchanged except via other stories.

## Scope
- Update LAUNCH-ASSETS.md:
  - Make lead magnet (prompt 06) fully copy-paste ready: include the full prompt body (or exact include instruction + current content) under the X post template.
  - Add 2-3 more post variants (short X, LinkedIn, longer Reddit) that are ready without "paste here".
  - Add a "Conversion notes" section (honest, non-fab): "Lead magnet posted on [date] from 06-....md; link in bio to product. Track clicks/opens manually or via UTM when enabled."
  - Update channel status with dates + "use python -m hermes_factory promote ..." exact.
  - Add "Repeatable loop" guidance: how to propose next experiment (new lead magnet, new thread, A/B on one sentence).
- Expand marketing/landing-copy.md (if not fully covered in story-003) or ensure it is a clean source for one-paragraph plant blurb + bullets.
- Optionally create a lightweight seller-only LAUNCH/ directory or keep flat — prefer flat to match current.
- Add cross-ref from SALES.md "First 3 honest marketing moves" to LAUNCH-ASSETS.
- Do not enable paid promo (no tokens). Keep OFF channels documented.
- Do not ship launch files inside buyer zip (they are already excluded via REQUIRED in tests).

## Acceptance
- LAUNCH-ASSETS.md contains at least one fully self-contained ready-to-post lead magnet block (full text of 06 or direct "copy this exact text" with the prompt body included).
- At least 3 distinct ready post templates (X, LinkedIn value, Reddit).
- New "Conversion experiments" subsection with format for recording honest results (no claims).
- marketing/landing-copy.md remains tight and usable as plant description.
- SALES.md references the strengthened launch file.
- `pytest -q` and `python -m pytest -q` exit 0 (no new required files added to pack integrity test; launch stays seller-side).
- Gate: pytest -q

## Implementation Notes for Agent (full context)
- Pull the exact body of prompts/06-weekly-reconciliation.md at time of edit for the lead magnet example (keep up to date).
- Example structure to add:
  ```
  ## Ready lead magnet post (X)
  > Most solo founders lose real money every month...
  > 
  > [full short prompt or "Full prompt in the pack: ..."]
  > 
  > Get the full Operator OS Core ($97): https://hermesplant.com/...
  ```
- Record dates honestly (use today's date or "as of this ship").
- Add note: "All posts must link to product or notion only. Never paste paid IP."
- This story is orthogonal to copy tightening (003) and can run after or parallel; 003 may have already cleaned language.

## Testing Criteria
- Gates: pytest -q (and python -m) — must stay green. Existing test does not list LAUNCH-ASSETS as required for buyers.
- Human: a seller can copy the lead magnet block verbatim and post without editing.
- Future loops: the "Conversion experiments" section gives factory a place to log what was tried and what honest signal resulted.
