from __future__ import annotations

import streamlit as st

from app_core import load_css, render_section_header, set_page, sidebar_chrome


set_page("InsightForge AI • Settings", "gear")
sidebar_chrome()
load_css(st.session_state.get("if_theme", "dark"))

st.title("Settings")
st.caption("Branding, deployment, and presentation controls.")

render_section_header(
    "Settings",
    "Deployment ready",
    "This app is built to run on Streamlit Cloud with `streamlit_app.py` as the main file.",
)

st.markdown(
    """
    <div class="glass-panel stack-panel">
        <h3>Launch checklist</h3>
        <ul>
            <li>Install dependencies with <code>pip install -r requirements.txt</code>.</li>
            <li>Run locally with <code>streamlit run streamlit_app.py</code>.</li>
            <li>Set the Streamlit Cloud main file to <code>streamlit_app.py</code>.</li>
        </ul>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="glass-panel stack-panel">
        <h3>Theme note</h3>
        <p>The dark glass treatment is the default visual language, while the sidebar toggle switches to a lighter canvas.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
