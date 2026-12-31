# 05 – Metrics and Experiment

## Product Context

This product is an AI-powered invoice verification assistant for SMB Finance and Operations Managers. It helps users review vendor invoices, identify discrepancies, understand verification results, and make informed approval decisions.

The goal is to improve review efficiency without compromising trust, transparency, and financial accuracy.

## 1. North Star Metric

Correct Invoice Decision Rate

Percentage of reviewed invoices where the final decision (Approve, Reject, or Request Further Review) matches the independently verified correct outcome.

Formula:

Correctly decided invoices / Total audited invoices × 100

Target: At least 95%.

This measures whether the product helps users make accurate decisions rather than simply processing more invoices.

## 2. Activation Metric

First Invoice Verification Completion Rate

Percentage of new users who successfully upload and complete verification of their first invoice within 10 minutes of starting onboarding.

Formula:

New users completing their first invoice verification within 10 minutes / Total new users × 100

Target:At least 80%.

This indicates whether users can reach the product's first useful result quickly.

## 3. Retention Metric

Weekly Active Reviewer Rate

Percentage of users who return and complete invoice reviews in a subsequent week.

Formula:

Users completing at least one invoice review in the following week / Users who completed a review in the initial week × 100

Target: At least 60%.

This helps measure whether users continue finding value in the product.

## 4. AI Guardrail Metrics

### A. Recommendation Override Rate

Percentage of reviewed invoices where the human decision differs from the system recommendation.

**Formula:**

Overridden recommendations / Total reviewed invoices × 100

**Target:** Below 15%.

A high override rate may indicate that the system's recommendations need improvement.

### B. Silent Error Rate

Percentage of audited invoices where the system produces an incorrect extraction or verification result without displaying a warning.

**Formula:**

Incorrect results without warnings / Total audited invoices × 100

**Target:** Below 1%.

This is especially important because an undetected error could lead to an incorrect financial decision.

## 5. Ship-or-Kill Rule: Shadow Mode to Assisted Review

During Shadow Mode, the system generates invoice verification results and recommendations, but human reviewers make all final decisions.

The system's recommendations are compared against independently verified outcomes to evaluate accuracy and reliability.

**Evaluation Period:** 2 weeks, with at least 100 invoices reviewed.

### Ship to Assisted Review if:

- Correct Invoice Decision Rate is at least 95%.
- Recommendation Override Rate is below 15%.
- Silent Error Rate is below 1%.
- No critical financial error remains unresolved.

### Kill or Extend Shadow Mode if:

Any of the above conditions are not met.

The team will investigate errors, improve extraction and verification rules, and repeat the evaluation before enabling Assisted Review.

In Assisted Review, the system can recommend actions and highlight evidence, but a human reviewer must approve every invoice decision.

## 6. Measurement Plan

Metrics will be evaluated using invoice records, human review decisions, audit results, and user activity.

| Metric | Data Source | Measurement Frequency |
|---|---|---|
| Correct Invoice Decision Rate | Verified invoice outcomes and human decisions | Weekly |
| First Invoice Verification Completion Rate | User onboarding and invoice records | Weekly |
| Weekly Active Reviewer Rate | User activity and review records | Weekly |
| Recommendation Override Rate | System recommendations and human decisions | Weekly |
| Silent Error Rate | Invoice audit records and verification findings | Weekly |

The initial targets are proposed success thresholds, not measured product results. They will be validated through real usage and testing.

The product will prioritise accuracy, transparency, and user trust over automation speed.

## 7. Experiment Execution Plan

### Objective

Evaluate whether the Invoice Intelligence system can identify invoice inconsistencies while preserving independent human decision-making.

### Experiment Methodology

1. Upload invoices into the application.
2. Allow the system to perform background verification.
3. Let the human reviewer independently examine invoice information and evidence.
4. Record the human decision and reason.
5. Submit the human decision.
6. Reveal the system recommendation and verification findings.
7. Compare the human decision with the system recommendation and verified outcome.
8. Record overrides, incorrect results, warnings, and critical errors.

### Testing Scenarios

| Test Case | Scenario | Expected Outcome |
|---|---|---|
| TC01 | Correct invoice | Invoice passes available verification checks. |
| TC02 | Invoice amount mismatch | System identifies and flags the amount conflict. |
| TC03 | Vendor mismatch | System identifies the vendor inconsistency. |
| TC04 | Missing invoice information | System displays an appropriate warning. |
| TC05 | Human decision differs from system recommendation | System records the human override and reason. |

### Experiment Results

Actual results will be recorded after executing the test scenarios using validated invoice data.

| Measurement | Actual Result |
|---|---|
| Total invoices tested | Pending |
| Correct invoice decisions | Pending |
| Recommendation overrides | Pending |
| Silent errors | Pending |
| Critical financial errors | Pending |

### Current Status

The metric definitions, proposed targets, Shadow Mode evaluation criteria, and experiment methodology have been documented.

The Streamlit prototype supports invoice verification, independent human review, decision submission, and post-review system comparison.

Actual experiment results and metric performance remain pending execution and validation.

### Limitations

Initial testing with sample invoices does not establish production-level accuracy. Verified ground-truth invoice outcomes are required to calculate the North Star Metric and Silent Error Rate reliably.

Activation and retention metrics require user activity data collected over time and cannot be established through a single invoice test.

No performance results are assumed or fabricated.