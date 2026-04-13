# components/logic_model.py
import streamlit as st
from data.content import TOC_NODES, LOGIC_MODEL_COLS
from utils.styles import LOGIC_THEMES, hero, section_header


def render_logic_model():
    hero(
        eyebrow="Logic Model · Theory of Change",
        title="From Compliance to Stability",
        subtitle="Click each stage to explore the causal logic — from the policy challenge through to long-term impact for San Francisco families.",
    )

    _render_toc()
    _render_toc_statement()

    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)

    section_header(
        "Logic model",
        "Full logic model — inputs through impact",
        "Six-stage causal chain from resources and activities through to long-term economic stability for SF families.",
    )
    _render_logic_model_grid()


# ── Theory of Change ───────────────────────────────────────────────

def _render_toc():
    section_header(
        "Theory of change — interactive",
        "Select any stage to explore the logic",
        "Click a node to reveal the detailed reasoning and evidence behind each stage of the theory of change.",
    )

    if "toc_selected" not in st.session_state:
        st.session_state.toc_selected = None

    st.markdown(
        '<div style="background:#1B2B4B;border-radius:12px;padding:28px 28px 20px;margin-bottom:8px">',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<p style="font-size:10px;font-weight:600;letter-spacing:.13em;text-transform:uppercase;color:rgba(255,255,255,0.32);margin-bottom:16px">Theory of change — causal flow</p>',
        unsafe_allow_html=True,
    )

    cols = st.columns(5)
    for node, col in zip(TOC_NODES, cols):
        with col:
            is_active = st.session_state.toc_selected == node["id"]
            border = f"1.5px solid {node['color']}" if is_active else "1px solid rgba(255,255,255,0.12)"
            bg = f"rgba(255,255,255,0.13)" if is_active else "rgba(255,255,255,0.06)"
            tag_html = f'<span style="font-size:10px;font-weight:600;padding:3px 8px;border-radius:20px;background:{node["color_light"]};color:{node["color"]};display:inline-block;margin-top:8px">{node["tag"]}</span>'
            st.markdown(
                f"""
<div style="border:{border};border-radius:10px;padding:16px;background:{bg};min-height:160px">
  <p style="font-size:9px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:rgba(255,255,255,0.32)">Stage {node["step"]}</p>
  <p style="font-size:14px;font-weight:600;color:#fff;line-height:1.25;margin:6px 0 4px">{node["title"]}</p>
  <p style="font-size:11px;color:rgba(255,255,255,0.45);line-height:1.4">{node["sub"]}</p>
  {tag_html}
</div>
""",
                unsafe_allow_html=True,
            )
            if st.button(
                "Selected ✓" if is_active else "Explore →",
                key=f"toc_btn_{node['id']}",
                use_container_width=True,
            ):
                st.session_state.toc_selected = None if is_active else node["id"]
                st.rerun()

    # Detail panel
    if st.session_state.toc_selected:
        selected = next((n for n in TOC_NODES if n["id"] == st.session_state.toc_selected), None)
        if selected:
            st.markdown(
                f'<div class="toc-panel"><p class="toc-panel-title">{selected["label"]}</p>',
                unsafe_allow_html=True,
            )
            item_cols = st.columns(2) if len(selected["items"]) <= 4 else st.columns(3)
            for i, item in enumerate(selected["items"]):
                with item_cols[i % len(item_cols)]:
                    st.markdown(
                        f'<p class="toc-item-label">{item["label"]}</p>'
                        f'<p class="toc-item-text">{item["text"]}</p>',
                        unsafe_allow_html=True,
                    )
            st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)  # close navy wrapper


def _render_toc_statement():
    st.markdown(
        """
<div class="toc-stmt">
  <p class="toc-stmt-eye">Theory of change — core argument</p>
  <p class="toc-stmt-text">
    <strong style="font-weight:600;color:#1E1D1A">If</strong> San Francisco uses CalWORKs outcome data to segment populations by risk,
    <strong style="font-weight:600;color:#1E1D1A">and</strong> directs targeted supportive services, simplified administrative pathways,
    and proactive navigator capacity to those most vulnerable to procedural benefit loss,
    <strong style="font-weight:600;color:#1E1D1A">and</strong> monitors outcomes continuously from day one,
    <strong style="font-weight:600;color:#1E1D1A">then</strong> H.R. 1 work requirements will produce increased employment and earnings —
    rather than avoidable benefit loss — converting federal compliance into a driver of long-term economic stability for San Francisco families.
  </p>
</div>
""",
        unsafe_allow_html=True,
    )


# ── Logic Model Grid ───────────────────────────────────────────────

def _render_logic_model_grid():
    cols = st.columns(6)
    for col_data, col in zip(LOGIC_MODEL_COLS, cols):
        theme = LOGIC_THEMES[col_data["theme"]]
        is_impact = col_data["theme"] == "imp"

        bg_color = "#1B2B4B" if is_impact else "#ffffff"
        text_color = "rgba(255,255,255,0.8)" if is_impact else "#3D3C38"
        header_html = (
            f'<div style="padding:14px 14px 10px;background:{theme["header_bg"]};'
            f'border-bottom:1px solid rgba({"255,255,255" if is_impact else "30,29,26"},0.08)">'
            f'<p style="font-size:9px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:{theme["phase_color"]};margin-bottom:3px">'
            f'{col_data["step"]}</p>'
            f'<p style="font-size:14px;font-weight:600;color:{theme["phase_color"]};font-family:Georgia,serif;line-height:1.2">'
            f'{col_data["title"]}</p>'
        )
        if col_data.get("horizon"):
            hz_bg = "rgba(255,255,255,0.12)" if is_impact else theme["header_bg"]
            hz_color = "rgba(255,255,255,0.75)" if is_impact else theme["phase_color"]
            header_html += (
                f'<span style="font-size:10px;font-weight:500;padding:2px 7px;border-radius:20px;'
                f'background:{hz_bg};color:{hz_color};margin-top:5px;display:inline-block">'
                f'{col_data["horizon"]}</span>'
            )
        header_html += "</div>"

        items_html = '<div style="padding:12px 14px 16px">'
        for item in col_data["items"]:
            items_html += (
                f'<div style="display:flex;align-items:flex-start;gap:7px;margin-bottom:7px">'
                f'<span style="width:4px;height:4px;border-radius:50%;background:{theme["dot"]};'
                f'flex-shrink:0;margin-top:5px;display:inline-block"></span>'
                f'<span style="font-size:11.5px;line-height:1.5;color:{text_color}">{item}</span>'
                f'</div>'
            )
        items_html += "</div>"

        with col:
            st.markdown(
                f'<div style="background:{bg_color};border:1px solid rgba({"255,255,255" if is_impact else "30,29,26"},0.09);'
                f'border-radius:10px;overflow:hidden;height:100%">'
                f'{header_html}{items_html}</div>',
                unsafe_allow_html=True,
            )
