
import streamlit as st

from database.db import (
    init_db,
    save_invoice,
    get_invoices,
    get_invoice,
    get_audit_logs,
    get_purchase_orders
)

from components.verification_engine import verify_invoice
from data.sample_invoices import SAMPLE_INVOICES

from components.sidebar import render_sidebar
from components.dashboard import render_dashboard
from components.document_upload import render_document_upload
from components.invoice_analysis import render_invoice_analysis
from components.review import render_review
from components.purchase_orders import render_purchase_orders


st.set_page_config(
    page_title="VerifyFlow AI",
    page_icon="🛡️",
    layout="wide"
)


# Initialise database
init_db()


# Load demo records
if "samples_loaded" not in st.session_state:

    for sample in SAMPLE_INVOICES:
        # Never overwrite a saved record or a human decision
        if get_invoice(sample["invoice_number"]) is None:
            save_invoice(sample)

    st.session_state.samples_loaded = True


# Card styling (colours come from .streamlit/config.toml)
st.markdown("""
<style>
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E9EAF1;
}
</style>
""", unsafe_allow_html=True)

# Navigation
page = render_sidebar()

invoices = get_invoices()

# Open invoices always show the result of the current checks
orders = get_purchase_orders()
for item in invoices:
    if item["status"] not in ["Approved", "Rejected"]:
        result = verify_invoice(item, orders)
        for key in ["status", "risk_level", "confidence"]:
            item[key] = result[key]


if page == "Dashboard":

    render_dashboard(invoices)


elif page == "Invoice Upload":

    render_document_upload()


elif page == "Invoice Analysis":

    render_invoice_analysis(invoices)


elif page == "Review Centre":

    by_number = {x["invoice_number"]: x for x in invoices}
    numbers = list(by_number)
    current = st.session_state.get("selected_invoice_number")

    selected = None
    if numbers:
        number = st.selectbox(
            "Invoice to review",
            numbers,
            index=numbers.index(current) if current in numbers else 0,
            format_func=lambda n: f"{n} — {by_number[n]['vendor']}"
        )
        st.session_state["selected_invoice_number"] = number
        selected = by_number[number]

    render_review(selected)


elif page == "Purchase Orders":

    render_purchase_orders()


elif page == "Audit History":

    st.title("Audit History")
    st.caption(
        "A chronological record of invoice and approval activity."
    )

    logs = get_audit_logs()

    if logs:
        st.dataframe(
            logs,
            width="stretch",
            hide_index=True
        )

        import pandas as pd

        csv = pd.DataFrame(logs).to_csv(index=False)

        st.download_button(
            "Download Audit History",
            data=csv,
            file_name="verifyflow_audit.csv",
            mime="text/csv"
        )

    else:
        st.info("No audit events recorded yet.")


st.divider()

st.caption(
    "VerifyFlow AI | Explainable verification. "
    "Human-controlled financial decisions."
)
