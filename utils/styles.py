# utils/styles.py
import streamlit as st

COLORS = {
    "navy":       "#1B2B4B",
    "navy_lt":    "#2A3F66",
    "blue":       "#185FA5",
    "blue_lt":    "#E6F1FB",
    "blue_mid":   "#378ADD",
    "teal":       "#0F6E56",
    "teal_lt":    "#E1F5EE",
    "teal_mid":   "#1D9E75",
    "amber":      "#854F0B",
    "amber_lt":   "#FAEEDA",
    "amber_mid":  "#BA7517",
    "green":      "#27500A",
    "green_lt":   "#EAF3DE",
    "green_mid":  "#3B6D11",
    "coral":      "#993C1D",
    "coral_lt":   "#FAECE7",
    "coral_mid":  "#D85A30",
    "pink":       "#993556",
    "pink_lt":    "#FBEAF0",
    "pink_mid":   "#D4537E",
    "stone":      "#F5F3EE",
    "ink":        "#1E1D1A",
    "ink2":       "#3D3C38",
    "muted":      "#6B6A65",
    "faint":      "#A8A7A2",
    "border":     "rgba(30,29,26,0.11)",
    "border2":    "rgba(30,29,26,0.07)",
}

FINDING_COLORS = {
    "risk":     {"bg": "#FAECE7", "text": "#993C1D", "dot": "#D85A30"},
    "engage":   {"bg": "#E1F5EE", "text": "#0F6E56", "dot": "#1D9E75"},
    "services": {"bg": "#E6F1FB", "text": "#185FA5", "dot": "#378ADD"},
    "admin":    {"bg": "#FAEEDA", "text": "#854F0B", "dot": "#BA7517"},
    "training": {"bg": "#EAF3DE", "text": "#27500A", "dot": "#3B6D11"},
    "lep":      {"bg": "#FBEAF0", "text": "#993556", "dot": "#D4537E"},
}

LOGIC_THEMES = {
    "inp": {"header_bg": "rgba(27,43,75,0.05)", "phase_color": "#1B2B4B", "dot": "#1B2B4B"},
    "act": {"header_bg": "#E6F1FB",             "phase_color": "#185FA5", "dot": "#378ADD"},
    "out": {"header_bg": "#E1F5EE",             "phase_color": "#0F6E56", "dot": "#1D9E75"},
    "sht": {"header_bg": "#FAEEDA",             "phase_color": "#854F0B", "dot": "#BA7517"},
    "med": {"header_bg": "#EAF3DE",             "phase_color": "#27500A", "dot": "#3B6D11"},
    "imp": {"header_bg": "#1B2B4B",             "phase_color": "#FFFFFF", "dot": "rgba(255,255,255,0.5)"},
}


