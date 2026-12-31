# PRD and Strategy

## 1. Target user and job

**User:** An operations or finance manager at a small business who checks vendor invoices against purchase orders before payment.

**This is still a hypothesis.** In our [survey](01_user_research.md), 9 of 15 respondents chose "Other", 5 Operations or Administration and 1 Student Club Finance or Vendor Management.

**Job:** When a vendor invoice arrives, I want to see what doesn't match the purchase order, with proof, so I can pay or hold it without rechecking every line.

## 2. The three causes and our response

| Cause of the Week-3 drop-off | Our response |
|---|---|
| Trust collapses after one confident mistake | Never guess a value; a person approves every payment |
| Nobody knows when to check | Show only mismatched or uncertain fields, with the source |
| Value comes too slowly | Upload two files, no integrations. Target: first result in under 2 minutes |

## 3. Sprint scope

### Feature 1: Invoice vs purchase order check
- Upload one invoice and its purchase order.
- Compare vendor, buyer, PO number, items, quantities, rates, GST and totals. Flag repeated lines within the invoice.
- Show **Pay** or **Hold** first, then the difference (only if it can be calculated reliably) and the problem fields, each beside its source.
- **Pay** means "ready for a person to approve". **Hold** means something needs checking.

**Why:** 12 of 15 wanted to see the original bill and its details before approving. In our [teardown](02_competitive_teardown.md), answers were long to read.

### Feature 2: Uncertainty flags
- Say whether a value is missing, unreadable or conflicting.
- Never estimate or fill in a financial value.
- Never state that an order is approved unless a document shows it.
- No Pay while a critical field (vendor, PO number, rate or total) is unresolved.
- No confidence percentage in this sprint, because we have not tested whether one would be reliable. We state what is uncertain and why.

**Why:** 8 of 15 wanted to be told clearly what the AI is unsure about, and 4 wanted the exact details highlighted. In one test, [Notion AI showed an implied pen price](assets/notion_task2_a.png) with a caveat that was easy to miss.

### Feature 3: Review, approve and log
- A person can correct a value, override the advice with a reason, approve or reject.
- Every payment needs human approval. The product never pays.
- The log records who, when, old value, new value, decision and reason.

**Why:** 9 of 15 wanted approval on every payment (5) or would never let AI approve payments (4).

## 4. Anti-roadmap

| Feature we cut | Reason |
|---|---|
| Automatic approval or payment | **Risk:** a wrong payment may be hard to reverse |
| Accounting, Excel and email integrations | **Effort:** too much for this sprint, although 2 of 15 (R6, R10) mentioned wanting it |
| Chat assistant | **User need:** the job is a quick check, and a chat adds more text to read, and answers in our tests were already long |
| Automatic learning from corrections | **Risk:** a wrong correction could repeat. 9 of 15 want corrections remembered, so we log them now and decide on reuse later |

## 5. AI failure matrix

| Situation | UX pattern | Exact microcopy | Fallback | Feedback signal |
|---|---|---|---|---|
| Invoice half unreadable | Highlight the field; block Pay | "I can't read this value. Please check the original and type it in." | Manual entry, or ask the vendor for a clear copy | Field, typed value |
| Sources conflict (two PO versions) | Both values side by side; block Pay | "These purchase orders give different rates. Which one is current?" | Hold and ask the purchase approver | Version chosen, reason |
| User overrides the AI | Require a short reason | "You're changing my suggestion. What did I miss?" | The person's decision is saved; the original advice stays in the log | Suggestion, decision, reason |
| Payment above $1,000 (about ₹93,000, late December 2026) or a refund | Second confirmation showing vendor and amount | "You're approving [amount] to [vendor]. This may not be reversible. Confirm?" | Cancel and return to Hold | Confirmed or cancelled, time taken |
| Response slower than 8 seconds | Progress message with a manual option | "This is taking longer than usual. You can wait or check this invoice yourself." | Manual review | Wait time, cancellations |
| Missing data (no PO) | Gap banner; block Pay | "No purchase order found. I can't check this invoice without one." | Upload the PO or leave on Hold | PO uploaded or left on Hold |

## 6. Four-week plan

| Week | AI Engineer | Full-Stack Engineer |
|---|---|---|
| 1 | Extract fields from one-page invoices and POs | Upload and document viewer |
| 2 | Matching, calculation checks and flags (totals checked by code, not by the AI) | Results screen with source evidence |
| 3 | Missing, unreadable and conflict cases | Review, approval and audit log |
| 4 | Accuracy testing and fixes | Failure states, testing and fixes |

**Test cases:** clean match, wrong rate, wrong quantity, wrong GST, wrong total, different vendor, missing PO number, blank price, unreadable scan, repeated line. Any problem invoice marked **Pay** is a critical failure.

Success measures and the ship-or-kill rule are in [05_metrics_and_experiment.md](05_metrics_and_experiment.md).

## 7. Trade-off

Requiring approval for every payment makes the product slower than auto-pay. We accept this because trust is the problem we are solving, and save time by narrowing what the person has to check.

## 8. Limits of the evidence

The survey measures stated preferences, not observed behaviour. The teardown used made-up documents and ran each test once. In Task 2, ChatGPT had the PO and Notion AI did not.
