# components/stakeholder_map.py
import streamlit as st
import plotly.graph_objects as go
from data.content import TIERS, LINKS
from utils.styles import hero, section_header


# ── Build flat node list + position lookup ─────────────────────────

def _build_nodes():
    all_nodes = []
    pos = {}
    for tier in TIERS:
        n = len(tier["nodes"])
        xs = _spread(n)
        for i, node in enumerate(tier["nodes"]):
            entry = {**node, "tier_id": tier["id"], "color": tier["color"],
                     "color_light": tier["color_light"], "tier_label": tier["label"],
                     "tier_desc": tier["desc"]}
            all_nodes.append(entry)
            pos[node["id"]] = (xs[i], tier["y"])
    return all_nodes, pos


def _spread(n: int, x_min=0.3, x_max=5.7):
    if n == 1:
        return [(x_min + x_max) / 2]
    step = (x_max - x_min) / (n - 1)
    return [x_min + i * step for i in range(n)]


ALL_NODES, POSITIONS = _build_nodes()
NODE_IDS = [n["id"] for n in ALL_NODES]
NODE_BY_ID = {n["id"]: n for n in ALL_NODES}

CONNECTED = {}
for lnk in LINKS:
    CONNECTED.setdefault(lnk["s"], set()).add(lnk["t"])
    CONNECTED.setdefault(lnk["t"], set()).add(lnk["s"])


# ── Plotly figure builder ──────────────────────────────────────────

def _build_figure(selected_id: str | None = None):
    fig = go.Figure()

    connected_ids = CONNECTED.get(selected_id, set()) if selected_id else set()

    # ── Base edge trace (all links, gray) ──
    ex, ey = [], []
    for lnk in LINKS:
        x0, y0 = POSITIONS[lnk["s"]]
        x1, y1 = POSITIONS[lnk["t"]]
        ex += [x0, x1, None]
        ey += [y0, y1, None]
    fig.add_trace(go.Scatter(
        x=ex, y=ey, mode="lines",
        line=dict(color="rgba(180,175,168,0.4)", width=1.2),
        hoverinfo="skip", showlegend=False,
    ))

    # ── Highlighted edge trace (links to/from selected) ──
    hx, hy = [], []
    if selected_id:
        sel_node = NODE_BY_ID[selected_id]
        for lnk in LINKS:
            if lnk["s"] == selected_id or lnk["t"] == selected_id:
                x0, y0 = POSITIONS[lnk["s"]]
                x1, y1 = POSITIONS[lnk["t"]]
                hx += [x0, x1, None]
                hy += [y0, y1, None]
        fig.add_trace(go.Scatter(
            x=hx, y=hy, mode="lines",
            line=dict(color=sel_node["color"], width=2.5),
            hoverinfo="skip", showlegend=False,
        ))

    # ── Node traces — one per tier for legend grouping ──
    for tier in TIERS:
        tier_node_ids = [n["id"] for n in tier["nodes"]]
        xs, ys, labels, hovers, sizes, opacities, bcolors, bwidths = [], [], [], [], [], [], [], []

        for nid in tier_node_ids:
            node = NODE_BY_ID[nid]
            x, y = POSITIONS[nid]
            xs.append(x)
            ys.append(y)
            labels.append(f"<b>{node['short']}</b><br><span style='font-size:10px'>{node['role']}</span>")
            hovers.append(
                f"<b>{node['name']}</b><br>"
                f"<i>{tier['label']}</i><br>"
                f"<br><b>Role:</b> {node['role_detail']}"
            )

            if selected_id is None:
                sizes.append(22)
                opacities.append(0.9)
                bcolors.append(tier["color"])
                bwidths.append(1.5)
            elif nid == selected_id:
                sizes.append(30)
                opacities.append(1.0)
                bcolors.append(tier["color"])
                bwidths.append(3)
            elif nid in connected_ids:
                sizes.append(24)
                opacities.append(0.95)
                bcolors.append(tier["color"])
                bwidths.append(2.5)
            else:
                sizes.append(18)
                opacities.append(0.2)
                bcolors.append("#CCC")
                bwidths.append(1)

        fig.add_trace(go.Scatter(
            x=xs, y=ys,
            mode="markers+text",
            name=tier["label"],
            text=[NODE_BY_ID[nid]["short"] for nid in tier_node_ids],
            textposition="bottom center",
            textfont=dict(size=10, color=tier["color"]),
            marker=dict(
                size=sizes,
                color=[tier["color_light"]] * len(tier_node_ids),
                opacity=opacities,
                line=dict(color=bcolors, width=bwidths),
                symbol="circle",
            ),
            customdata=[nid for nid in tier_node_ids],
            hovertemplate="%{hovertext}<extra></extra>",
            hovertext=hovers,
            hoverlabel=dict(
                bgcolor=tier["color"],
                font_color="white",
                font_size=12,
                bordercolor=tier["color"],
            ),
        ))

    # ── Tier labels (y-axis annotations) ──
    for tier in TIERS:
        fig.add_annotation(
            x=-0.08, y=tier["y"],
            text=f"<b>{tier['label']}</b><br><span style='font-size:9px;color:#A8A7A2'>{tier['desc']}</span>",
            showarrow=False,
            xref="paper", yref="y",
            xanchor="right",
            font=dict(size=10, color=tier["color"]),
            align="right",
        )

    fig.update_layout(
        height=520,
        margin=dict(l=160, r=20, t=20, b=40),
        paper_bgcolor="white",
        plot_bgcolor="white",
        showlegend=True,
        legend=dict(
            orientation="h", yanchor="bottom", y=1.02,
            xanchor="left", x=0,
            font=dict(size=11),
            itemsizing="constant",
        ),
        xaxis=dict(
            visible=False, range=[-0.2, 6.2],
            fixedrange=True,
        ),
        yaxis=dict(
            visible=False, range=[-0.6, 4.6],
            fixedrange=True,
        ),
        hoverdistance=12,
        dragmode=False,
    )
    return fig


