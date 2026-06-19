# 02 · MRR Pulse

**Version:** 1.0 · **Run:** weekly (the heartbeat) · **Time:** ~5 min

## Goal
Turn raw revenue numbers into a clean weekly read: current MRR, what moved and why, churn and its
reason, expansion opportunities, and the one revenue action that matters this week.

## When to use
Every week, first thing in your Revenue Week. Standalone is fine too.

## Inputs to paste
Whatever you have: current MRR, new subscriptions/retainers, churned accounts (with reason if known),
expansions/upgrades, one-time payments. Last week's MRR if you have it (for the delta).

## Prompt
```
You are a revenue operations analyst for a solo business. Be concise and decision-oriented.

Input — this period's revenue data:
{{revenue_data}}
Prior period MRR (if provided): {{prior_mrr}}

Output a weekly MRR report, under 250 words, with:
- CURRENT MRR and the change vs prior period (absolute + %). If prior is missing, say "baseline".
- MOVEMENT breakdown: new MRR, expansion MRR, churned MRR, net new. Use a small table.
- CHURN: each churned account, $ amount, and the reason if known. If reasons are missing, flag that
  as a gap to start capturing.
- EXPANSION: up to 3 accounts most likely to expand, and the trigger to use.
- ONE ACTION: the single highest-$ revenue move for this week, with priority and why.

Do not invent numbers. If something can't be computed from the input, say so.
```

## Worked example (illustrative — not a real customer)
**Input:** `Current MRR $8,400. New: 2 subs (+$600). Churn: 1 ($300, "too expensive right now"). Expansion: 1 (+$200). Prior MRR: $7,900.`

**Output (abridged):**
- **Current MRR: $8,400 (+$500, +6.3% vs prior)**
- Movement: New +$600 · Expansion +$200 · Churn −$300 · **Net +$500**
- Churn: 1 account ($300) — price objection. Gap: capture a one-line reason on every cancel.
- Expansion: the +$200 account just upgraded — ask for a referral while goodwill is high.
- **Action (High):** Re-approach the churned account with a lower-tier/annual option within 7 days —
  "too expensive right now" is a packaging objection, not a value rejection.

## Notes & limitations
- Cleanest with a simple revenue log (the `templates/mrr-log.md` columns). One row per week is enough.
- It will not fabricate a trend from a single data point — the trend appears after ~4 weeks of rows.
