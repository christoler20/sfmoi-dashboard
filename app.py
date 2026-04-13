# app.py  –  Designing for Stability: SF MOI H.R. 1 Implementation Dashboard
import streamlit as st

st.set_page_config(
    page_title="Designing for Stability — SF MOI",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="collapsed",
    menu_items={
        "Get Help": "mailto:innovation@sfgov.org",
        "About": "**Designing for Stability** — A CalWORKs-informed decision tool for implementing H.R. 1 work requirements. Prepared for the SF Mayor's Office of Innovation in partnership with the UC Berkeley Public Policy Data Lab.",
    },
)

from utils.styles import inject_styles
from components.executive_summary import render_executive_summary
from components.logic_model import render_logic_model
from components.stakeholder_map import render_stakeholder_map

inject_styles()

# ── Tabs ──────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs([
    "📋  Executive Summary",
    "🔄  Logic Model",
    "🗺️  Stakeholder Map",
])

with tab1:
    render_executive_summary()

with tab2:
    render_logic_model()

with tab3:
    render_stakeholder_map()
