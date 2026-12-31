
import streamlit as st

from components.verification_engine import verify_invoice
from database.db import get_purchase_orders


def render_invoice_analysis(invoices):

    st.title("Invoice Intelligence")
    st.caption(
        "Transparent verification with explainable findings."
    )

    if not invoices:
        st.info("No invoices available. Upload an invoice first.")
        return

    choices = {
        f"{x['invoice_number']} — {x['vendor']}": x
        for x in invoices
    }

    selected = st.selectbox(
        "Select invoice",
        list(choices.keys())
    )

    invoice = choices[selected]

    result = verify_invoice(
        invoice,
        get_purchase_orders()
    )

    a, b, c = st.columns(3)

    a.metric(
        "Invoice Total",
        f"{invoice['currency']} {invoice['amount']:,.2f}"
    )

    b.metric(
        "Rule Check Score",
        f"{result['confidence']}%"
    )

    c.metric(
        "Risk Level",
        result["risk_level"]
    )

    if invoice["status"] in ["Approved", "Rejected"]:
        result["status"] = invoice["status"]

    if result["errors"]:
        st.error("Do not pay yet: resolve the problems listed below.")
    elif result["warnings"]:
        st.warning("Check the items below before deciding.")

    st.divider()

    st.subheader("Invoice Information")

    left, right = st.columns(2)

    with left:
        st.write("**Invoice:**", invoice["invoice_number"])
        st.write("**Vendor:**", invoice["vendor"])

    with right:
        st.write("**Status:**", result["status"])
        st.write("**Date:**", invoice.get("invoice_date") or "Unavailable")

    st.divider()

    st.subheader("Verification Findings")

    if result["status"] == "Verified":
        st.success("No discrepancies detected by the available rules.")

    for item in result["findings"]:
        st.success(item)

    for item in result["warnings"]:
        st.warning(item)

    for item in result["errors"]:
        st.error(item)

    st.divider()

    st.subheader("Evidence and Traceability")

    def money(value):
        if value is None:
            return "Unavailable"
        return f"{invoice['currency']} {value:,.2f}"

    for label, value in [
        ("Subtotal", invoice.get("subtotal")),
        ("Tax amount", invoice.get("tax")),
        ("Invoice total", invoice["amount"]),
        ("Purchase order amount", result["po_amount"]),
    ]:
        st.write(f"**{label}:**", money(value))

    st.write("**PO number:**", invoice.get("po_number") or "Unavailable")
    st.write("**Source file:**", invoice.get("source_file") or "Sample data")

    st.caption(
        "Evidence is derived from the uploaded invoice fields "
        "and recorded purchase order information. "
        "Unverified fields are explicitly identified."
    )

    st.info(
        "Next step: open the Review Centre. "
        "Human approval is required for every payment."
    )

    st.session_state["selected_invoice_number"] = invoice["invoice_number"]
