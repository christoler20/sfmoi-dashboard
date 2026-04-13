# components/executive_summary.py
import streamlit as st
from data.content import FINDINGS, PRINCIPLES
from utils.styles import FINDING_COLORS, hero, section_header


def render_executive_summary():
    hero(
        eyebrow="San Francisco Mayor's Office of Innovation · UC Berkeley Public Policy Data Lab",
        title="Designing for Stability",
        subtitle="A CalWORKs-informed decision tool for implementing H.R. 1 work requirements in a manner that preserves access to benefits, minimizes administrative harm, and supports long-term economic self-sufficiency.",
        pills=["H.R. 1 Work Requirements", "CalFresh · Medi-Cal", "Cal-OAR Evidence Base", "~48K SF Residents Affected", "Three-Tier Risk Model"],
    )

    # ── Metric summary row ──────────────────────────────────────────
    m1, m2, m3, m4 = st.columns(4)
    _metric(m1, "Est. SF residents at risk", "~48K", "CalFresh + Medi-Cal affected adults", "#D85A30")
    _metric(m2, "High-risk tier (Tier 3)", "25%", "Require intensive navigator support", "#A32D2D")
    _metric(m3, "Critical engagement window", "30–60 days", "Predictive of long-term stability", "#185FA5")
    _metric(m4, "Admin-driven exits (CalWORKs)", "~1 in 3", "Exits linked to procedural complexity", "#854F0B")

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # ── Findings accordion ──────────────────────────────────────────
    section_header(
        "Key findings",
        "Six critical findings from CalWORKs outcome analysis",
        "Each finding is drawn from the Cal-OAR statewide dataset and translated into actionable implications for SF's H.R. 1 implementation design.",
    )

    col_left, col_right = st.columns([3, 1])
    with col_left:
        toggle_label = "Collapse all" if st.session_state.get("all_expanded") else "Expand all"
        if st.button(toggle_label, key="toggle_all"):
            st.session_state.all_expanded = not st.session_state.get("all_expanded", False)
            for f in FINDINGS:
                st.session_state[f"exp_{f['id']}"] = st.session_state.all_expanded
            st.rerun()

    for finding in FINDINGS:
        _render_finding(finding)

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    # ── Principles strip ────────────────────────────────────────────
    st.markdown('<div class="principles-strip">', unsafe_allow_html=True)
    st.markdown('<p class="prin-eyebrow">Implementation principles</p>', unsafe_allow_html=True)
    cols = st.columns(3)
    for i, p in enumerate(PRINCIPLES):
        with cols[i % 3]:
            st.markdown(
                f'<div class="prin-card"><p class="prin-title">{p["title"]}</p><p class="prin-body">{p["body"]}</p></div>',
                unsafe_allow_html=True,
            )
        if i == 2:
            st.markdown("", unsafe_allow_html=True)  # spacer between rows
    st.markdown("</div>", unsafe_allow_html=True)


# ── helpers ────────────────────────────────────────────────────────

def _metric(col, label, value, sub, color):
    with col:
        st.markdown(
            f"""
<div class="metric-card">
  <p class="metric-label">{label}</p>
  <p class="metric-value" style="color:{color}">{value}</p>
  <p class="metric-sub">{sub}</p>
</div>
""",
            unsafe_allow_html=True,
        )


def _render_finding(f: dict):
    colors = FINDING_COLORS[f["color_key"]]
    key = f"exp_{f['id']}"
    if key not in st.session_state:
        st.session_state[key] = False

    badge_html = (
        f'<span class="finding-badge" style="background:{colors["bg"]};color:{colors["text"]}">'
        f'{f["category"]}</span>'
    )
    stat_html = (
        f'<span class="finding-stat" style="background:{colors["bg"]};color:{colors["text"]}">'
        f'{f["stat"]}</span>'
        if f.get("stat") else ""
    )

    with st.expander(f['title'], expanded=st.session_state[key]):
        # Badge + stat row
        st.markdown(f'<div style="margin-bottom:8px">{badge_html}&nbsp;{stat_html}</div>', unsafe_allow_html=True)
        st.markdown(f'<p style="font-size:13px;color:#6B6A65;line-height:1.55;margin-bottom:12px">{f["summary"]}</p>', unsafe_allow_html=True)

        # Detail bullets
        for d in f["details"]:
            st.markdown(
                f'<div style="display:flex;align-items:flex-start;gap:9px;margin-bottom:8px">'
                f'<span style="width:5px;height:5px;border-radius:50%;background:{colors["dot"]};flex-shrink:0;margin-top:6px;display:inline-block"></span>'
                f'<span style="font-size:13px;color:#3D3C38;line-height:1.55">{d}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )

        # Stat highlight
        if f.get("stat") and f.get("stat_label"):
            st.markdown(
                f'<div style="display:inline-flex;flex-direction:column;padding:10px 16px;border-radius:10px;'
                f'background:{colors["bg"]};border:1px solid rgba(0,0,0,0.06);margin-top:8px">'
                f'<span style="font-size:26px;font-weight:600;color:{colors["text"]};line-height:1">{f["stat"]}</span>'
                f'<span style="font-size:11px;color:#6B6A65;margin-top:3px">{f["stat_label"]}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )
