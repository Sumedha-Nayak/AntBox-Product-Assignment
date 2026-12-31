
def verify_invoice(invoice, purchase_orders=None):

    purchase_orders = purchase_orders or []

    findings = []
    errors = []
    warnings = []

    amount = float(invoice.get("amount") or 0)
    tax = invoice.get("tax")
    po_amount = invoice.get("po_amount")

    currency = invoice.get("currency", "INR")

    if amount <= 0:
        errors.append("Invoice total is missing or invalid.")

    if not invoice.get("invoice_number"):
        errors.append("Invoice number is missing.")

    if not invoice.get("vendor"):
        errors.append("Vendor name is missing.")

    if tax is not None and float(tax) > amount:
        errors.append("Tax amount exceeds invoice total.")

    subtotal = invoice.get("subtotal")

    if tax is None:
        warnings.append("Tax amount could not be verified.")
    elif subtotal is not None:
        expected = float(subtotal) + float(tax)
        if abs(expected - amount) > 0.01:
            errors.append(
                f"Subtotal plus tax is {currency} {expected:,.2f}, "
                f"but the invoice total is {currency} {amount:,.2f}."
            )
        else:
            findings.append("Subtotal plus tax equals the invoice total.")

    if invoice.get("incomplete_items"):
        warnings.append(
            "Line items with missing values: "
            + invoice["incomplete_items"]
        )

    number = (invoice.get("po_number") or "").strip()
    order = next(
        (p for p in purchase_orders
         if number and p["po_number"].strip().lower() == number.lower()),
        None
    )

    if order:
        po_amount = order["amount"]
        if order["vendor"].strip().lower() != \
                (invoice.get("vendor") or "").strip().lower():
            errors.append(
                f"Seller mismatch: {number} was issued to "
                f"'{order['vendor']}', but this invoice is from "
                f"'{invoice.get('vendor')}'."
            )
        if order["currency"] != currency:
            errors.append("Invoice and purchase order currencies differ.")
    elif number:
        warnings.append(
            f"{number} is not in the Purchase Orders register. "
            "Add it there so the seller and amount can be checked."
        )

    if po_amount is None:
        warnings.append("Purchase order amount is unavailable.")
    elif abs(amount - float(po_amount)) > 0.01:
        errors.append(
            f"Invoice total {currency} {amount:,.2f} differs from the "
            f"purchase order ({currency} {float(po_amount):,.2f}) by "
            f"{currency} {abs(amount - float(po_amount)):,.2f}."
        )
    else:
        findings.append("Invoice total matches purchase order.")

    high_value = currency == "USD" and amount > 1000
    if high_value:
        warnings.append("Payment exceeds the $1,000 high-risk threshold.")

    duplicate = invoice.get("duplicate", False)

    if duplicate:
        errors.append("Potential duplicate invoice detected.")

    if not errors and not warnings:
        status = "Verified"
        risk = "Low"
    elif errors:
        status = "Conflict Detected"
        risk = "High"
    else:
        status = "Needs Review"
        risk = "High" if high_value else "Medium"

    confidence = max(
        0,
        100 - len(errors) * 25 - len(warnings) * 10
    )

    return {
        "status": status,
        "risk_level": risk,
        "confidence": confidence,
        "findings": findings,
        "errors": errors,
        "warnings": warnings,
        "po_amount": po_amount,
        "human_approval_required": True
    }
