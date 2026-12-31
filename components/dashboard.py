
import streamlit as st
import pandas as pd
import plotly.express as px


def render_dashboard(invoices):

    st.title("Finance Overview")
    st.caption(
        "Monitor invoice verification, exceptions and human decisions."
    )

    total = len(invoices)

    verified = sum(
        x["status"] == "Verified" for x in invoices
    )

    pending = sum(
        x["status"] in ["Needs Review", "Pending"]
        for x in invoices
    )

    conflicts = sum(
        x["status"] == "Conflict Detected"
        for x in invoices
    )

    a, b, c, d = st.columns(4)

    a.metric("Total Invoices", total)
    b.metric("Verified", verified)
    c.metric("Pending Review", pending)
    d.metric("Conflicts", conflicts)

    st.divider()

    left, right = st.columns([1.5, 1])

    with left:
        st.subheader("Recent Invoices")

        if invoices:
            df = pd.DataFrame(invoices)

            st.dataframe(
                df[
                    [
                        "invoice_number",
                        "vendor",
                        "amount",
                        "currency",
                        "status",
                        "risk_level"
                    ]
                ],
                width="stretch",
                hide_index=True
            )
        else:
            st.info("Upload your first invoice to get started.")

    with right:
        st.subheader("Risk Distribution")

        if invoices:
            df = pd.DataFrame(invoices)

            fig = px.pie(
                df,
                names="risk_level",
                hole=0.6
            )

            fig.update_layout(
    template="plotly_white",
    paper_bgcolor="#FFFFFF",
    plot_bgcolor="#FFFFFF",
    font=dict(color="#20213A")
)

            st.plotly_chart(fig, width="stretch")

        else:
            st.info("Risk analytics will appear here.")

    st.divider()

    st.subheader("Verification Priorities")

    if conflicts:
        st.error(
            f"{conflicts} invoice(s) have financial conflicts."
        )

    if pending:
        st.warning(
            f"{pending} invoice(s) need human review."
        )

    if not pending and not conflicts:
        st.success("No outstanding invoice exceptions.")