# ── Node detail panel ──────────────────────────────────────────────

def _render_detail(node: dict):
    tier = next(t for t in TIERS if t["id"] == node["tier_id"])
    initials = "".join(w[0] for w in node["short"].split()[:3]).upper()

    st.markdown(
        f"""
<div class="nd-panel">
  <div style="display:flex;align-items:center;gap:16px;margin-bottom:14px">
    <div style="width:48px;height:48px;border-radius:10px;background:{node["color_light"]};
        color:{node["color"]};font-size:12px;font-weight:700;display:flex;
        align-items:center;justify-content:center;flex-shrink:0">{initials}</div>
    <div>
      <p class="nd-title">{node["name"]}</p>
      <p class="nd-group-tag">{tier["label"]} · {node["role"]}</p>
    </div>
  </div>
</div>
""",
        unsafe_allow_html=True,
    )

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(
            f'<div class="nd-block"><p class="nd-block-label">Role in implementation</p>'
            f'<p class="nd-block-text">{node["role_detail"]}</p></div>',
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f'<div class="nd-block"><p class="nd-block-label">H.R. 1 connection</p>'
            f'<p class="nd-block-text">{node["hr1_link"]}</p></div>',
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f'<div class="nd-block"><p class="nd-block-label">Key actions</p>'
            f'<p class="nd-block-text">{node["key_actions"]}</p></div>',
            unsafe_allow_html=True,
        )

    # Connected nodes chips
    conn_ids = sorted(CONNECTED.get(node["id"], set()))
    if conn_ids:
        st.markdown(
            f'<p style="font-size:10px;font-weight:600;letter-spacing:.09em;text-transform:uppercase;color:#A8A7A2;margin:14px 0 8px">'
            f'Connected to ({len(conn_ids)})</p>',
            unsafe_allow_html=True,
        )
        chip_cols = st.columns(min(len(conn_ids), 6))
        for i, cid in enumerate(conn_ids):
            cn = NODE_BY_ID.get(cid)
            if cn:
                ct = next(t for t in TIERS if t["id"] == cn["tier_id"])
                with chip_cols[i % len(chip_cols)]:
                    if st.button(
                        cn["short"],
                        key=f"chip_{node['id']}_{cid}",
                        use_container_width=True,
                    ):
                        st.session_state.selected_node = cid
                        st.rerun()


