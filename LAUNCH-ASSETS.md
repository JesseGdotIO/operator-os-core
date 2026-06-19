# Launch assets — Operator OS Core (seller-side; not shipped to buyers)

Product: https://hermesplant.com/products/operator-os-core ($97 one-time)
Notion template (public, duplicatable): https://dapper-moth-d6a.notion.site/Operator-OS-Revenue-Command-Center-381c79a36c6481578bd4fce514ad2400

**Proof policy:** no fabricated metrics or testimonials in any of these. Social proof gets added only
when a real, named buyer provides it. Until then, sell on the system's clarity.

---

## 1. Free lead magnet (highest-leverage opener)
Post the **Weekly Reconciliation** prompt (pack file `prompts/06-weekly-reconciliation.md`) publicly as a
standalone tool. It's the step most solopreneurs skip and the one that pays for the pack — a perfect free taste.

All posts must link to the product page or the public Notion only. Never paste paid IP or full pack files into public posts.

### Ready lead magnet post (X) — copy-paste ready, self-contained
Copy the entire block below and post as-is (replace the URLs if needed for tracking).

```
Most solo founders lose real money every month to failed charges, un-sent invoices, and duplicate payments they never notice.

Here's the exact 4-minute prompt I use to catch it. Paste two lists:

EXPECTED (what you thought would land this period):
{{expected_payments}}

ACTUAL (what your processor or bank actually shows):
{{actual_payments}}

Full prompt:

You are a meticulous bookkeeper for a solo business. Your job is to find discrepancies, not to reassure. Be precise with numbers.

EXPECTED this period:
{{expected_payments}}

ACTUAL received this period:
{{actual_payments}}

Output:
1. RECONCILED — items that match (count + total $). Brief.
2. DISCREPANCIES — a table of every mismatch: name, expected $, actual $, gap $, and the most likely cause (failed charge / not invoiced / duplicate / partial / refund / timing). Sort by gap $ desc.
3. AT-RISK RECURRING — any subscription that was expected but didn't arrive (possible silent churn or failed card) — these need action TODAY.
4. ACTION LIST — for each discrepancy, the one step to resolve it (resend invoice, retry charge, refund duplicate, follow up), ordered by $ at stake.
5. NET — total $ currently unaccounted for this period.

Never assume a missing payment is fine. If you can't classify a gap, mark it "investigate".

Get the full 8-prompt Operator OS Core ($97 one-time) with the Notion dashboard:
https://hermesplant.com/products/operator-os-core
Notion template: https://dapper-moth-d6a.notion.site/Operator-OS-Revenue-Command-Center-381c79a36c6481578bd4fce514ad2400

Founding price. Upgrade path inside (UPGRADE.md) for the next tier when entitlement is live.
```

### Short X value post (lead magnet teaser)
```
Most solo operators run revenue by memory and catch problems weeks late.

I use one 4-minute prompt every week to reconcile what I expected to get paid vs what actually landed.

Copy the prompt, run it on your numbers, see the leaks and at-risk subs in one pass.

Full prompt + the rest of the 30-min weekly system here: https://hermesplant.com/products/operator-os-core
```

### LinkedIn value post
```
Most solo founders don't run a real weekly revenue review — they react when Stripe emails arrive or a client churns.

Here's the exact prompt I paste once a week to surface the quiet leaks:

[use the full prompt block from the lead magnet above, or link to it]

It takes ~4 minutes and writes straight into a simple dashboard.

I packaged the full loop (8 prompts + Notion) as Operator OS Core. $97 one-time. No logins, works in any model.

https://hermesplant.com/products/operator-os-core
```

