# Notion template — setup

Operator OS Core ships with a ready-made Notion dashboard: the **Revenue Command Center**, with three
databases (MRR Log, Client Health Tracker, Action Log) already structured for the weekly loop.

## Duplicate it (30 seconds)
1. Open the template: **[Operator OS — Revenue Command Center](https://dapper-moth-d6a.notion.site/Operator-OS-Revenue-Command-Center-381c79a36c6481578bd4fce514ad2400)**
2. Click **Duplicate** (top-right) to copy it into your own Notion workspace.
3. Delete the three rows marked **"Example — delete me"** and start adding your own.

> Don't use Notion? Use the plain-text versions in `../templates/` (MRR Log, Client Health Tracker,
> Action Log) in a Google Sheet or any doc. Same columns, same loop.

## What's in it
- **MRR Log** — one row per week (Week Of · MRR · New · Expansion · Churn · Net · Notes). Filled by
  the MRR Pulse (prompt 02), corrected by Reconciliation (06).
- **Client Health Tracker** — one row per client (Score · Status · Next Action · Priority). Updated
  weekly by the Client Health Scan (03).
- **Action Log** — every recommendation from the loop, with a Done checkbox and an Outcome column.
  The Weekly Revenue Review (07) checks your High-priority items here each week.
- **Weekly Report** section on the page — paste each week's Review one-pager, newest on top.

## The weekly ritual
Put a recurring 30-minute "Revenue Week" block on your calendar (Monday morning works). Run prompts
02 → 03 → 06 → 07 every week; add 01 every few weeks; run 05 whenever you sign a client. That's it.
