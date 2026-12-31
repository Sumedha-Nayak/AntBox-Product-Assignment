# VerifyFlow AI – AI-Powered Invoice Verification Assistant

VerifyFlow AI is a prototype application designed to help small and medium-sized businesses verify invoices more efficiently. It extracts invoice information, checks for missing details and discrepancies, highlights potential risks, and supports human review before a decision is made.

## Key Features

- Invoice Upload: Upload PDF and image invoices.
- OCR Extraction: Extract invoice details using RapidOCR.
- Invoice Verification: Identify missing information, amount discrepancies, and potential tax issues.
- Risk Assessment: Highlight potential invoice risks.
- Human Review: Approve, reject, or request further review.
- Purchase Order Management: Add and view purchase orders.
- Dashboard: View invoice metrics and verification summaries.
- Audit History: Maintain a record of review actions and decisions.
- Database: Store invoice and review information using SQLite.

## Technology Stack

- Python
- Streamlit
- RapidOCR
- PyMuPDF
- SQLite
- Pandas
- Plotly

## Project Structure

- app.py
- components/
- database/
- data/
- .streamlit/
- requirements.txt
- README.md
- START_APP.bat

## Installation and Setup

1. Clone this repository:

git clone https://github.com/Sumedha-Nayak/AntBox-Product-Assignment.git

2. Open the project directory:

cd AntBox-Product-Assignment

3. Create a virtual environment:

python -m venv venv

4. Activate it on Windows:

venv\Scripts\activate

5. Install dependencies:

pip install -r requirements.txt

6. Run the application:

streamlit run app.py

## Important Note

VerifyFlow AI is a prototype. It uses OCR and rule-based verification checks to identify potential invoice issues. It does not independently authorize or execute payments. Final decisions remain with human reviewers.

## Project Purpose

The goal is to make invoice verification more transparent and efficient while keeping human oversight central to financial decisions.

## Assignment Deliverables

| Task | Deliverable | Status |
|---|---|---|
| Task A | User Research | Completed |
| Task B | Competitive Analysis | Completed |
| Task C | Product Requirements Document and Strategy | Completed |
| Task D | VerifyFlow AI – Working Application and Source Code | Completed |
| Task E | Metrics and Experiment Plan | Completed |

### Task D – VerifyFlow AI Prototype

**Live Application:** [Launch VerifyFlow AI](https://antbox-appuct-assignment-bxwfmuxcmwbttpqbuqv5fn.streamlit.app/)

**Main Application File:** [app.py](app.py)

**Source Code:**
- [Components](components/)
- [Database](database/)
- [Data](data/)
- [Streamlit Configuration](.streamlit/)
- [Dependencies](requirements.txt)

The prototype supports invoice uploading, OCR-based extraction, rule-based verification, risk identification, human review, and audit history.

## Optional Extra Credit

### Extra Task 1 – Prototype User Testing (10 Marks)

**Status:** Report Prepared

**Submission:** [Extra_Task_1_User_Testing_Report.pdf](Extra_Task_1_User_Testing_Report.pdf)

The report documents prototype testing, feedback, identified usability issues, improvements, and before-and-after screenshots.

### Extra Task 2 – Third Competitor Analysis (10 Marks)

**Competitor:** Vic.ai

**Submission:** [Extra_Task_2_Third_Competitor_Analysis.md](Extra_Task_2_Third_Competitor_Analysis.md)

The report analyses Vic.ai's invoice processing, purchase order matching, approval workflows, strengths, limitations and potential improvements for VerifyFlow AI.

## Extra Task 3 – Additional AI Failure Scenarios

Two additional failure scenarios were addressed in VerifyFlow AI:

1. **Invoice Number Conflict:** The system distinguishes duplicate invoices from the same vendor and invoice-number conflicts involving different vendors.
2. **Invalid Invoice Date:** The system identifies missing, invalid, and ambiguous invoice dates and flags them for manual review.

These improvements help reduce incorrect invoice verification and ensure that questionable invoices receive human attention.

**Deliverable:** `Extra_Task_3_AI_Failure_Scenarios.md`

## Extra Task 4 – Staged Rollout Strategy

Created a phased rollout strategy for VerifyFlow AI covering:

- Phase 1: Internal Testing
- Phase 2: Small Pilot
- Phase 3: Controlled Expansion
- Phase 4: Full Deployment

The strategy also covers human approval, risk management, monitoring, rollback planning, and success metrics.

**Deliverable:** `Extra_Task_4_Staged_Rollout_Strategy.md`


## Current Status and Limitations

The core VerifyFlow AI prototype and the main assignment tasks have been completed. Some edge cases may still need further testing, and AI verification results are not guaranteed to be fully accurate. The prototype is not yet production-ready and requires human review before payment decisions.