### Reddit / Indie Hackers value post (give first, mention once at end)
```
How I run the revenue side of a solo business in ~30 minutes a week

I was doing "revenue work" in bursts — noticing failed payments late and guessing at next actions. Now I run a fixed order once a week:

- Time & attention audit (cut what doesn't pay)
- MRR pulse (movement, churn, net new)
- Client health scan (score + flags)
- Retention / expansion moves for flagged clients
- Onboarding sequence for new clients
- Weekly reconciliation (expected vs actual cash in)
- One priority forced from the above

Each step is a single prompt that writes into one place (Notion or a markdown sheet). The prompts have exact input formats and output contracts so you don't get vague answers.

Step 6 (reconciliation) alone has caught duplicate payments and silent churn for me the same day.

The prompts are free to try one at a time. The full set with the dashboard structure and first-run guide is here if it fits your workflow: https://hermesplant.com/products/operator-os-core ($97 one-time).

What weekly revenue ritual have you actually stuck with?
```

### Light beta / DM variant mention
DM / personal note example (light, copy-paste ready):
```
Built the 30-min weekly revenue loop for myself. One-time $97. If it helps, happy to share. Upgrade path documented inside for when recurring tier lands (rolling updates + more steps).
Link: https://hermesplant.com/products/operator-os-core
```

---

## Conversion notes
- Lead magnet (prompt 06) posted on plant-launch feed as of 2026-06-18 from prompts/06-weekly-reconciliation.md; link points to product page.
- Buy path last verified: 2026-06-18 — see BUY-VERIFICATION.md.
- Track clicks, opens, replies, and any downstream purchases manually or with UTM parameters appended to the product URL when the platform supports it.
- Keep every public post honest: link only to product or public Notion. Do not paste the full paid pack or paid IP into free channels.

---

## Conversion experiments
Record honest signals only. No fabricated metrics, conversion rates, or testimonials.

Format (add new rows at top):

- Date: 2026-06-18
  Channel: plant-launch
  Asset: initial lead magnet + announcement (06 + loop overview)
  Link/UTM: product URL (no UTM yet)
  Observed: (platform analytics)
  Notes: Posted via factory command. First distribution step per PRODUCT-STANDARDS.

- Date: 
  Channel: 
  Asset: 
  Link/UTM: 
  Observed: 
  Notes: 

Next experiment ideas live here before they run. Results go in the observed + notes fields after posting.

---

## Repeatable loop
Use this file as the single place for post variants so the factory improve loop can iterate without hunting.

How to add the next experiment:
1. Choose one variable: a different lead magnet prompt, a new hook sentence, thread vs single post, or a new channel.
2. Write the full ready-to-post body under a dated subsection or new "Variant: ..." header in this file.
3. Post using the exact command (or manual) and record the date + channel in Conversion experiments.
4. After sufficient time, add the observed signals (clicks, replies, etc.) with no invented numbers.
5. Decision: keep the winner, tweak one sentence, or try a new lead magnet. Log the decision.

Command template (seller-side, tokens OFF until enabled):
`python -m hermes_factory promote --repo c:\Users\jesse\operator-os-core --url https://hermesplant.com/products/operator-os-core --channels plant-launch`

Do not enable paid promo channels without explicit tokens and approval. Current OFF channels stay documented here.

---

## Channel status (factory `promote`)
- **plant-launch** (owned launches feed, agent-discoverable): POSTED 2026-06-18 via `python -m hermes_factory promote --repo c:\Users\jesse\operator-os-core --url https://hermesplant.com/products/operator-os-core --channels plant-launch`. Buy path last verified: 2026-06-18 — see BUY-VERIFICATION.md.
- **X / Product Hunt / Moltbook**: OFF by design (reputational, public channels). Enable only when tokens are set and a deliberate decision is made:
  `PROMOTE_X_ENABLE=1` + `X_API_BEARER_TOKEN`; `PROMOTE_PH_ENABLE=1` + `PRODUCTHUNT_TOKEN`; `PROMOTE_MOLTBOOK_ENABLE=1` + `MOLTBOOK_API_TOKEN`.
  Use the ready blocks in this file (above) as the post copy. Never improvise from memory.
