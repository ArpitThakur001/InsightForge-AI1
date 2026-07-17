from __future__ import annotations

from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import streamlit as st


APP_DIR = Path(__file__).resolve().parent
ASSETS_DIR = APP_DIR / "assets"
DATA_DIR = APP_DIR / "data"
STYLE_PATH = ASSETS_DIR / "style.css"
SAMPLE_DATA_PATH = DATA_DIR / "sample.csv"


def set_page(title: str, icon: str = "chart_with_upwards_trend") -> None:
    st.set_page_config(
        page_title=title,
        page_icon=icon,
        layout="wide",
        initial_sidebar_state="expanded",
    )


def load_css(theme: str = "dark") -> None:
    css = STYLE_PATH.read_text(encoding="utf-8")
    if theme == "light":
        theme_vars = """
        :root {
            --bg: #f5f7fb;
            --bg-elevated: rgba(255, 255, 255, 0.68);
            --bg-soft: rgba(235, 240, 248, 0.82);
            --text: #0f172a;
            --muted: #475569;
            --accent: #0f766e;
            --accent-2: #7c3aed;
            --accent-3: #ea580c;
            --border: rgba(15, 23, 42, 0.09);
            --shadow: 0 24px 60px rgba(15, 23, 42, 0.12);
        }
        """
    else:
        theme_vars = """
        :root {
            --bg: #07111f;
            --bg-elevated: rgba(7, 17, 31, 0.62);
            --bg-soft: rgba(11, 22, 40, 0.8);
            --text: #e8eef8;
            --muted: #94a3b8;
            --accent: #4ef0c0;
            --accent-2: #76a7ff;
            --accent-3: #f59e0b;
            --border: rgba(148, 163, 184, 0.16);
            --shadow: 0 24px 70px rgba(1, 6, 18, 0.48);
        }
        """
    st.markdown(f"<style>{theme_vars}{css}</style>", unsafe_allow_html=True)


def sidebar_chrome() -> None:
    theme = st.session_state.get("if_theme", "dark")
    light_mode = theme == "light"
    st.sidebar.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-mark">IF</div>
            <div>
                <div class="sidebar-title">InsightForge AI</div>
                <div class="sidebar-subtitle">Intelligent Analytics Platform</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.toggle("Light canvas", value=light_mode, key="if_light_mode")
    st.session_state["if_theme"] = "light" if st.session_state["if_light_mode"] else "dark"
    st.sidebar.caption("Explore the app with the pages menu below.")
    if SAMPLE_DATA_PATH.exists():
        try:
            sample = pd.read_csv(SAMPLE_DATA_PATH)
            st.sidebar.metric("Rows loaded", f"{len(sample):,}")
            st.sidebar.metric("Fields", f"{len(sample.columns):,}")
        except Exception:
            st.sidebar.info("Sample data ready.")


def read_data(uploaded_file=None) -> pd.DataFrame:
    if uploaded_file is not None:
        return pd.read_csv(uploaded_file)
    return pd.read_csv(SAMPLE_DATA_PATH)


def normalize_frame(df: pd.DataFrame) -> pd.DataFrame:
    frame = df.copy()
    frame.columns = [str(col).strip().lower().replace(" ", "_") for col in frame.columns]
    if "date" in frame.columns:
        frame["date"] = pd.to_datetime(frame["date"], errors="coerce")
        frame = frame.sort_values("date")
    numeric_candidates = [
        "revenue",
        "customers",
        "new_customers",
        "churn_rate",
        "satisfaction",
        "support_tickets",
        "orders",
        "ad_spend",
    ]
    for column in numeric_candidates:
        if column in frame.columns:
            frame[column] = pd.to_numeric(frame[column], errors="coerce")
    return frame.reset_index(drop=True)


def _safe_series(df: pd.DataFrame, column: str, fallback: float = 0.0) -> pd.Series:
    if column not in df.columns:
        return pd.Series([fallback] * len(df))
    return pd.to_numeric(df[column], errors="coerce").fillna(fallback)


def compute_metrics(df: pd.DataFrame) -> dict[str, float]:
    revenue = _safe_series(df, "revenue").sum()
    customers = _safe_series(df, "customers").iloc[-1] if not df.empty else 0
    avg_satisfaction = _safe_series(df, "satisfaction").mean()
    avg_churn = _safe_series(df, "churn_rate").mean()
    return {
        "revenue": float(revenue),
        "customers": float(customers),
        "satisfaction": float(avg_satisfaction),
        "churn": float(avg_churn),
    }


