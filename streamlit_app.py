from __future__ import annotations

import pandas as pd
import streamlit as st

from app_core import (
    category_bar,
    category_pie,
    insight_lines,
    load_css,
    metric_cards,
    normalize_frame,
    read_data,
    revenue_chart,
    render_section_header,
    set_page,
    sidebar_chrome,
    trend_forecast,
)


set_page("InsightForge AI • Intelligent Analytics Platform", "sparkles")
sidebar_chrome()
load_css(st.session_state.get("if_theme", "dark"))


st.markdown(
    """
    <div class="hero-shell">
        <div class="hero-copy">
            <div class="hero-tag">InsightForge AI</div>
            <h1>Intelligent analytics for teams that move fast.</h1>
            <p>
                A modern SaaS dashboard for business leaders who want clear metrics, predictive views,
                and AI-guided decisions without the clutter.
            </p>
        </div>
        <div class="hero-panel glass-panel">
            <div class="hero-panel-title">Platform signals</div>
            <div class="hero-panel-grid">
                <div><span>Latency</span><strong>0.8s</strong></div>
                <div><span>Forecast horizon</span><strong>7 days</strong></div>
                <div><span>Freshness</span><strong>Live</strong></div>
                <div><span>Model health</span><strong>Stable</strong></div>
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

uploaded = st.file_uploader("Upload a CSV to refresh the experience", type=["csv"])
data_frame = normalize_frame(read_data(uploaded))

metric_cards(data_frame)

render_section_header(
    "Overview",
    "Performance pulse",
    "Revenue, customers, and satisfaction are presented with a clean executive narrative.",
)

left, right = st.columns([1.5, 1])
with left:
    st.plotly_chart(revenue_chart(data_frame), use_container_width=True)
with right:
    st.plotly_chart(trend_forecast(data_frame), use_container_width=True)

bottom_left, bottom_right = st.columns(2)
with bottom_left:
    st.plotly_chart(category_bar(data_frame, "segment", "revenue", "Revenue by segment"), use_container_width=True)
with bottom_right:
    st.plotly_chart(category_pie(data_frame, "region", "Regional mix"), use_container_width=True)

render_section_header(
    "AI Insights",
    "What the platform is seeing",
    "The insights layer turns raw rows into simple actions for operators and executives.",
)

for line in insight_lines(data_frame):
    st.markdown(f"<div class='insight-card'>{line}</div>", unsafe_allow_html=True)

st.markdown("---")
st.caption("Tip: Open the pages menu in the sidebar for deeper analytics, data handling, and settings.")
