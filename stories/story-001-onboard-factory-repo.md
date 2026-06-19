# Story 001: onboard Operator OS Core as a factory repo

Make this existing product directory runnable by the Hermes Factory `improve` loop.

## Scope

- Add loop state (`prd.json`, `stories/`, `AGENTS.md`, lane marker).
- Add lightweight repo integrity tests.
- Provide a root `index.html` so `ship` can detect a deployable web target.

## Acceptance

- `python -m pytest -q` exits 0 from repo root.
- `prd.json` contains this story marked `passes: true`.
- Product pack folders and docs remain present and unchanged in meaning.