def format_currency(value: float) -> str:
    return f"${value:,.0f}"


def format_percent(value: float) -> str:
    return f"{value:.1f}%"


def metric_cards(df: pd.DataFrame) -> None:
    metrics = compute_metrics(df)
    previous_revenue = df["revenue"].iloc[: max(len(df) // 2, 1)].sum() if "revenue" in df.columns else 0
    recent_revenue = df["revenue"].iloc[max(len(df) // 2, 1):].sum() if "revenue" in df.columns else 0
    growth = 0.0 if previous_revenue == 0 else ((recent_revenue - previous_revenue) / abs(previous_revenue)) * 100
    growth_class = "positive" if growth >= 0 else "negative"
    growth_prefix = "+" if growth >= 0 else "-"
    st.markdown(
        f"""
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-label">Revenue</div>
                <div class="kpi-value">{format_currency(metrics["revenue"])}</div>
                <div class="kpi-foot">{growth_prefix}{format_percent(abs(growth))} momentum across the selected window</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Active customers</div>
                <div class="kpi-value">{int(metrics["customers"]):,}</div>
                <div class="kpi-foot">Customer base and engagement signals tracked in real time</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Satisfaction</div>
                <div class="kpi-value">{metrics["satisfaction"]:.1f}/5</div>
                <div class="kpi-foot">Net sentiment across support and product interactions</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Churn risk</div>
                <div class="kpi-value {growth_class}">{metrics["churn"]:.1f}%</div>
                <div class="kpi-foot">Watchlist for retention and product-led interventions</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_header(eyebrow: str, title: str, text: str) -> None:
    st.markdown(
        f"""
        <div class="section-header">
            <div class="eyebrow">{eyebrow}</div>
            <h2>{title}</h2>
            <p>{text}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def chart_theme() -> dict:
    theme = st.session_state.get("if_theme", "dark")
    font_color = "#1e293b" if theme == "light" else "#cbd5e1"
    grid_color = "rgba(15, 23, 42, 0.08)" if theme == "light" else "rgba(148, 163, 184, 0.16)"
    return {
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": "rgba(0,0,0,0)",
        "font": {"color": font_color, "family": "Inter, Segoe UI, Arial, sans-serif"},
        "margin": {"l": 10, "r": 10, "t": 30, "b": 10},
        "xaxis": {"gridcolor": grid_color, "zerolinecolor": grid_color},
        "yaxis": {"gridcolor": grid_color, "zerolinecolor": grid_color},
    }


def revenue_chart(df: pd.DataFrame) -> go.Figure:
    frame = df.copy()
    if "date" not in frame.columns:
        frame["date"] = pd.date_range("2026-01-01", periods=len(frame), freq="D")
    revenue = _safe_series(frame, "revenue")
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=frame["date"],
            y=revenue.cumsum(),
            mode="lines",
            name="Cumulative revenue",
            line=dict(color="#4ef0c0", width=4),
            fill="tozeroy",
            fillcolor="rgba(78, 240, 192, 0.08)",
        )
    )
    fig.add_trace(
        go.Scatter(
            x=frame["date"],
            y=revenue.rolling(5, min_periods=1).mean(),
            mode="lines",
            name="Rolling average",
            line=dict(color="#76a7ff", width=2, dash="dot"),
        )
    )
    fig.update_layout(**chart_theme(), legend=dict(orientation="h", y=1.08, x=0))
    return fig


def customer_chart(df: pd.DataFrame) -> go.Figure:
    frame = df.copy()
    if "date" not in frame.columns:
        frame["date"] = pd.date_range("2026-01-01", periods=len(frame), freq="D")
    fig = go.Figure()
    if "new_customers" in frame.columns:
        fig.add_trace(
            go.Bar(
                x=frame["date"],
                y=_safe_series(frame, "new_customers"),
                name="New customers",
                marker_color="rgba(124, 58, 237, 0.8)",
            )
        )
    if "customers" in frame.columns:
        fig.add_trace(
            go.Scatter(
                x=frame["date"],
                y=_safe_series(frame, "customers"),
                mode="lines+markers",
                name="Total customers",
                line=dict(color="#f59e0b", width=3),
            )
        )
    fig.update_layout(**chart_theme(), barmode="overlay", legend=dict(orientation="h", y=1.08, x=0))
    return fig


def category_pie(df: pd.DataFrame, column: str, title: str) -> go.Figure:
    if column not in df.columns:
        data = pd.DataFrame({column: ["Unknown"], "value": [1]})
    else:
        data = df.groupby(column, dropna=False).size().reset_index(name="value")
    fig = px.pie(data, values="value", names=column, hole=0.62, title=title)
    fig.update_traces(textposition="inside", textinfo="percent+label", marker=dict(line=dict(color="#07111f", width=2)))
    fig.update_layout(**chart_theme())
    return fig


def category_bar(df: pd.DataFrame, column: str, value_column: str, title: str) -> go.Figure:
    if column not in df.columns or value_column not in df.columns:
        data = pd.DataFrame({column: ["Unknown"], value_column: [0]})
    else:
        data = df.groupby(column, dropna=False)[value_column].sum().reset_index().sort_values(value_column, ascending=False)
    fig = px.bar(data, x=column, y=value_column, title=title, color=value_column, color_continuous_scale=["#172554", "#4ef0c0"])
    fig.update_layout(**chart_theme(), coloraxis_showscale=False)
    return fig


def trend_forecast(df: pd.DataFrame, column: str = "revenue") -> go.Figure:
    frame = df.copy()
    if column not in frame.columns:
        frame[column] = np.arange(len(frame)) * 1000
    y = pd.to_numeric(frame[column], errors="coerce").fillna(0).to_numpy(dtype=float)
    x = np.arange(len(y))
    if len(y) < 2:
        forecast = np.array([y[-1] if len(y) else 0] * 7)
        future_x = np.arange(len(y), len(y) + 7)
    else:
        slope, intercept = np.polyfit(x, y, 1)
        future_x = np.arange(len(y), len(y) + 7)
        forecast = slope * future_x + intercept
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=frame.get("date", x), y=y, mode="lines", name="Observed", line=dict(color="#76a7ff", width=3)))
    fig.add_trace(go.Scatter(x=future_x, y=forecast, mode="lines+markers", name="Forecast", line=dict(color="#4ef0c0", width=3, dash="dash")))
    fig.update_layout(**chart_theme(), legend=dict(orientation="h", y=1.08, x=0))
    return fig


def insight_lines(df: pd.DataFrame) -> list[str]:
    metrics = compute_metrics(df)
    lines: list[str] = []
    if metrics["revenue"] > 0:
        lines.append(f"Revenue concentration is healthiest in the upper half of the window at {format_currency(metrics['revenue'])}.")
    if "support_tickets" in df.columns:
        ticket_trend = _safe_series(df, "support_tickets").tail(5).mean() - _safe_series(df, "support_tickets").head(5).mean()
        direction = "increased" if ticket_trend > 0 else "eased"
        lines.append(f"Support pressure has {direction} by {abs(ticket_trend):.1f} tickets across the recent period.")
    if "segment" in df.columns and "revenue" in df.columns:
        top_segment = df.groupby("segment")["revenue"].sum().sort_values(ascending=False).index[0]
        lines.append(f"{top_segment} is the most valuable segment and should anchor retention campaigns.")
    if "region" in df.columns:
        top_region = df.groupby("region").size().sort_values(ascending=False).index[0]
        lines.append(f"{top_region} appears most active, making it a strong candidate for launch sequencing.")
    if not lines:
        lines.append("Upload richer transactional data to unlock more nuanced AI recommendations.")
    return lines[:4]


def data_download_button(df: pd.DataFrame, filename: str, label: str = "Download CSV") -> None:
    st.download_button(
        label=label,
        data=df.to_csv(index=False).encode("utf-8"),
        file_name=filename,
        mime="text/csv",
        use_container_width=True,
    )


def metric_strip(items: Iterable[tuple[str, str]]) -> None:
    columns = st.columns(len(list(items)))
    for column, (label, value) in zip(columns, items):
        with column:
            st.markdown(
                f"""
                <div class="mini-stat">
                    <span>{label}</span>
                    <strong>{value}</strong>
                </div>
                """,
                unsafe_allow_html=True,
            )
