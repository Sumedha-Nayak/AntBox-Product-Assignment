
import streamlit as st

from database.db import (
    get_purchase_orders,
    save_purchase_order,
    add_audit_log
)


def render_purchase_orders():

    st.title("Purchase Order Management")
    st.caption("Maintain purchase order records for invoice matching.")

    with st.form("purchase_order_form"):

        po_number = st.text_input("PO Number")
        vendor = st.text_input("Vendor Name")
        amount = st.number_input(
            "PO Amount",
            min_value=0.0
        )

        currency = st.selectbox(
            "Currency",
            ["INR", "USD"]
        )

        submitted = st.form_submit_button(
            "Save Purchase Order",
            type="primary"
        )

        if submitted:

            if not po_number.strip() or not vendor.strip() or amount <= 0:
                st.error("Complete all required fields.")
            else:
                save_purchase_order(
                    po_number.strip(),
                    vendor.strip(),
                    amount,
                    currency
                )

                add_audit_log(
                    po_number,
                    "Purchase Order Created",
                    f"Vendor: {vendor}; Amount: {currency} {amount}"
                )

                st.success("Purchase order saved.")

    st.divider()
    st.subheader("Registered Purchase Orders")

    orders = get_purchase_orders()

    if orders:
        st.dataframe(
            orders,
            width="stretch",
            hide_index=True
        )
    else:
        st.info("No purchase orders registered.")
