# 00 · The Revenue Week (how the prompts chain)

This is the operating system, not just a pile of prompts. The 8 prompts are designed to run **in
order, once a week**, each one feeding the next. Here's the chain and what each step writes into your
dashboard.

```
                ┌─────────────────────────────────────────────────────┐
                │              THE 30-MINUTE REVENUE WEEK               │
                └─────────────────────────────────────────────────────┘

  YOUR INPUTS                 PROMPT                       WRITES TO (dashboard)
  ─────────────────────────────────────────────────────────────────────────────
  calendar + time log   →  01 Time & Attention Audit   →  Action Log (what to cut)
  revenue numbers       →  02 MRR Pulse                →  MRR Log + Weekly Report
  client list + notes   →  03 Client Health Scan       →  Client Health Tracker
  flagged clients       →  04 Retention & Expansion    →  Action Log (per client)
  any new client        →  05 Onboarding Sequence      →  that client's onboarding plan
  payments vs expected  →  06 Weekly Reconciliation    →  MRR Log (corrections) + flags
  all of the above      →  07 Weekly Revenue Review    →  the ONE priority for next week
```

## The 30-minute ritual
You don't run all 8 from scratch every week. Steady-state looks like:

- **Every week (~30 min):** 02 MRR Pulse → 03 Client Health Scan → 06 Reconciliation → 07 Review.
  These four are the heartbeat.
- **When a client is flagged** by step 03: run 04 Retention & Expansion for that client.
- **When you sign a new client:** run 05 Onboarding once to generate their 30/60/90 plan.
- **Every 2–4 weeks:** run 01 Time & Attention Audit to re-check where your hours go.

## Why "in order" matters
- 02 tells you *what moved* (the money). 03 tells you *who's behind it* (the clients). 04 turns
  at-risk/expansion flags into *moves*. 06 makes sure the money you think you have is real. 07 reads
  all of it and forces a single decision — because a solopreneur can only really push on one thing
  a week.
- Each prompt's output is written to be the *input* of the next where relevant (e.g., 03's flags are
  04's input; 07 reads the whole dashboard).

## Model notes
- Written for and tested on frontier chat models (Claude, GPT-class, Grok-class). Any current
  top-tier model works.
- These are **operator prompts**: they assume you paste in real data. Vague inputs → vague outputs.
  The Getting Started guide shows exactly what to paste.
- Nothing here calls an API or needs code. It's prompts + a dashboard. (Automation hooks are
  optional and described in `templates/`.)

Next: open `GETTING-STARTED.md` and do your first 30 minutes.
