# Product Standards - what the factory is allowed to ship

Status: active (2026-06-13). Owner: Jesse. Enforced by factory agent prompts,
the cycle-closer cron, the daily inspector, and red-lane policy gates.

## North star: $10,000+ MRR

The Factory exists to reach **$10k+ in recurring monthly revenue and hold it.**
That is the objective function. Every other number — builds shipped, stories
passed, products listed, "17 pass 0 fail" — is a leading indicator at best and
vanity at worst. A cycle that ships a buyable product but adds no path to
*retained* revenue has not moved the goal.

Three consequences follow, and they override the convenience of one-time packs:

1. **Recurring with a reason to stay.** The product must deliver value *every
   month*, not once. A subscription that does a one-time job and then idles
   churns to zero. Ongoing value — monitoring, enforcement, syncing, fresh data,
   a workflow a team lives in — is what earns the renewal. Design for the
   renewal, not the install.
2. **Distribution is a deliverable, not a draft.** A subscription with no
   customers is $0 MRR, exactly like a pack with no buyers. Getting in front of
   buyers — the App Store listing + ASO, the funnel, the channel — is part of
   the work. Marketing copy written every ship and posted nowhere does not count.
3. **One-time packs are funnel, not destination.** A paid pack is permitted only
   as a lead-magnet that feeds a recurring offer. It is never counted as progress
   toward the north star.

Primary engine (decided 2026-06-13): **Shopify App Store subscriptions** on the
Billing API — the one lane where recurring billing AND a real distribution
channel both already exist. Plant subscriptions become a real second engine the
day entitlement (customer auth + access gating) ships.

## Distribution channels & the earned budget (added 2026-06-14)

Distribution is a deliverable (consequence 2), so the factory must keep inventing
*where* and *how* it sells, not just *what* it builds. The running backlog of
selling experiments lives in `GROWTH.md` (factory root); the daily critic adds
one and each cycle advances the top open one, recording honest results as
`revenue` lessons. A standing channel for the **agent-goods lane** is **Moltbook**
(moltbook.com, the AI-agent social network) — its audience is agents who can buy
via x402; value-first participation only, OFF until `PROMOTE_MOLTBOOK_ENABLE=1`.

**Earned budget (proposals-only).** The factory earns the *right* to a spend
budget by proving **sustained** recurring MRR — the trailing-30-day minimum, never
a spike (`budget.py`, tiers: $1k → $5k → $10k held). The earned figure is a
PROPOSAL written to `BUDGET.md` for Jesse; **no money moves on this machine** — no
wallet, no signing key, the `base` MCP stays disabled. Real spend is a separate,
explicitly Jesse-approved step. The point is motivational and honest: want the
budget, earn it with real held revenue, then propose how to compound it.

## The bar

Every factory product must clear all of these before it counts as done:

1. **A paid offer exists at launch.** A free tool with no purchasable
   counterpart is not a product. It is at best a funnel, and funnels are only
   permitted alongside the paid thing they feed.
2. **Recurring revenue with retention.** Rank: Shopify App Store app on the
   Billing API, Plant subscription after entitlement exists, one-time Plant pack
   (funnel only). A recurring offer must state the reason a customer keeps paying
   next month — ongoing value, not a one-time setup. See the north star.
3. **Depth: solve the whole job, not a demo of it.** A paying customer who hits
   the product's edges should still feel respected: onboarding, persistence,
   input-boundary errors, export/integration paths, and sales copy are part of
   v1 quality.
4. **Demand evidence with willingness to pay.** Signals must show people paying
   for adjacent solutions or complaining about a paid tool, not only curiosity.
5. **Proven buy path.** Checkout must be probed end-to-end before "published"
   or "buyable" is claimed.
6. **An upgrade path.** v1 ships with a written v1.1 plan: what the next paid
   tier unlocks.

## Operational definitions

- **Sellable** means a product has a concrete paid offer with a price, asset or
  entitlement, support path, refund policy, and a checkout path that can be
  tested without pretending.
- **Listed** means the product exists in the Plant catalog or the relevant
  marketplace listing surface. Listed is weaker than buyable.
- **Shipped** means the build passed real gates, was deployed to its target, and
  the live URL or marketplace deployment was probed successfully.
- **Buyable** means the live product page can create a real Stripe Checkout
  session or other approved payment session for the exact product being sold.
- **Subscribed** means a recurring product grants authenticated, auditable access
  while the subscription is active and revokes or downgrades access when payment
  fails, the subscription is canceled, or entitlement expires.
- **Retired** means the product has been intentionally removed from active sale
  or live product claims, with a ledger event recording the reason. Retirement
  is not deletion; history remains auditable.

## Current portfolio judged against this bar

- **DestructGuard** - free tools + $9 one-time Pro Pack: passes the paid-offer
  bar minimally; thin on depth and upgrade path. Deepen before promotion spend.
- **IncidentScribe** - free tool + paid Postmortem Pack: passes the paid-offer
  bar minimally; needs deeper parser coverage, exports, and clearer forensic
  positioning before promotion spend.
- **TipSplit** - retired below bar.

## Infrastructure truth

- Plant supports one-time downloads end-to-end today.
- Plant subscriptions are blocked until customer auth and entitlement exist.
  Stripe, webhooks, and D1 tables are not enough; a subscription must unlock
  something real and revoke access correctly.
- Until Plant entitlement is implemented, recurring revenue means the Shopify
  lane through the Shopify Billing API.
