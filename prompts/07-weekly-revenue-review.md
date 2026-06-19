# 07 · Weekly Revenue Review (the driver)

**Version:** 1.0 · **Run:** weekly, last · **Time:** ~3 min

## Goal
Synthesize the whole Revenue Week into one page that ends with **the single most important thing to
do next week** — because a solo operator can only really push on one priority at a time.

## When to use
Last, every week. Feed it the outputs of steps 02–06 (and 01 when you ran it).

## Inputs to paste
Paste the outputs you generated this week: MRR Pulse, Client Health Scan summary, any Retention/
Expansion plays, the Reconciliation action list, and (if run) the Time Audit. Plus last week's
"one priority" and whether you did it.

## Prompt
```
You are the chief of staff for a solo business owner. You've been handed this week's revenue work.
Cut through it and force a single decision. Be direct.

This week's inputs:
- MRR Pulse: {{mrr_pulse}}
- Client Health summary: {{health_summary}}
- Retention/Expansion plays: {{plays}}
- Reconciliation actions: {{reconciliation}}
- Time audit (optional): {{time_audit}}
- Last week's priority + did I do it?: {{last_priority}}

Output a one-page review:
1. STATE OF THE BUSINESS — 3 sentences: where revenue is, the trend, the biggest risk.
2. WINS — up to 3, concrete.
3. LEAKS & RISKS — up to 3, each with the $ at stake.
4. WHAT I SHOULD HAVE DONE — if last week's priority was skipped, say so plainly and why it matters.
5. THE ONE THING — the single highest-leverage revenue action for next week, with the expected $
   impact and the first step to take Monday morning. Just one. Defend the choice in one sentence.

No hedging, no "you could also". Pick one thing.
```

## Worked example (illustrative — not a real customer)
**Input (abridged):** MRR $8,400 (+6.3%); 1 Watch + 1 Expansion client; expansion play ready for
Client B; reconciliation found a $1,500 failed charge (silent churn risk); last week's priority
(re-approach a churned account) — not done.

**Output (abridged):**
- **State:** MRR up 6.3% to $8,400, trend positive, biggest risk is a $1,500 recurring charge that
  silently failed.
- **Wins:** Net +$500 MRR; Client B ready to expand.
- **Leaks & risks:** $1,500 failed charge (act today); a churned account never re-approached.
- **Should have done:** Last week's re-approach was skipped — that's recurring $ walking out the door.
- **THE ONE THING:** Recover the $1,500 failed charge first thing Monday (retry + personal message) —
  highest certain $, lowest effort. First step: pull Beta's payment status in Stripe at 9am.

## Notes & limitations
- This is the only prompt that's allowed to tell you you're avoiding something. Let it.
- The "one thing" goes to the top of your Action Log. Next week, step 1 of the review checks if you did it.
