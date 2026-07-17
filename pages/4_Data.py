from __future__ import annotations

import streamlit as st

from app_core import (
    data_download_button,
    load_css,
    normalize_frame,
    read_data,
    render_section_header,
    set_page,
    sidebar_chrome,
)


set_page("InsightForge AI • Data", "table_chart")
sidebar_chrome()
load_css(st.session_state.get("if_theme", "dark"))

st.title("Data")
st.caption("Upload, inspect, and download the analytics dataset.")

uploaded = st.file_uploader("Upload a CSV file", type=["csv"])
data_frame = normalize_frame(read_data(uploaded))

render_section_header(
    "Data",
    "Dataset control",
    "Inspect the active table, then export it whenever you need a clean handoff.",
)

st.dataframe(data_frame, use_container_width=True, hide_index=True)
data_download_button(data_frame, "insightforge-data.csv")

st.markdown(
    """
    <div class="glass-panel stack-panel">
        <h3>Schema guidance</h3>
        <p>Recommended fields: date, revenue, customers, new_customers, churn_rate, satisfaction, segment, region, channel, product.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
