
import fitz
import streamlit as st

from components.document_processor import (
    extract_document_text,
    parse_invoice_fields
)

from components.verification_engine import verify_invoice

from database.db import (
    save_invoice,
    add_audit_log,
    get_invoices,
    get_purchase_orders,
    save_correction
)


def render_document_upload():

    st.title("Upload Invoice")
    st.caption(
        "Extract, verify and review financial documents."
    )

    uploaded = st.file_uploader(
        "Choose PDF, JPG or PNG",
        type=["pdf", "jpg", "jpeg", "png"]
    )

    if uploaded is None:
        st.info("Upload an invoice to begin.")
        return

    if uploaded.type == "application/pdf":
        st.info(f"PDF selected: {uploaded.name}")
        with st.expander("View original document", expanded=True):
            try:
                with fitz.open(stream=uploaded.getvalue(), filetype="pdf") as doc:
                    st.image(doc[0].get_pixmap(dpi=110).tobytes("png"))
            except Exception:
                st.warning("Preview unavailable.")
    else:
        st.image(uploaded, width=500)

    if st.button("Extract Invoice Details", type="primary"):

        try:
            with st.spinner("Processing document..."):
                text = extract_document_text(uploaded)

                if not text.strip():
                    st.error("No readable text found.")
                    return

                fields = parse_invoice_fields(text)

                st.session_state["upload_fields"] = fields
                st.session_state["upload_source"] = uploaded.name

        except Exception as error:
            st.error(f"Extraction failed: {error}")
            return

    fields = st.session_state.get("upload_fields")

    # Do not show details extracted from a previously selected file
    if not fields or st.session_state.get("upload_source") != uploaded.name:
        return

    if fields["is_purchase_order"]:
        st.error(
            "This looks like a purchase order, not an invoice. "
            "Record it on the Purchase Orders page."
        )
        return

    st.divider()
    st.subheader("Extracted Invoice Details")

    st.warning(
        "Verify all extracted information against the original document."
    )

    original_number = fields.get("invoice_number") or ""
    original_vendor = fields.get("vendor") or ""
    original_date = fields.get("invoice_date") or ""

    invoice_number = st.text_input(
        "Invoice Number", value=original_number
    )

    vendor = st.text_input(
        "Vendor", value=original_vendor
    )

    invoice_date = st.text_input(
        "Invoice Date", value=original_date
    )

    def to_number(name):
        value = (fields.get(name) or "").replace(",", "")
        return float(value) if value else None

    default_amount = to_number("total_amount") or 0.0

    subtotal = st.number_input(
        "Subtotal (before tax)", min_value=0.0, value=to_number("subtotal")
    )
    tax = st.number_input(
        "Tax Amount (leave empty if not shown)",
        min_value=0.0, value=to_number("tax_amount")
    )
    amount = st.number_input(
        "Invoice Total (including tax)",
        min_value=0.0, value=default_amount
    )

    currency = st.selectbox(
        "Currency",
        ["INR", "USD"]
    )

    po_number = st.text_input(
        "Purchase Order Number", value=fields.get("po_number") or ""
    )

    po_amount = st.number_input(
        "Purchase Order Amount (only if the PO is not registered)",
        min_value=0.0,
        value=0.0
    )

    if fields["incomplete_items"]:
        st.warning(
            "Missing values in line items: "
            + "; ".join(fields["incomplete_items"])
        )

    with st.expander("View original extracted text"):
        st.text(fields["raw_text"])

    if st.button("Save Invoice for Verification"):

        if not invoice_number.strip() or not vendor.strip():
            st.error("Invoice number and vendor are required.")
            return

        if amount <= 0:
            st.error("Enter a valid invoice total.")
            return

        existing = get_invoices()

        duplicate = any(
            x["invoice_number"].lower() == invoice_number.strip().lower()
            for x in existing
        )

        invoice = {
            "invoice_number": invoice_number.strip(),
            "vendor": vendor.strip(),
            "amount": amount,
            "currency": currency,
            "po_amount": po_amount if po_amount > 0 else None,
            "tax": tax,
            "subtotal": subtotal,
            "po_number": po_number.strip() or None,
            "incomplete_items": "; ".join(fields["incomplete_items"]) or None,
            "invoice_date": invoice_date,
            "status": "Needs Review",
            "confidence": 0,
            "risk_level": "Medium",
            "scenario": "Uploaded",
            "source_file": uploaded.name,
            "duplicate": duplicate
        }

        if duplicate:
            st.error("Duplicate invoice number detected.")
            return

        result = verify_invoice(invoice, get_purchase_orders())
        invoice["po_amount"] = result["po_amount"]

        invoice["status"] = result["status"]
        invoice["risk_level"] = result["risk_level"]
        invoice["confidence"] = result["confidence"]

        try:
            save_invoice(invoice)

            if original_number != invoice_number:
                save_correction(
                    invoice_number, "Invoice Number",
                    original_number, invoice_number
                )

            if original_vendor != vendor:
                save_correction(
                    invoice_number, "Vendor",
                    original_vendor, vendor
                )

            if default_amount != amount:
                save_correction(
                    invoice_number, "Total Amount",
                    default_amount, amount
                )

            add_audit_log(
                invoice_number,
                "Invoice Uploaded",
                f"File: {uploaded.name}; "
                f"Status: {result['status']}; "
                f"Risk: {result['risk_level']}"
            )

            st.session_state.pop("upload_fields", None)
            st.success("Invoice saved successfully.")

            st.subheader("Initial Verification")

            for finding in result["findings"]:
                st.success(finding)

            for warning in result["warnings"]:
                st.warning(warning)

            for error in result["errors"]:
                st.error(error)

        except Exception as error:
            st.error(f"Unable to save invoice: {error}")
