# 05 · Client Onboarding Sequence

**Version:** 1.0 · **Run:** once per new client · **Time:** ~5 min

## Goal
Generate a repeatable first-30/60/90-day plan for any new client that builds trust early, surfaces
the first win fast, and sets up a natural expansion conversation by day 90 — so good clients stay
and grow instead of quietly fading.

## When to use
The day you sign a new client or subscriber. Run it once; reuse the structure for every client.

## Inputs to paste
Client name, what they bought (scope + value), their stated goal, their likely first "quick win,"
and how hands-on they want to be.

## Prompt
```
You are a client-success strategist designing an onboarding a solo operator can actually run without
a team. Favor automation and templates over live meetings.

New client: {{client_profile}}
What they bought: {{scope_and_value}}
Their goal: {{goal}}
Likely first quick win: {{quick_win}}

Output a 30 / 60 / 90-day onboarding sequence. For each phase:
- 3 touchpoints (label each: email / call / async update / automated trigger)
- The objective of the phase in one line (Trust → First Win → Expansion-ready)
- One thing to send or set up that you can template and reuse for future clients

At day 30 include the FIRST WIN you'll engineer and report. At day 90 include a natural expansion
or renewal conversation tied to their goal. Keep every touchpoint low-effort for one person.
```

## Worked example (illustrative — not a real customer)
**Input:** `Acme Co, bought a $2k/mo content retainer, goal = inbound leads from content, likely first win = one piece that ranks or gets shared, wants light-touch.`

**Output (abridged):**
- **Days 1–30 — Trust.** (1) Welcome email + a 1-page "how we work" doc *(template this)*. (2) Kickoff
  async Loom instead of a meeting. (3) Day-21 progress note. **First win:** ship one standout piece +
  show early traction.
- **Days 31–60 — Momentum.** Shared dashboard link (automated), a mid-point check-in email, a "what's
  working" summary.
- **Days 61–90 — Expansion-ready.** Results recap tied to "inbound leads," a case-study ask, and a
  scoped offer to add distribution (e.g., repurposing) — raised on the 90-day call.

## Notes & limitations
- The "template this" items are the point — after 2–3 clients you have a reusable onboarding kit.
- Tied into `04`: a healthy day-90 client is usually an Expansion flag.
