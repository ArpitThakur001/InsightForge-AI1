from __future__ import annotations

import streamlit as st

from app_core import (
    category_bar,
    category_pie,
    load_css,
    normalize_frame,
    read_data,
    render_section_header,
    set_page,
    sidebar_chrome,
)


set_page("InsightForge AI • Analytics", "pie_chart")
sidebar_chrome()
load_css(st.session_state.get("if_theme", "dark"))

st.title("Analytics")
st.caption("Revenue and customer analytics with interactive Plotly visuals.")

data_frame = normalize_frame(read_data())

render_section_header(
    "Analytics",
    "Commercial performance",
    "Segment, region, and channel distributions are arranged for quick executive scanning.",
)

top_left, top_right = st.columns(2)
with top_left:
    st.plotly_chart(category_bar(data_frame, "segment", "revenue", "Revenue by segment"), use_container_width=True)
with top_right:
    st.plotly_chart(category_bar(data_frame, "channel", "customers", "Customers by channel"), use_container_width=True)

bottom_left, bottom_right = st.columns(2)
with bottom_left:
    st.plotly_chart(category_pie(data_frame, "region", "Regional distribution"), use_container_width=True)
with bottom_right:
    st.plotly_chart(category_pie(data_frame, "product", "Product share"), use_container_width=True)

st.markdown(
    """
    <div class="glass-panel">
        <h3>Analyst note</h3>
        <p>The charts are tuned for fast comparison, not decoration. Each view surfaces a different decision surface.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
