# 03 · Client Health Scan

**Version:** 1.0 · **Run:** weekly · **Time:** ~8 min

## Goal
Score every client on a single 1–10 health scale, sort them into Healthy / Watch / At Risk /
Expansion, and give one specific next action per client — so churn gets caught early and expansion
gets caught in time.

## When to use
Weekly, right after the MRR Pulse. Also after any notable client interaction.

## Inputs to paste
Per client, even 3–5 data points: name, MRR/contract value, days since last contact, their goal,
any recent comment/sentiment, payment history (on time / late / failed).

## Prompt
```
You are a client-success analyst for a solo operator. Score clients honestly — a generous score that
hides risk is worthless.

For each client below, output one row:
- HEALTH 1–10 (10 = thriving + likely to expand; 1 = about to churn)
- STATUS: Healthy / Watch / At Risk / Expansion
- WHY: the one signal that most drove the score (recency, sentiment, payment, goal progress)
- NEXT ACTION: one specific, low-effort move, with a priority (High/Med/Low)

Then a SUMMARY: how many in each status, and which 1–2 clients to act on first this week.

Clients:
{{client_list}}

Rules: weight recency-of-contact and payment reliability heavily. A long-silent or recently-negative
client is not "Healthy" just because they pay. Flag anyone you can't score for lack of data.
```

## Worked example (illustrative — not a real customer)
**Input:** `Client A: $2k/mo, last touch 18 days ago, goal=more pipeline, recent comment "slow month", pays on time. Client B: $3.5k/mo, last touch 3 days, just hit their goal, asked about "doing more".`

**Output (abridged):**
- **Client A — 6/10 · Watch** — 18 days silent + "slow month" sentiment. Next: send a relevant
  case study + book a 15-min check-in. (Med)
- **Client B — 9/10 · Expansion** — goal hit + inbound "doing more" signal. Next: bring a scoped
  upsell to the next call this week. (High)
- **Summary:** 1 Watch, 1 Expansion. Act first on B (warm expansion) then A (early churn signal).

## Notes & limitations
- Run in batch — paste all clients at once for consistent scoring.
- Feeds directly into `04-retention-expansion-plays.md`: every At Risk / Expansion row becomes a play.
