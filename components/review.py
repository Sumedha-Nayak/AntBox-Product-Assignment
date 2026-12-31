
import streamlit as st

from database.db import (
    update_invoice,
    add_audit_log,
    save_correction,
    get_purchase_orders
)
from components.verification_engine import verify_invoice


def render_review(invoice):

    st.title("Human Review Centre")
    st.caption(
        "Human decisions remain in control of every payment."
    )

    if not invoice:
        st.info("Select an invoice first.")
        return

    st.write("**Invoice:**", invoice["invoice_number"])
    st.write("**Vendor:**", invoice["vendor"])
    st.write("**Current status:**", invoice["status"])

    if invoice["status"] in ["Approved", "Rejected"]:
        st.info("This invoice has already received a final decision.")
        return

    original_amount = float(invoice["amount"])

    corrected_amount = st.number_input(
        "Verified invoice amount",
        min_value=0.0,
        value=original_amount,
        key=f"amount_{invoice['invoice_number']}"
    )

    result = verify_invoice(
        {**invoice, "amount": corrected_amount}, get_purchase_orders()
    )
    for item in result["errors"]:
        st.error(item)
    for item in result["warnings"]:
        st.warning(item)

    remember = st.checkbox(
        "Flag this correction for future reference",
        key=f"flag_{invoice['invoice_number']}"
    )

    decision = st.radio(
        "Human decision",
        [
            "Approve",
            "Reject",
            "Request Further Review"
        ],
        index=None,
        key=f"decision_{invoice['invoice_number']}"
    )

    reason = st.text_area(
        "Reason / verification notes",
        placeholder="Explain your decision...",
        key=f"reason_{invoice['invoice_number']}"
    )

    high_risk = result["risk_level"] == "High"

    if high_risk:
        st.warning(
            "High-risk invoice: additional human authorisation is required."
        )

        confirmation = st.text_input(
            "Type AUTHORISE to approve this high-risk invoice",
            key=f"auth_{invoice['invoice_number']}"
        )
    else:
        confirmation = ""

    if st.button("Record Human Decision", type="primary"):

        if decision is None:
            st.error("Choose a decision first.")
            return

        if not reason.strip():
            st.error("A reason is required for every decision.")
            return

        if corrected_amount <= 0:
            st.error("Enter a valid invoice amount.")
            return

        if decision == "Approve":

            if high_risk and confirmation != "AUTHORISE":
                st.error("High-risk authorisation confirmation is required.")
                return

            if result["errors"]:
                st.error("Cannot approve while the errors above remain.")
                return

            if result["po_amount"] is None:
                st.error(
                    "Cannot approve without verified purchase order information."
                )
                return

        if corrected_amount != original_amount:

            save_correction(
                invoice["invoice_number"],
                "Invoice Amount",
                original_amount,
                corrected_amount,
                remember
            )

        new_status = {
            "Approve": "Approved",
            "Reject": "Rejected",
            "Request Further Review": "Needs Review"
        }[decision]

        update_invoice(
            invoice["invoice_number"],
            amount=corrected_amount,
            status=new_status
        )

        add_audit_log(
            invoice["invoice_number"],
            decision,
            f"Reviewer decision: {decision}; "
            f"Original amount: {original_amount}; "
            f"Reviewed amount: {corrected_amount}; "
            f"Reason: {reason}; "
            f"Remember correction: {remember}"
        )

        st.success(
            f"Human decision recorded: {new_status}"
        )

        st.rerun()
