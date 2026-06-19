# 06 · Weekly Reconciliation

**Version:** 1.0 · **Run:** weekly · **Time:** ~4 min

## Goal
Catch the quiet revenue leaks — failed charges, missed invoices, duplicate or short payments,
forgotten renewals — by reconciling what you *expected* to collect against what actually landed.
This is the step most solopreneurs skip and the one that pays for the pack.

## When to use
Weekly, after the MRR Pulse. Pull your actual payments from Stripe/PayPal/bank for the period.

## Inputs to paste
Two lists: (A) what you **expected** to be paid this period (recurring subs + invoices due), and
(B) what **actually** landed (processor/bank deposits). Amounts and names are enough.

## Prompt
```
You are a meticulous bookkeeper for a solo business. Your job is to find discrepancies, not to
reassure. Be precise with numbers.

EXPECTED this period:
{{expected_payments}}

ACTUAL received this period:
{{actual_payments}}

Output:
1. RECONCILED — items that match (count + total $). Brief.
2. DISCREPANCIES — a table of every mismatch: name, expected $, actual $, gap $, and the most likely
   cause (failed charge / not invoiced / duplicate / partial / refund / timing). Sort by gap $ desc.
3. AT-RISK RECURRING — any subscription that was expected but didn't arrive (possible silent churn or
   failed card) — these need action TODAY.
4. ACTION LIST — for each discrepancy, the one step to resolve it (resend invoice, retry charge,
   refund duplicate, follow up), ordered by $ at stake.
5. NET — total $ currently unaccounted for this period.

Never assume a missing payment is fine. If you can't classify a gap, mark it "investigate".
```

## Worked example (illustrative — not a real customer)
**Input:** `Expected: Acme $2,000 (sub), Beta $1,500 (sub), Gamma $800 (invoice #34). Actual: Acme $2,000, Gamma $800, Delta $2,000 (x2 same day).`

**Output (abridged):**
- Reconciled: 2 items, $2,800.
- Discrepancies: **Beta** expected $1,500, actual $0, gap −$1,500 → likely **failed charge / silent
  churn** (investigate today). **Delta** paid **twice** $2,000 → likely **duplicate**, refund one.
- At-risk recurring: Beta — retry card / reach out now.
- Net unaccounted: −$1,500 owed in + $2,000 over-collected to refund.

## Notes & limitations
- You don't need accounting software — two pasted lists work. Stripe's payments export is ideal for (B).
- Pairs with `02-mrr-pulse.md`: corrections here update your MRR Log so the Pulse stays honest.
