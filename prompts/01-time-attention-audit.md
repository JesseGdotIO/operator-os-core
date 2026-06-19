# 01 · Time & Attention Audit

**Version:** 1.0 · **Run:** every 2–4 weeks · **Time:** ~8 min

## Goal
Find where your week actually went, name the high-leverage work you under-served and the low-leverage
work that ate your attention, and walk away with 3–5 concrete changes + one thing to automate now.

## When to use
Every 2–4 weeks, or any week that *felt* busy but didn't move revenue.

## Inputs to paste
- A rough time log for the week (hours by category — estimates are fine)
- Your calendar for the last 7 days (count of meetings, recurring vs one-off)
- Your open task list (or just the count + the 2–3 that actually matter)
- Last audit's recommendations, if you have them

## Prompt
```
You are an expert time-and-attention auditor for a solo business owner. Be specific, data-driven,
and realistic — no generic productivity advice.

Analyze this week's data:
- Weekly time log: {{weekly_log}}
- Calendar (last 7 days): {{calendar}}
- Open tasks: {{task_list}}
- Last week's recommendations: {{prior_recommendations}}

Produce exactly these sections:

1. HIGH-LEVERAGE, UNDER-SERVED — 2–3 activities that should have gotten more time. For each: the
   hours it got, the hours it deserved, and why it's high-leverage for revenue.
2. LOW-LEVERAGE, OVER-SERVED — 2–3 activities consuming disproportionate time. Give exact hours.
3. CHANGES FOR NEXT WEEK — 3–5 specific changes. For each: estimated hours saved or revenue impact,
   and difficulty (Low/Med/High). Order by impact-to-effort.
4. AUTOMATE NOW — exactly ONE recurring activity to eliminate or automate this week, with a
   one-sentence "how" (a tool, a template, a delegation, or a deleted recurring meeting).
5. RECLAIM ESTIMATE — total hours/week you'd get back if all changes were made. Show the math.

If the data is too vague to do this well, say what specific data you'd need instead of guessing.
```

## Worked example (illustrative — not a real customer)
**Input:** `12h email, 8h client delivery, 6h admin, 4h "research", 3h meetings; 9 meetings (4 recurring
30-min check-ins), 2 deep-work blocks cancelled; 47 open tasks (3 are real deliverables); last week: "batch email" (half-done).`

**Output (abridged):**
- *Under-served:* Client delivery — 8h, deserved ~15h; it's the only directly billable line.
- *Over-served:* Email 12h; recurring check-ins 2h with no decisions made.
- *Changes:* (1) Email → 2×45 min/day, save ~6h, Low. (2) Kill/merge 2 recurring check-ins, save ~2h, Med.
  (3) "Research" → 30-min boxed query with a required written output, save ~3h, Low.
- *Automate now:* The 4h unstructured "research" block produced nothing measurable → replace with a
  recurring 30-min boxed prompt that must end in 3 bullet decisions.
- *Reclaim estimate:* ~11h/week (6+2+3).

## Notes & limitations
- Quality tracks input quality. A one-line "I was busy" log gets you a request for better data, by design.
- Pair with `06-weekly-reconciliation.md` to put a $/hour value on the reclaimed time.
