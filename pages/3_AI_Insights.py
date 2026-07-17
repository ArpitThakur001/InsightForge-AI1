from __future__ import annotations

import streamlit as st

from app_core import (
    insight_lines,
    load_css,
    normalize_frame,
    read_data,
    render_section_header,
    set_page,
    sidebar_chrome,
)


set_page("InsightForge AI • AI Insights", "brain")
sidebar_chrome()
load_css(st.session_state.get("if_theme", "dark"))

st.title("AI Insights")
st.caption("A practical insight layer built from the uploaded or sample dataset.")

data_frame = normalize_frame(read_data())

render_section_header(
    "AI",
    "Narrative intelligence",
    "This page translates raw metrics into concise, business-friendly recommendations.",
)

for index, line in enumerate(insight_lines(data_frame), start=1):
    st.markdown(f"<div class='insight-card'><strong>Insight {index}.</strong> {line}</div>", unsafe_allow_html=True)

st.markdown(
    """
    <div class="glass-panel stack-panel">
        <h3>Suggested next actions</h3>
        <ul>
            <li>Protect the best-performing segment with retention offers.</li>
            <li>Monitor support load for emerging pressure points.</li>
            <li>Use the forecast view to guide short-term capacity planning.</li>
        </ul>
    </div>
    """,
    unsafe_allow_html=True,
)
