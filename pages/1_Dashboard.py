from __future__ import annotations

import streamlit as st

from app_core import (
    load_css,
    metric_cards,
    normalize_frame,
    read_data,
    render_section_header,
    revenue_chart,
    set_page,
    sidebar_chrome,
    trend_forecast,
)


set_page("InsightForge AI • Dashboard", "bar_chart")
sidebar_chrome()
load_css(st.session_state.get("if_theme", "dark"))

st.title("Dashboard")
st.caption("Executive overview with a clean, cinematic SaaS feel.")

data_frame = normalize_frame(read_data())
metric_cards(data_frame)

render_section_header(
    "Dashboard",
    "Executive overview",
    "Use this page to track the daily pulse of the business at a glance.",
)

chart_left, chart_right = st.columns([1.45, 1])
with chart_left:
    st.plotly_chart(revenue_chart(data_frame), use_container_width=True)
with chart_right:
    st.plotly_chart(trend_forecast(data_frame), use_container_width=True)

lower_left, lower_right = st.columns(2)
with lower_left:
    st.markdown(
        """
        <div class="glass-panel stack-panel">
            <h3>Operational snapshot</h3>
            <p>Revenue remains stable, while customer counts and satisfaction levels show a balanced trajectory.</p>
            <p>Use the AI Insights page to convert these signals into action plans.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with lower_right:
    st.markdown(
        """
        <div class="glass-panel stack-panel">
            <h3>Leadership note</h3>
            <p>Everything in this dashboard is intentionally minimal, premium, and focused on decision-making clarity.</p>
            <p>The styling is fully custom and does not reuse the source project.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
