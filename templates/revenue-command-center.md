# Revenue Command Center — dashboard spec

The dashboard the weekly loop runs on. Build it once in Notion (see `notion/NOTION-SETUP.md`) or in a
Google Sheet / plain doc using the four structures below. Nothing here is fancy — the value is the
*ritual* of filling it in weekly and acting on it.

## 1. MRR Log  (`mrr-log.md`)
One row per week. The MRR Pulse (02) reads and updates this; Reconciliation (06) corrects it.

| Date | MRR | New | Expansion | Churn | Net | Notes |
|------|-----|-----|-----------|-------|-----|-------|
| 2026-06-08 | 8400 | 600 | 200 | 300 | 500 | price-objection churn |

## 2. Client Health Tracker  (`client-health-tracker.md`)
One row per client, updated weekly by the Health Scan (03).

| Client | MRR | Last touch | Score | Status | Next action | Priority |
|--------|-----|-----------|-------|--------|-------------|----------|
| Client A | 2000 | 2026-06-01 | 6 | Watch | case study + 15-min check-in | Med |

## 3. Action Log  (`action-log.md`)
Every recommendation that comes out of the loop, plus whether you did it and what happened. This is
your accountability surface — step 07 checks last week's "one thing" here.

| Date | Action | Source step | Priority | Done? | Outcome |
|------|--------|-------------|----------|-------|---------|
| 2026-06-08 | Recover $1,500 failed charge | 06/07 | High | ☐ | |

## 4. Weekly Report
A running doc (newest on top) where you paste the **Weekly Revenue Review (07)** one-pager each week.
Over time this is the story of your business — and the single best thing to re-read before any pricing,
hiring, or focus decision.

---

### Optional automation hooks (no code required to start)
- **MRR Log:** export Stripe's weekly payments to a Sheet, paste into prompt 02. Later, a Zap/Make
  scenario can append the row automatically.
- **Reconciliation:** Stripe → Reports → Payments export is the cleanest "actual received" list for 06.
- **Reminder:** a recurring Monday calendar block titled "Revenue Week (30 min)" is the whole
  automation most people need. The system fails from being skipped, not from lack of tooling.
