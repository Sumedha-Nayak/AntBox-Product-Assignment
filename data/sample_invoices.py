
SAMPLE_INVOICES = [
    {
        "invoice_number": "INV-2026-101",
        "vendor": "TechNova Solutions",
        "amount": 45000,
        "currency": "INR",
        "po_amount": 45000,
        "tax": 8100,
        "invoice_date": "2026-12-10",
        "confidence": 98,
        "risk_level": "Low",
        "scenario": "High Confidence",
        "description": "Invoice matches purchase order."
    },
    {
        "invoice_number": "INV-2026-102",
        "vendor": "Bright Office Supplies",
        "amount": 28000,
        "currency": "INR",
        "po_amount": None,
        "tax": None,
        "invoice_date": "2026-12-12",
        "confidence": 42,
        "risk_level": "Medium",
        "scenario": "Low Confidence",
        "description": "Purchase order is missing."
    },
    {
        "invoice_number": "INV-2026-103",
        "vendor": "Global Systems Ltd",
        "amount": 55000,
        "currency": "INR",
        "po_amount": 50000,
        "tax": 9900,
        "invoice_date": "2026-12-14",
        "confidence": 65,
        "risk_level": "High",
        "scenario": "Conflicting Sources",
        "description": "Invoice and PO amounts differ."
    },
    {
        "invoice_number": "INV-2026-104",
        "vendor": "Apex Infrastructure",
        "amount": 1500,
        "currency": "USD",
        "po_amount": 1500,
        "tax": 0,
        "invoice_date": "2026-12-15",
        "confidence": 96,
        "risk_level": "High",
        "scenario": "High Risk Approval",
        "description": "Payment exceeds the $1,000 threshold."
    }
]
