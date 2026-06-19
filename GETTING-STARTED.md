# Getting Started — your first 30 minutes

**Goal:** Paste your data through the prompts. Get one concrete revenue priority in 30 minutes.

## 30 seconds first
Read `FULFILLMENT.md` (included in your download). It lists exactly what you received and how to verify.

## Prerequisites
- A chat model you paste into (Claude, ChatGPT, Grok, etc.).
- A dashboard: duplicate the Notion template in `notion/NOTION-SETUP.md`, or copy the structure from
  `templates/revenue-command-center.md` into a Sheet or doc.
- Your data: current MRR (or invoices), client/subscriber list, and last week's time split. Bring what
  you have; the first run still produces one decision. Data sharpens after week 1.

## Step 1 — Set up the dashboard (5 min)
Duplicate the Notion template, **or** create four sections in a Sheet/doc:
1. **MRR Log** — Date · MRR · New · Churn · Expansion · Notes
2. **Client Health Tracker** — Client · MRR · Last touch · Score · Status · Next action
3. **Action Log** — Date · Action · Source step · Priority · Outcome
4. **Weekly Report** — where step 07's one-page output goes

(`templates/revenue-command-center.md` has the exact column layouts.)

## Step 2 — MRR Pulse (5 min)
Open `prompts/02-mrr-pulse.md`. Paste your revenue numbers into the prompt. Paste the output into
your **MRR Log** + **Weekly Report**. You now know what moved and why.

## Step 3 — Client Health Scan (8 min)
Open `prompts/03-client-health-scan.md`. Paste your client list (even 3–5 lines each). It returns a
1–10 health score, a status (Healthy / Watch / At Risk / Expansion), and one next action per client.
Paste into your **Client Health Tracker**.

## Step 4 — Act on the flags (5 min)
For any client marked **At Risk** or **Expansion**, open `prompts/04-retention-expansion-plays.md`
and run it for that client. Drop the recommended move into your **Action Log**.

## Step 5 — Reconcile (4 min)
Open `prompts/06-weekly-reconciliation.md`. Paste what you *expected* to be paid vs what actually
landed (from Stripe/PayPal/bank). It flags missed, failed, duplicate, or short payments — the
quiet revenue leaks. Log any corrections in the **MRR Log**.

## Step 6 — Weekly Revenue Review (3 min)
Open `prompts/07-weekly-revenue-review.md`. Paste the outputs from steps 2–5. It returns a one-page
review ending in **the single most important thing to do next week.** Put that at the top of your
**Action Log** and actually do it.

## After week 1
- Every 2–4 weeks, add `prompts/01-time-attention-audit.md` to find where your hours leak.
- Every time you sign a client, run `prompts/05-client-onboarding-sequence.md` once.
- The whole loop drops to ~30 min/week once your dashboard has history.

## A realistic expectation (not a promise)
Week 1 mostly sets up the system. The value compounds: by week 3–4 you'll see your MRR trend, catch
at-risk clients earlier, and stop losing small payments to failed charges. How much time/revenue that
saves depends entirely on your business — track it yourself in the Action Log's Outcome column.

See `UPGRADE.md` for the next tier (v1.1 paid / recurring) when available. Core is the complete one-time system.