# ── Main render ────────────────────────────────────────────────────

def render_stakeholder_map():
    hero(
        eyebrow="Stakeholder Map · Agency & Partner Relationships",
        title="H.R. 1 Implementation Ecosystem",
        subtitle="All federal, state, city, and community partners in SF's work requirement implementation. Click any node to see connections, role details, and key actions.",
    )

    section_header(
        "Stakeholder network — 17 agencies & partners",
        "Click any node to highlight connections and see role details",
        "Arranged by accountability tier from federal authority (top) to community delivery (bottom). Lines show authority and information flows.",
    )

    if "selected_node" not in st.session_state:
        st.session_state.selected_node = None

    selected_id = st.session_state.selected_node

    # ── Plotly chart ───────────────────────────────────────────────
    fig = _build_figure(selected_id)
    event = st.plotly_chart(
        fig,
        use_container_width=True,
        on_select="rerun",
        key="stakeholder_chart",
        config={"displayModeBar": False},
    )

    # Handle click
    if event and hasattr(event, "selection") and event.selection:
        pts = event.selection.get("points", [])
        if pts:
            pt = pts[0]
            curve = pt.get("curve_number", 0)
            point_idx = pt.get("point_number", 0)
            # Offset by 2 because first two traces are edge lines
            node_trace_index = curve - 2
            if node_trace_index >= 0:
                # Find which tier this trace belongs to
                flat_idx = 0
                for ti, tier in enumerate(TIERS):
                    if ti == node_trace_index:
                        nid = tier["nodes"][point_idx]["id"]
                        if st.session_state.selected_node == nid:
                            st.session_state.selected_node = None
                        else:
                            st.session_state.selected_node = nid
                        st.rerun()
                    flat_idx += len(tier["nodes"])

    # Quick-select buttons
    st.markdown(
        '<p style="font-size:11px;color:#A8A7A2;margin-bottom:8px">Quick select: click a stakeholder to jump to their detail</p>',
        unsafe_allow_html=True,
    )
    btn_cols = st.columns(6)
    btn_idx = 0
    for tier in TIERS:
        for node in tier["nodes"]:
            with btn_cols[btn_idx % 6]:
                label = f"{'● ' if selected_id == node['id'] else ''}{node['short']}"
                if st.button(label, key=f"qs_{node['id']}", use_container_width=True):
                    st.session_state.selected_node = None if selected_id == node["id"] else node["id"]
                    st.rerun()
            btn_idx += 1

    # ── Detail panel ───────────────────────────────────────────────
    if selected_id and selected_id in NODE_BY_ID:
        st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
        _render_detail(NODE_BY_ID[selected_id])

    # ── Tier legend reference ──────────────────────────────────────
    st.markdown("<hr class='section-divider'>", unsafe_allow_html=True)
    section_header("Stakeholder tiers", "All agencies and partners by accountability level")
    for tier in TIERS:
        with st.expander(f"{tier['label']} — {len(tier['nodes'])} {'agency' if len(tier['nodes'])==1 else 'agencies/partners'}"):
            node_cols = st.columns(min(len(tier["nodes"]), 3))
            for i, node in enumerate(tier["nodes"]):
                with node_cols[i % 3]:
                    st.markdown(
                        f'<div style="border-left:3px solid {tier["color"]};padding:8px 12px;'
                        f'background:{tier["color_light"]};border-radius:0 6px 6px 0;margin-bottom:8px">'
                        f'<p style="font-size:12px;font-weight:600;color:{tier["color"]};margin-bottom:2px">{node["short"]}</p>'
                        f'<p style="font-size:11px;color:#6B6A65">{node["role"]}</p>'
                        f'</div>',
                        unsafe_allow_html=True,
                    )
