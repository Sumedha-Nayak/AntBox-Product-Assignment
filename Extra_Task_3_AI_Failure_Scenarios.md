# Extra Task 3 – Additional AI Failure Scenarios

## Overview
Two additional AI failure scenarios were identified and handled in the VerifyFlow AI prototype to improve invoice verification and reduce incorrect decisions.

## Scenario 1: Invoice Number Conflict

**Problem:** The system could incorrectly treat invoices with the same invoice number as duplicates, even when they came from different vendors.

**Improvement:** The verification process now checks both the invoice number and vendor name. It distinguishes between a duplicate invoice from the same vendor and an invoice-number conflict involving a different vendor.

**Expected behaviour:** The system flags the conflict and prevents the second invoice from overwriting the existing record. Manual verification is required.

## Scenario 2: Invalid or Ambiguous Invoice Date

**Problem:** An invoice may contain a missing, invalid, or ambiguous date. Accepting such dates without checking could lead to incorrect records.

**Improvement:** Date validation was added to identify missing, invalid, and ambiguous invoice dates.

**Expected behaviour:** The system displays a warning and sends the invoice for manual review instead of treating the date as verified.

## Testing and Evidence

Screenshots of the test cases and their results are included with this submission.

## Conclusion

These improvements make VerifyFlow AI more reliable by identifying invoice-number conflicts and questionable invoice dates. The system continues to require human approval before payment decisions.