def inject_styles():
    st.markdown(
        """
<style>
/* ── hide streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1rem !important; max-width: 1280px !important; }

/* ── global font ── */
html, body, [class*="css"] {
    font-family: 'Source Sans 3', 'Segoe UI', system-ui, sans-serif;
}

/* ── hero block ── */
.hero-block {
    background: #1B2B4B;
    border-radius: 12px;
    padding: 44px 48px 36px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}
.hero-block::after {
    content: '';
    position: absolute;
    top: 0; right: 0; width: 40%; height: 100%;
    background: repeating-linear-gradient(-45deg,transparent,transparent 13px,rgba(255,255,255,0.018) 13px,rgba(255,255,255,0.018) 14px);
    pointer-events: none;
}
.hero-eyebrow {
    font-size: 10px; font-weight: 600; letter-spacing: .13em;
    text-transform: uppercase; color: rgba(255,255,255,0.42); margin-bottom: 10px;
}
.hero-title {
    font-family: 'Georgia', 'Playfair Display', serif;
    font-size: 34px; font-weight: 600; color: #fff;
    line-height: 1.12; margin-bottom: 10px;
}
.hero-sub {
    font-size: 15px; font-weight: 300; color: rgba(255,255,255,0.6);
    max-width: 580px; line-height: 1.7; margin-bottom: 22px;
}
.hero-pills { display: flex; flex-wrap: wrap; gap: 7px; }
.hero-pill {
    font-size: 11px; font-weight: 500; padding: 3px 11px; border-radius: 20px;
    background: rgba(255,255,255,0.07); color: rgba(255,255,255,0.55);
    border: 1px solid rgba(255,255,255,0.1);
}

/* ── section header ── */
.sec-eyebrow {
    font-size: 10px; font-weight: 600; letter-spacing: .13em;
    text-transform: uppercase; color: #A8A7A2; margin-bottom: 4px;
}
.sec-title {
    font-family: 'Georgia', serif;
    font-size: 22px; font-weight: 600; color: #1E1D1A; margin-bottom: 4px;
}
.sec-sub { font-size: 13px; color: #6B6A65; line-height: 1.6; }

/* ── finding badge ── */
.finding-badge {
    display: inline-block; font-size: 10px; font-weight: 600;
    letter-spacing: .07em; text-transform: uppercase;
    padding: 2px 8px; border-radius: 20px;
}
.finding-stat {
    display: inline-block; font-size: 12px; font-weight: 600;
    padding: 2px 8px; border-radius: 20px;
}

/* ── metric card ── */
.metric-card {
    background: #EDEAE3; border-radius: 10px;
    padding: 16px 18px; height: 100%;
}
.metric-label { font-size: 12px; color: #6B6A65; margin-bottom: 6px; }
.metric-value { font-size: 28px; font-weight: 600; line-height: 1; }
.metric-sub { font-size: 11px; color: #A8A7A2; margin-top: 4px; }

/* ── toc node button override ── */
.toc-node-card {
    border-radius: 10px; padding: 16px; cursor: pointer;
    border: 1.5px solid rgba(255,255,255,0.12);
    background: rgba(255,255,255,0.06); height: 100%;
    transition: border-color .2s, background .2s;
}
.toc-node-card.active {
    border-color: #1D9E75;
    background: rgba(29,158,117,0.15);
}
.toc-step { font-size: 9px; font-weight: 600; letter-spacing: .12em; text-transform: uppercase; color: rgba(255,255,255,0.32); }
.toc-ntitle { font-size: 14px; font-weight: 600; color: #fff; margin: 6px 0 4px; line-height: 1.25; }
.toc-nsub { font-size: 11px; color: rgba(255,255,255,0.45); line-height: 1.4; }

/* ── toc detail panel ── */
.toc-panel {
    background: rgba(255,255,255,0.07);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 10px; padding: 22px 24px; margin-top: 14px;
}
.toc-panel-title {
    font-family: 'Georgia', serif;
    font-size: 16px; font-weight: 600; color: #fff; margin-bottom: 14px;
}
.toc-item-label {
    font-size: 10px; font-weight: 600; letter-spacing: .08em;
    text-transform: uppercase; color: rgba(255,255,255,0.38); margin-bottom: 4px;
}
.toc-item-text { font-size: 12px; color: rgba(255,255,255,0.72); line-height: 1.6; }

/* ── logic model column ── */
.logic-col { border: 1px solid rgba(30,29,26,0.09); border-radius: 10px; overflow: hidden; height: 100%; }
.logic-col-header { padding: 14px 14px 10px; border-bottom: 1px solid rgba(30,29,26,0.07); }
.logic-col-phase { font-size: 9px; font-weight: 600; letter-spacing: .12em; text-transform: uppercase; margin-bottom: 3px; }
.logic-col-name { font-family: 'Georgia', serif; font-size: 14px; font-weight: 600; line-height: 1.2; }
.logic-col-hz { font-size: 10px; font-weight: 500; padding: 2px 7px; border-radius: 20px; margin-top: 5px; display: inline-block; }
.logic-col-body { padding: 12px 14px 16px; }
.logic-item { display: flex; align-items: flex-start; gap: 7px; margin-bottom: 7px; font-size: 11.5px; line-height: 1.5; color: #3D3C38; }
.logic-dot { width: 5px; height: 5px; border-radius: 50%; flex-shrink: 0; margin-top: 5px; }

/* ── stakeholder tier row ── */
.tier-row {
    border-radius: 10px; padding: 16px 18px; margin-bottom: 12px;
    border: 1px solid rgba(30,29,26,0.08); background: #fff;
}
.tier-title {
    font-size: 10px; font-weight: 600; letter-spacing: .1em;
    text-transform: uppercase; margin-bottom: 10px;
}
.tier-desc { font-size: 11px; color: #A8A7A2; margin-bottom: 10px; }

/* ── stakeholder node card ── */
.snode-card {
    border-radius: 8px; padding: 10px 12px;
    border: 1.5px solid rgba(30,29,26,0.1);
    background: #fff; cursor: pointer;
    border-left-width: 4px; transition: box-shadow .15s;
    font-size: 12px; font-weight: 600; color: #1E1D1A;
    line-height: 1.3; margin-bottom: 6px;
}
.snode-card:hover { box-shadow: 0 2px 8px rgba(0,0,0,0.08); }
.snode-card.selected { box-shadow: 0 4px 16px rgba(0,0,0,0.12); }
.snode-role { font-size: 10px; font-weight: 400; color: #6B6A65; margin-top: 2px; }

/* ── node detail panel ── */
.nd-panel {
    background: #F5F3EE; border-radius: 12px;
    padding: 24px; margin-top: 16px;
    border: 1px solid rgba(30,29,26,0.08);
}
.nd-title { font-family: 'Georgia', serif; font-size: 20px; font-weight: 600; color: #1E1D1A; margin-bottom: 4px; }
.nd-group-tag { font-size: 11px; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; color: #6B6A65; margin-bottom: 16px; }
.nd-block { background: #fff; border: 1px solid rgba(30,29,26,0.08); border-radius: 8px; padding: 14px 16px; }
.nd-block-label { font-size: 10px; font-weight: 600; letter-spacing: .09em; text-transform: uppercase; color: #A8A7A2; margin-bottom: 6px; }
.nd-block-text { font-size: 12.5px; color: #3D3C38; line-height: 1.6; }

/* ── principles strip ── */
.principles-strip {
    background: #1B2B4B; border-radius: 12px;
    padding: 26px 28px; margin-top: 24px;
}
.prin-eyebrow {
    font-size: 10px; font-weight: 600; letter-spacing: .13em;
    text-transform: uppercase; color: rgba(255,255,255,0.32); margin-bottom: 16px;
}
.prin-card { border-left: 2px solid #1D9E75; padding-left: 14px; }
.prin-title { font-size: 13px; font-weight: 600; color: rgba(255,255,255,0.9); margin-bottom: 3px; }
.prin-body { font-size: 11.5px; font-weight: 300; color: rgba(255,255,255,0.5); line-height: 1.55; }

/* ── toc statement ── */
.toc-stmt {
    background: #fff; border: 1px solid rgba(30,29,26,0.08);
    border-left: 4px solid #1D9E75; border-radius: 10px;
    padding: 20px 24px; margin-bottom: 24px;
}
.toc-stmt-eye {
    font-size: 10px; font-weight: 600; letter-spacing: .12em;
    text-transform: uppercase; color: #0F6E56; margin-bottom: 8px;
}
.toc-stmt-text { font-size: 14px; line-height: 1.75; color: #3D3C38; font-weight: 300; }

/* ── divider ── */
.section-divider { border: none; border-top: 1px solid rgba(30,29,26,0.09); margin: 28px 0; }

/* ── tabs styling ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 0; background: #1B2B4B !important;
    border-radius: 10px 10px 0 0; padding: 0 16px;
}
.stTabs [data-baseweb="tab"] {
    color: rgba(255,255,255,0.5) !important;
    font-size: 13px !important; font-weight: 500 !important;
    padding: 14px 18px !important;
    border-bottom: 2px solid transparent !important;
    background: transparent !important;
}
.stTabs [aria-selected="true"] {
    color: #fff !important;
    border-bottom-color: #1D9E75 !important;
    background: transparent !important;
}
.stTabs [data-baseweb="tab-panel"] {
    padding: 24px 0 0 !important;
    background: transparent !important;
}
</style>
""",
        unsafe_allow_html=True,
    )


def hero(eyebrow: str, title: str, subtitle: str, pills: list[str] = None):
    pills_html = ""
    if pills:
        pills_html = '<div class="hero-pills">' + "".join(f'<span class="hero-pill">{p}</span>' for p in pills) + "</div>"
    st.markdown(
        f"""
<div class="hero-block">
  <p class="hero-eyebrow">{eyebrow}</p>
  <h1 class="hero-title">{title}</h1>
  <p class="hero-sub">{subtitle}</p>
  {pills_html}
</div>
""",
        unsafe_allow_html=True,
    )


def section_header(eyebrow: str, title: str, subtitle: str = ""):
    sub = f'<p class="sec-sub">{subtitle}</p>' if subtitle else ""
    st.markdown(
        f'<p class="sec-eyebrow">{eyebrow}</p><h2 class="sec-title">{title}</h2>{sub}',
        unsafe_allow_html=True,
    )
