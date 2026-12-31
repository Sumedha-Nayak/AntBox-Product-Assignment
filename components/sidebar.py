
import streamlit as st


def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style="padding:10px 0;">
            <h2 style="color:#8065E9;">🛡️ VerifyFlow</h2>
            <p style="color:gray;font-size:11px;letter-spacing:1px;">
                FINANCIAL INTELLIGENCE
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.divider()

        page = st.radio(
            "WORKSPACE",
            [
                "Dashboard",
                "Invoice Upload",
                "Invoice Analysis",
                "Review Centre",
                "Purchase Orders",
                "Audit History"
            ],
            label_visibility="visible"
        )

        st.divider()
        st.success("Verification engine ready")
        st.caption("Prototype v1.0")

    return page
