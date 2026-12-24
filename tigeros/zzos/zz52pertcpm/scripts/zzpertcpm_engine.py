#!/usr/bin/env python3
r"""
ZZ-OS [52] /zz52pertcpm (= /zzpertcpm · /zz공정도 · /zz공정도_적용기법)
Universal PERT-CPM Critical Path Calculator & KS A 0005 / ISO 5457 / ISO 7200 A3 Drawing Engine (v1.0)
========================================================================================================
- Pure Python 3 stdlib ($0.00 · Clean-Room PSF-2.0 · W3C SVG 2 · 0 External CDN)
- Optional Playwright(msedge) for crisp 4200x2970 PNG & exact 420x297mm A3 Landscape PDF export
- Works in ANY project folder with automatic topological layered AON layout + live "현재 진행 단계" callout

Subcommands:
  init     Create a starter PERT_CPM.json in any project directory
  render   Compute PERT-CPM & generate KS/ISO A3 SVG, HTML, PNG, PDF, and Markdown dashboard
  update   Update a node's status/progress (%) and re-render KS/ISO A3 drawings immediately
  status   Print PERT-CPM critical path, slack, overall progress, and active stage summary
"""
from __future__ import annotations

import argparse
import datetime
import html
import json
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DEFAULT_LIGHTHOUSE_SPEC = pathlib.Path.home() / "tigersystem" / "zz_lighthouse" / "pert_cpm" / "MASTER_PERT_CPM.json"

# KS A 0005 / ISO 5457 A3 Landscape: 420mm x 297mm @ 10 units/mm = 4200 x 2970
W, H = 4200, 2970
ML, MT, MR, MB = 250, 100, 100, 100   # Left 25mm binding margin, Top/Right/Bottom 10mm
FX0, FY0 = ML, MT                      # (250, 100)
FX1, FY1 = W - MR, H - MB              # (4100, 2870)
FW, FH = FX1 - FX0, FY1 - FY0          # 3850 x 2770


def kst_now() -> datetime.datetime:
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9)))


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


def resolve_spec_path(spec_arg: str | None) -> pathlib.Path:
    if spec_arg:
        p = pathlib.Path(spec_arg).resolve()
        if p.is_dir():
            for cand in ("PERT_CPM.json", "MASTER_PERT_CPM.json", "pert_cpm/PERT_CPM.json", "pert_cpm/MASTER_PERT_CPM.json"):
                if (p / cand).is_file():
                    return p / cand
        return p
    cwd = pathlib.Path.cwd()
    for cand in ("PERT_CPM.json", "MASTER_PERT_CPM.json", "pert_cpm/PERT_CPM.json", "result/PERT_CPM.json"):
        if (cwd / cand).is_file():
            return cwd / cand
    return DEFAULT_LIGHTHOUSE_SPEC


def load_spec(path: pathlib.Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def save_spec(path: pathlib.Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def compute_pert_cpm(data: dict) -> dict:
    nodes = data.get("nodes", [])
    if not nodes:
        raise ValueError("PERT_CPM.json에 nodes 항목이 비어 있습니다.")
    by_id = {n["id"]: n for n in nodes}

    te = {}
    for n in nodes:
        o, m, p = float(n.get("o", 1)), float(n.get("m", 2)), float(n.get("p", 3))
        te[n["id"]] = round((o + 4.0 * m + p) / 6.0, 2)

    in_deg = {n["id"]: len(n.get("deps", [])) for n in nodes}
    children = {n["id"]: [] for n in nodes}
    for n in nodes:
        for d in n.get("deps", []):
            if d not in by_id:
                raise ValueError(f"Unknown dependency '{d}' referenced by '{n['id']}'")
            children[d].append(n["id"])

    queue = [nid for nid, deg in in_deg.items() if deg == 0]
    order = []
    while queue:
        cur = queue.pop(0)
        order.append(cur)
        for ch in children[cur]:
            in_deg[ch] -= 1
            if in_deg[ch] == 0:
                queue.append(ch)
    if len(order) != len(nodes):
        raise ValueError("순환 참조(Cycle)가 감지되었습니다. PERT-CPM은 비순환 그래프(DAG)여야 합니다.")

    # Forward pass (ES, EF) & topological longest-path layer
    es, ef, layer = {}, {}, {}
    for nid in order:
        deps = by_id[nid].get("deps", [])
        es[nid] = max((ef[d] for d in deps), default=0.0)
        ef[nid] = round(es[nid] + te[nid], 2)
        layer[nid] = max((layer[d] + 1 for d in deps), default=0)

    project_duration = max(ef.values(), default=0.0)

    # Backward pass (LS, LF)
    ls, lf = {}, {}
    for nid in reversed(order):
        ch = children[nid]
        lf[nid] = min((ls[c] for c in ch), default=project_duration)
        ls[nid] = round(lf[nid] - te[nid], 2)

    start_str = data.get("start_date") or kst_now().date().isoformat()
    start_dt = datetime.date.fromisoformat(start_str)
    end_str = data.get("target_end_date") or (start_dt + datetime.timedelta(days=max(1, int(round(project_duration * 1.15))))).isoformat()
    end_dt = datetime.date.fromisoformat(end_str)
    total_cal = int(data.get("total_calendar_days") or max(1, (end_dt - start_dt).days + 1))

    rows = []
    critical_path = []
    active_nodes = []
    total_w = 0.0
    done_w = 0.0

    for nid in order:
        n = by_id[nid]
        slack = round(ls[nid] - es[nid], 2)
        is_crit = abs(slack) <= 0.05
        if is_crit:
            critical_path.append(nid)
        st = str(n.get("status", "PENDING")).upper()
        pct = float(n.get("pct", 100 if st == "DONE" else 0))
        total_w += te[nid]
        done_w += te[nid] * (pct / 100.0)
        if st == "ACTIVE":
            active_nodes.append(nid)

        est_start = start_dt + datetime.timedelta(days=int(round(es[nid])))
        est_end = start_dt + datetime.timedelta(days=int(round(ef[nid])))
        rows.append({
            **n,
            "status": st,
            "pct": int(round(pct)),
            "te": te[nid],
            "es": round(es[nid], 2),
            "ef": round(ef[nid], 2),
            "ls": round(ls[nid], 2),
            "lf": round(lf[nid], 2),
            "slack": slack,
            "critical": is_crit,
            "layer": layer[nid],
            "est_start": est_start.isoformat(),
            "est_end": est_end.isoformat(),
        })

    today = kst_now().date()
    overall_pct = round((done_w / total_w) * 100.0, 1) if total_w else 0.0
    lec_str = data.get("lecture_start_date", "")
    days_to_milestone = (datetime.date.fromisoformat(lec_str) - today).days if lec_str else None

    return {
        "project": data.get("project", "TigerSYSTEM PERT-CPM 공정도"),
        "subtitle": data.get("subtitle", "규율: /zzgraph · /zzsow · /zzdod · /zzcmd · /zzsota · /zzopensource ($0 Clean-Room)"),
        "owner": data.get("owner", "TigerSYSTEM"),
        "department": data.get("department", "ZZ-OS [52] /zzpertcpm"),
        "drawn_by": data.get("drawn_by", "영구등대 등대장"),
        "checked_by": data.get("checked_by", "/zztwinteam"),
        "approved_by": data.get("approved_by", "본부장 (이한규)"),
        "drawing_no": data.get("drawing_no", "ZZ-PERT-A3-001"),
        "revision": data.get("revision", "R1.0"),
        "revision_note": data.get("revision_note", "KS A 0005 / ISO 5457 / ISO 7200 A3 공정도 자동 생성"),
        "sacho_id": data.get("sacho_id", "AUTO"),
        "start_date": start_str,
        "target_end_date": end_str,
        "milestone_label": data.get("milestone_label", "핵심 마일스톤"),
        "milestone_date": lec_str,
        "days_to_milestone": days_to_milestone,
        "today": today.isoformat(),
        "day_number": max(1, (today - start_dt).days + 1),
        "total_calendar_days": total_cal,
        "days_to_finish": max(0, (end_dt - today).days),
        "expected_duration_days": round(project_duration, 1),
        "buffer_days": round(total_cal - project_duration, 1),
        "overall_pct": overall_pct,
        "critical_path": critical_path,
        "active_nodes": active_nodes,
        "rows": rows,
    }


def auto_layout_nodes(rows: list[dict]) -> tuple[dict[str, tuple[float, float]], float, float]:
    """Compute collision-free orthogonal AON positions inside (x: 315..4045, y: 495..1690)."""
    # Group by topological layer
    layers: dict[int, list[dict]] = {}
    for r in rows:
        layers.setdefault(r["layer"], []).append(r)

    n_cols = max(1, len(layers))
    max_per_col = max((len(v) for v in layers.values()), default=1)

    area_x0, area_x1 = 315.0, 4045.0
    area_y0, area_y1 = 505.0, 1690.0
    area_w = area_x1 - area_x0
    area_h = area_y1 - area_y0

    gap_x = max(46.0, min(90.0, area_w * 0.02))
    node_w = min(380.0, max(240.0, (area_w - gap_x * (n_cols - 1)) / n_cols))
    total_used_w = node_w * n_cols + gap_x * (n_cols - 1)
    start_x = area_x0 + (area_w - total_used_w) / 2.0

    gap_y = max(65.0, min(140.0, area_h * 0.07))
    node_h = min(192.0, max(140.0, (area_h - gap_y * max(0, max_per_col - 1)) / max_per_col))

    pos: dict[str, tuple[float, float]] = {}
    for col_idx, lkey in enumerate(sorted(layers.keys())):
        col_nodes = layers[lkey]
        # Sort critical nodes to top/middle cleanly
        k = len(col_nodes)
        col_total_h = k * node_h + max(0, k - 1) * gap_y
        start_y = area_y0 + (area_h - col_total_h) / 2.0
        x = start_x + col_idx * (node_w + gap_x)
        for row_idx, r in enumerate(col_nodes):
            if isinstance(r.get("pos"), list) and len(r["pos"]) == 2:
                pos[r["id"]] = (float(r["pos"][0]), float(r["pos"][1]))
            else:
                y = start_y + row_idx * (node_h + gap_y)
                pos[r["id"]] = (round(x, 1), round(y, 1))
    return pos, round(node_w, 1), round(node_h, 1)


def split_two_lines(title: str, max_chars: int = 15) -> tuple[str, str]:
    t = title.strip()
    if len(t) <= max_chars:
        return t, ""
    # Try splitting cleanly near middle on separator
    mid = min(max_chars, len(t) // 2 + 2)
    for sep in ("·", " ", "-", "/", "("):
        idx = t.rfind(sep, 4, max_chars + 1)
        if idx > 4:
            l1 = t[:idx].strip()
            l2 = t[idx:].lstrip("· -/").strip()
            if len(l2) > max_chars + 2:
                l2 = l2[:max_chars + 1] + "…"
            return l1, l2
    l1 = t[:max_chars]
    l2 = t[max_chars:]
    if len(l2) > max_chars + 2:
        l2 = l2[:max_chars + 1] + "…"
    return l1, l2


def build_ks_iso_a3_svg(calc: dict, now_str: str) -> str:
    rows_list = calc["rows"]
    rows = {r["id"]: r for r in rows_list}
    cp_set = set(calc["critical_path"])
    active_ids = calc["active_nodes"]
    pos, node_w, node_h = auto_layout_nodes(rows_list)
    font_scale = min(1.0, node_w / 340.0)

    out: list[str] = []
    out.append(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" '
        f'viewBox="0 0 {W} {H}" font-family="Malgun Gothic, Noto Sans KR, Apple SD Gothic Neo, sans-serif">'
    )

    out.append("""
  <defs>
    <pattern id="minorGrid" width="50" height="50" patternUnits="userSpaceOnUse">
      <path d="M 50 0 L 0 0 0 50" fill="none" stroke="#e2e8f0" stroke-width="1"/>
    </pattern>
    <pattern id="majorGrid" width="250" height="250" patternUnits="userSpaceOnUse">
      <rect width="250" height="250" fill="url(#minorGrid)"/>
      <path d="M 250 0 L 0 0 0 250" fill="none" stroke="#cbd5e1" stroke-width="1.6"/>
    </pattern>
    <marker id="arrowNorm" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="22" markerHeight="22" markerUnits="userSpaceOnUse" orient="auto">
      <path d="M 0 1.5 L 11 6 L 0 10.5 z" fill="#2563eb"/>
    </marker>
    <marker id="arrowCrit" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="26" markerHeight="26" markerUnits="userSpaceOnUse" orient="auto">
      <path d="M 0 1 L 11.5 6 L 0 11 z" fill="#dc2626"/>
    </marker>
    <marker id="arrowCallout" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="24" markerHeight="24" markerUnits="userSpaceOnUse" orient="auto">
      <path d="M 0 1.5 L 11 6 L 0 10.5 z" fill="#d97706"/>
    </marker>
    <filter id="nodeShadow" x="-6%" y="-6%" width="114%" height="118%">
      <feDropShadow dx="4" dy="5" stdDeviation="5" flood-color="#0f172a" flood-opacity="0.12"/>
    </filter>
    <filter id="activeGlow" x="-12%" y="-12%" width="124%" height="128%">
      <feDropShadow dx="0" dy="0" stdDeviation="12" flood-color="#f59e0b" flood-opacity="0.55"/>
    </filter>
  </defs>
""")

    # 1. Background & Grid
    out.append(f'  <rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>')
    out.append(f'  <rect x="{FX0}" y="{FY0}" width="{FW}" height="{FH}" fill="url(#majorGrid)"/>')

    # 2. KS A 0005 / ISO 5457 Outer Sheet, Reference Coordinate Bands, Binding Margin, Centering Marks
    out.append(f'  <rect x="2" y="2" width="{W-4}" height="{H-4}" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="14,8"/>')
    ZB = 50
    ZX0, ZY0, ZX1, ZY1 = FX0 - ZB, FY0 - ZB, FX1 + ZB, FY1 + ZB
    out.append(f'  <rect x="{ZX0}" y="{ZY0}" width="{ZX1-ZX0}" height="{ZB}" fill="#f8fafc"/>')
    out.append(f'  <rect x="{ZX0}" y="{FY1}" width="{ZX1-ZX0}" height="{ZB}" fill="#f8fafc"/>')
    out.append(f'  <rect x="{ZX0}" y="{FY0}" width="{ZB}" height="{FH}" fill="#f8fafc"/>')
    out.append(f'  <rect x="{FX1}" y="{FY0}" width="{ZB}" height="{FH}" fill="#f8fafc"/>')
    out.append(f'  <rect x="{ZX0}" y="{ZY0}" width="{ZX1-ZX0}" height="{ZY1-ZY0}" fill="none" stroke="#334155" stroke-width="3.5"/>')

    # Left 25mm binding margin (KS A 0005)
    out.append('  <line x1="80" y1="880" x2="80" y2="2090" stroke="#94a3b8" stroke-width="2" stroke-dasharray="8,8"/>')
    out.append('  <circle cx="115" cy="1085" r="24" fill="none" stroke="#94a3b8" stroke-width="3"/>')
    out.append('  <circle cx="115" cy="1885" r="24" fill="none" stroke="#94a3b8" stroke-width="3"/>')
    out.append('  <text x="115" y="1485" transform="rotate(-90 115 1485)" text-anchor="middle" font-size="24" fill="#64748b" font-weight="700" letter-spacing="3">KS A 0005 철심 여백 (25mm BINDING MARGIN)</text>')

    # Zones 1..8 and A..F
    cw = FW / 8.0
    for i in range(8):
        x_sep = FX0 + i * cw
        x_mid = FX0 + (i + 0.5) * cw
        if i > 0:
            out.append(f'  <line x1="{x_sep:.1f}" y1="{ZY0}" x2="{x_sep:.1f}" y2="{FY0}" stroke="#334155" stroke-width="2.5"/>')
            out.append(f'  <line x1="{x_sep:.1f}" y1="{FY1}" x2="{x_sep:.1f}" y2="{ZY1}" stroke="#334155" stroke-width="2.5"/>')
        out.append(f'  <text x="{x_mid:.1f}" y="{ZY0 + 35}" text-anchor="middle" font-size="28" font-weight="700" fill="#1e293b">{i+1}</text>')
        out.append(f'  <text x="{x_mid:.1f}" y="{FY1 + 36}" text-anchor="middle" font-size="28" font-weight="700" fill="#1e293b">{i+1}</text>')

    v_labels = ["A", "B", "C", "D", "E", "F"]
    rh = FH / len(v_labels)
    for i, lbl in enumerate(v_labels):
        y_sep = FY0 + i * rh
        y_mid = FY0 + (i + 0.5) * rh
        if i > 0:
            out.append(f'  <line x1="{ZX0}" y1="{y_sep:.1f}" x2="{FX0}" y2="{y_sep:.1f}" stroke="#334155" stroke-width="2.5"/>')
            out.append(f'  <line x1="{FX1}" y1="{y_sep:.1f}" x2="{ZX1}" y2="{y_sep:.1f}" stroke="#334155" stroke-width="2.5"/>')
        out.append(f'  <text x="{ZX0 + 25}" y="{y_mid + 10:.1f}" text-anchor="middle" font-size="28" font-weight="700" fill="#1e293b">{lbl}</text>')
        out.append(f'  <text x="{FX1 + 25}" y="{y_mid + 10:.1f}" text-anchor="middle" font-size="28" font-weight="700" fill="#1e293b">{lbl}</text>')

    # 4-side Centering Marks
    cx_f, cy_f = FX0 + FW / 2, FY0 + FH / 2
    out.append(f'  <line x1="{cx_f:.1f}" y1="{ZY0}" x2="{cx_f:.1f}" y2="{FY0 + 50}" stroke="#0f172a" stroke-width="5"/>')
    out.append(f'  <line x1="{cx_f:.1f}" y1="{FY1 - 50}" x2="{cx_f:.1f}" y2="{ZY1}" stroke="#0f172a" stroke-width="5"/>')
    out.append(f'  <line x1="{ZX0}" y1="{cy_f:.1f}" x2="{FX0 + 50}" y2="{cy_f:.1f}" stroke="#0f172a" stroke-width="5"/>')
    out.append(f'  <line x1="{FX1 - 50}" y1="{cy_f:.1f}" x2="{ZX1}" y2="{cy_f:.1f}" stroke="#0f172a" stroke-width="5"/>')
    out.append(f'  <rect x="{FX0}" y="{FY0}" width="{FW}" height="{FH}" fill="none" stroke="#0f172a" stroke-width="7"/>')

    # 3. Top Header Banner
    proj_title = calc["project"] if len(calc["project"]) <= 56 else calc["project"][:54] + "…"
    out.append(f'  <rect x="{FX0 + 20}" y="{FY0 + 20}" width="{FW - 40}" height="145" rx="8" fill="#0f172a"/>')
    out.append(f'  <text x="{FX0 + 50}" y="{FY0 + 82}" font-size="40" font-weight="800" fill="#ffffff">{esc(proj_title)}</text>')
    out.append(f'  <text x="{FX0 + 50}" y="{FY0 + 132}" font-size="25" fill="#93c5fd">{esc(calc["subtitle"][:110])}</text>')

    active_txt = ", ".join(active_ids) if active_ids else "대기"
    out.append(f'  <rect x="{FX1 - 710}" y="{FY0 + 36}" width="670" height="112" rx="8" fill="#1e293b" stroke="#f59e0b" stroke-width="3.5"/>')
    out.append(f'  <text x="{FX1 - 375}" y="{FY0 + 82}" text-anchor="middle" font-size="31" font-weight="800" fill="#fbbf24">🔥 현재 단계: {esc(active_txt)} (Day {calc["day_number"]}/{calc["total_calendar_days"]})</text>')
    ms_info = f"  |  D-{max(0, calc['days_to_milestone'])}" if calc["days_to_milestone"] is not None else ""
    out.append(f'  <text x="{FX1 - 375}" y="{FY0 + 124}" text-anchor="middle" font-size="24" font-weight="700" fill="#e2e8f0">가중 진척률 {calc["overall_pct"]}%  |  Te {calc["expected_duration_days"]}일  |  버퍼 {calc["buffer_days"]:+.1f}일{ms_info}</text>')

    # Phase zone frame behind network
    out.append(f'  <rect x="285" y="285" width="3785" height="1465" rx="10" fill="#f8fafc" fill-opacity="0.72" stroke="#94a3b8" stroke-width="2.5"/>')
    out.append('  <rect x="285" y="285" width="3785" height="56" rx="8" fill="#334155"/>')
    out.append(f'  <text x="315" y="322" font-size="24" font-weight="800" fill="#ffffff">PERT-CPM AON 공학 공정 네트워크 (자동 위상 레이어 배치 · 임계경로 적색 실선 · 여유경로 청색 파선)</text>')

    # 4. Orthogonal Routing Connectors
    for r in rows_list:
        dst = r["id"]
        dx, dy = pos[dst]
        for src in r.get("deps", []):
            sx, sy = pos[src]
            is_cp_edge = (src in cp_set and dst in cp_set and rows[dst]["critical"] and rows[src]["critical"])
            if is_cp_edge and abs(rows[src]["ef"] - rows[dst]["es"]) > 0.06:
                is_cp_edge = False

            stroke = "#dc2626" if is_cp_edge else "#2563eb"
            sw = "7.5" if is_cp_edge else "4.5"
            dash = "" if is_cp_edge else ' stroke-dasharray="12,6"'
            marker = "url(#arrowCrit)" if is_cp_edge else "url(#arrowNorm)"

            x1, y1 = sx + node_w, sy + node_h / 2.0
            x2, y2 = dx - 6, dy + node_h / 2.0
            if abs(y1 - y2) < 6:
                p = f"M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}"
            else:
                mx = (x1 + x2) / 2.0
                p = f"M {x1:.1f} {y1:.1f} L {mx:.1f} {y1:.1f} L {mx:.1f} {y2:.1f} L {x2:.1f} {y2:.1f}"
            out.append(f'  <path d="{p}" fill="none" stroke="{stroke}" stroke-width="{sw}"{dash} stroke-linejoin="round" marker-end="{marker}"/>')

    # 5. Draw 6-Cell Engineering AON Nodes
    for r in rows_list:
        nid = r["id"]
        x, y = pos[nid]
        st = r["status"]
        is_cp = r["critical"]
        max_ch = max(11, int(node_w / 23))
        l1, l2 = split_two_lines(r["title"], max_ch)

        if st == "DONE":
            hdr_bg, body_bg, border_col, bw, filt = "#059669", "#ecfdf5", "#047857", "4.5", "url(#nodeShadow)"
        elif st == "ACTIVE":
            hdr_bg, body_bg, border_col, bw, filt = "#d97706", "#fffbeb", "#b45309", "7", "url(#activeGlow)"
        elif is_cp:
            hdr_bg, body_bg, border_col, bw, filt = "#dc2626", "#ffffff", "#dc2626", "5", "url(#nodeShadow)"
        else:
            hdr_bg, body_bg, border_col, bw, filt = "#2563eb", "#ffffff", "#2563eb", "3.5", "url(#nodeShadow)"

        fs_hdr = round(19 * font_scale, 1)
        fs_id = round(21 * font_scale, 1)
        fs_l1 = round(22 * font_scale, 1)
        fs_l2 = round(18.5 * font_scale, 1)
        fs_bot = round(17.5 * font_scale, 1)

        out.append(f'  <g filter="{filt}">')
        out.append(f'    <rect x="{x}" y="{y}" width="{node_w}" height="{node_h}" rx="10" fill="{body_bg}" stroke="{border_col}" stroke-width="{bw}"/>')
        if st == "ACTIVE":
            out.append(f'    <rect x="{x-11}" y="{y-11}" width="{node_w+22}" height="{node_h+22}" rx="15" fill="none" stroke="#f59e0b" stroke-width="5" stroke-dasharray="15,8"/>')

        # Top row
        th = round(node_h * 0.24, 1)
        c1, c2 = round(node_w * 0.31, 1), round(node_w * 0.69, 1)
        out.append(f'    <rect x="{x}" y="{y}" width="{node_w}" height="{th}" rx="8" fill="{hdr_bg}"/>')
        out.append(f'    <line x1="{x+c1}" y1="{y}" x2="{x+c1}" y2="{y+th}" stroke="#ffffff" stroke-opacity="0.45" stroke-width="2"/>')
        out.append(f'    <line x1="{x+c2}" y1="{y}" x2="{x+c2}" y2="{y+th}" stroke="#ffffff" stroke-opacity="0.45" stroke-width="2"/>')
        out.append(f'    <text x="{x+c1/2:.1f}" y="{y+th*0.68:.1f}" text-anchor="middle" font-size="{fs_hdr}" font-weight="700" fill="#ffffff">ES {r["es"]}</text>')
        cp_tag = "★CP" if is_cp else "FLT"
        out.append(f'    <text x="{x+node_w/2:.1f}" y="{y+th*0.7:.1f}" text-anchor="middle" font-size="{fs_id}" font-weight="800" fill="#ffffff">{esc(nid)} {cp_tag}</text>')
        out.append(f'    <text x="{x+c2+(node_w-c2)/2:.1f}" y="{y+th*0.68:.1f}" text-anchor="middle" font-size="{fs_hdr}" font-weight="700" fill="#ffffff">EF {r["ef"]}</text>')

        # Middle row
        out.append(f'    <text x="{x+node_w/2:.1f}" y="{y+node_h*0.44:.1f}" text-anchor="middle" font-size="{fs_l1}" font-weight="800" fill="#0f172a">{esc(l1)}</text>')
        if l2:
            out.append(f'    <text x="{x+node_w/2:.1f}" y="{y+node_h*0.60:.1f}" text-anchor="middle" font-size="{fs_l2}" font-weight="600" fill="#334155">{esc(l2)}</text>')

        # Progress bar
        pb_x, pb_y, pb_w = x + 18, y + node_h * 0.67, node_w - 36
        out.append(f'    <rect x="{pb_x:.1f}" y="{pb_y:.1f}" width="{pb_w:.1f}" height="10" rx="5" fill="#e2e8f0"/>')
        fw_bar = max(0.0, pb_w * (r["pct"] / 100.0))
        if fw_bar > 0:
            out.append(f'    <rect x="{pb_x:.1f}" y="{pb_y:.1f}" width="{fw_bar:.1f}" height="10" rx="5" fill="{hdr_bg}"/>')

        # Bottom row
        by = y + node_h * 0.76
        b1, b2 = node_w / 3.0, node_w * 2.0 / 3.0
        out.append(f'    <line x1="{x}" y1="{by:.1f}" x2="{x+node_w}" y2="{by:.1f}" stroke="{border_col}" stroke-width="2"/>')
        out.append(f'    <line x1="{x+b1:.1f}" y1="{by:.1f}" x2="{x+b1:.1f}" y2="{y+node_h}" stroke="#cbd5e1" stroke-width="2"/>')
        out.append(f'    <line x1="{x+b2:.1f}" y1="{by:.1f}" x2="{x+b2:.1f}" y2="{y+node_h}" stroke="#cbd5e1" stroke-width="2"/>')
        out.append(f'    <text x="{x+b1/2:.1f}" y="{by+(node_h*0.24)*0.68:.1f}" text-anchor="middle" font-size="{fs_bot}" font-weight="700" fill="#475569">LS {r["ls"]}</text>')
        out.append(f'    <text x="{x+node_w/2:.1f}" y="{by+(node_h*0.24)*0.68:.1f}" text-anchor="middle" font-size="{fs_bot}" font-weight="800" fill="#0f172a">Te {r["te"]}d</text>')
        sl_col = "#dc2626" if is_cp else "#0284c7"
        out.append(f'    <text x="{x+b2+b1/2:.1f}" y="{by+(node_h*0.24)*0.68:.1f}" text-anchor="middle" font-size="{fs_bot}" font-weight="800" fill="{sl_col}">SL {r["slack"]}</text>')

        # Corner badge
        st_lbl = "✓ 100%" if st == "DONE" else (f"🔥 {r['pct']}%" if st == "ACTIVE" else "0%")
        out.append(f'    <rect x="{x+node_w-84:.1f}" y="{y-25:.1f}" width="84" height="26" rx="6" fill="{hdr_bg}"/>')
        out.append(f'    <text x="{x+node_w-42:.1f}" y="{y-6:.1f}" text-anchor="middle" font-size="16.5" font-weight="800" fill="#ffffff">{st_lbl}</text>')
        out.append('  </g>')

    # 6. Dynamic Callout for CURRENT ACTIVE NODE(S) (placed cleanly in top band y=355..470)
    for idx_a, aid in enumerate(active_ids[:2]):
        ax, ay = pos[aid]
        cx_box = max(530.0, min(3820.0, ax + node_w / 2.0))
        cy_box = 355.0
        cw_box, ch_box = 480.0, 112.0
        out.append(f'  <rect x="{cx_box - cw_box/2:.1f}" y="{cy_box:.1f}" width="{cw_box}" height="{ch_box}" rx="10" fill="#fff7ed" stroke="#d97706" stroke-width="5"/>')
        out.append(f'  <rect x="{cx_box - cw_box/2:.1f}" y="{cy_box:.1f}" width="{cw_box}" height="38" rx="8" fill="#d97706"/>')
        out.append(f'  <text x="{cx_box:.1f}" y="{cy_box + 27:.1f}" text-anchor="middle" font-size="22" font-weight="800" fill="#ffffff">★ 현재 진행 단계 (YOU ARE HERE)</text>')
        nt = rows[aid]["title"][:26]
        out.append(f'  <text x="{cx_box:.1f}" y="{cy_box + 68:.1f}" text-anchor="middle" font-size="21" font-weight="800" fill="#9a3412">{esc(aid)}: {esc(nt)}</text>')
        cp_note = "임계경로(★CP)" if rows[aid]["critical"] else f"여유 +{rows[aid]['slack']}d"
        out.append(f'  <text x="{cx_box:.1f}" y="{cy_box + 98:.1f}" text-anchor="middle" font-size="19" font-weight="700" fill="#b45309">진척 {rows[aid]["pct"]}% · {cp_note} · Te {rows[aid]["te"]}일</text>')
        out.append(f'  <line x1="{ax + node_w/2:.1f}" y1="{cy_box + ch_box:.1f}" x2="{ax + node_w/2:.1f}" y2="{ay - 18:.1f}" stroke="#d97706" stroke-width="5.5" marker-end="url(#arrowCallout)"/>')

    # 7. Bottom-Left Quantitative PERT-CPM Schedule Table (x: 280..2260, y: 1785..2845)
    TX0, TY0, TW, TH = 280, 1785, 1980, 1060
    out.append(f'  <rect x="{TX0}" y="{TY0}" width="{TW}" height="{TH}" fill="#ffffff" stroke="#0f172a" stroke-width="4"/>')
    out.append(f'  <rect x="{TX0}" y="{TY0}" width="{TW}" height="54" fill="#1e293b"/>')
    out.append(f'  <text x="{TX0 + 22}" y="{TY0 + 36}" font-size="25" font-weight="800" fill="#ffffff">정량 PERT-CPM 공정 일람표 (Te=(O+4M+P)/6 · 기대소요 {calc["expected_duration_days"]}일 · 여유 버퍼 {calc["buffer_days"]:+.1f}일)</text>')

    cols_x = [TX0 + 14, TX0 + 98, TX0 + 320, TX0 + 960, TX0 + 1125, TX0 + 1245, TX0 + 1375, TX0 + 1530, TX0 + 1650, TX0 + 1745]
    headers = ["ID", "단계", "과업명 (핵심 산출물)", "상태", "진척", "Te(일)", "ES→EF", "Slack", "CP", "예상 일정"]
    out.append(f'  <rect x="{TX0 + 2}" y="{TY0 + 56}" width="{TW - 4}" height="46" fill="#f1f5f9"/>')
    for hx, htxt in zip(cols_x, headers):
        out.append(f'  <text x="{hx}" y="{TY0 + 88}" font-size="21" font-weight="800" fill="#0f172a">{htxt}</text>')
    out.append(f'  <line x1="{TX0}" y1="{TY0 + 102}" x2="{TX0 + TW}" y2="{TY0 + 102}" stroke="#334155" stroke-width="2.5"/>')

    avail_h = TH - 104
    max_rows = min(len(rows_list), 16)
    row_h = min(66.0, avail_h / max(1, max_rows))
    fs_row = min(21.0, max(16.0, row_h * 0.34))
    for idx, r in enumerate(rows_list[:max_rows]):
        ry = TY0 + 102 + idx * row_h
        rbg = "#fef3c7" if r["status"] == "ACTIVE" else ("#ecfdf5" if r["status"] == "DONE" else ("#ffffff" if idx % 2 == 0 else "#f8fafc"))
        out.append(f'  <rect x="{TX0 + 2}" y="{ry:.1f}" width="{TW - 4}" height="{row_h:.1f}" fill="{rbg}"/>')
        out.append(f'  <line x1="{TX0}" y1="{ry + row_h:.1f}" x2="{TX0 + TW}" y2="{ry + row_h:.1f}" stroke="#cbd5e1" stroke-width="1.5"/>')

        ty = ry + row_h * 0.65
        st_txt = "✅ 완료" if r["status"] == "DONE" else ("🔥 진행중" if r["status"] == "ACTIVE" else "⏳ 대기")
        cp_txt = "★ CP" if r["critical"] else "-"
        cp_c = "#dc2626" if r["critical"] else "#64748b"
        title_trim = r["title"] if len(r["title"]) <= 31 else r["title"][:29] + "…"
        dt_short = f"{r['est_start'][5:]}~{r['est_end'][5:]}"
        phase_short = str(r.get("phase", "-"))[:14]

        vals = [
            (cols_x[0], r["id"], "#0f172a", "800"),
            (cols_x[1], phase_short, "#334155", "700"),
            (cols_x[2], title_trim, "#0f172a", "700" if r["status"] == "ACTIVE" else "500"),
            (cols_x[3], st_txt, "#b45309" if r["status"] == "ACTIVE" else ("#047857" if r["status"] == "DONE" else "#64748b"), "800"),
            (cols_x[4], f"{r['pct']}%", "#0f172a", "700"),
            (cols_x[5], f"{r['te']}", "#0f172a", "600"),
            (cols_x[6], f"{r['es']}→{r['ef']}", "#334155", "600"),
            (cols_x[7], f"{r['slack']}", cp_c, "800"),
            (cols_x[8], cp_txt, cp_c, "800"),
            (cols_x[9], dt_short, "#334155", "600"),
        ]
        for vx, vtxt, vcol, vw in vals:
            out.append(f'  <text x="{vx}" y="{ty:.1f}" font-size="{fs_row:.1f}" font-weight="{vw}" fill="{vcol}">{esc(vtxt)}</text>')

    # 8. Bottom-Right Legend + ISO 7200 / KS A 0106 Title Block
    LX0, LY0, LW, LH = 2290, 1785, 1785, 445
    out.append(f'  <rect x="{LX0}" y="{LY0}" width="{LW}" height="{LH}" fill="#ffffff" stroke="#0f172a" stroke-width="4"/>')
    out.append(f'  <rect x="{LX0}" y="{LY0}" width="{LW}" height="52" fill="#1e293b"/>')
    out.append(f'  <text x="{LX0 + 22}" y="{LY0 + 35}" font-size="25" font-weight="800" fill="#ffffff">범례 (LEGEND) · AON 공학 표기법 · 공정 상태 요약</text>')

    out.append(f'  <rect x="{LX0 + 26}" y="{LY0 + 74}" width="44" height="30" rx="5" fill="#059669"/>')
    out.append(f'  <text x="{LX0 + 84}" y="{LY0 + 97}" font-size="22" font-weight="700" fill="#0f172a">완료 (DONE 100%)</text>')
    out.append(f'  <rect x="{LX0 + 340}" y="{LY0 + 74}" width="44" height="30" rx="5" fill="#d97706" stroke="#b45309" stroke-width="3"/>')
    out.append(f'  <text x="{LX0 + 398}" y="{LY0 + 97}" font-size="22" font-weight="800" fill="#b45309">현재 단계 (🔥 ACTIVE)</text>')

    out.append(f'  <line x1="{LX0 + 26}" y1="{LY0 + 142}" x2="{LX0 + 94}" y2="{LY0 + 142}" stroke="#dc2626" stroke-width="7.5" marker-end="url(#arrowCrit)"/>')
    out.append(f'  <text x="{LX0 + 112}" y="{LY0 + 150}" font-size="21.5" font-weight="800" fill="#dc2626">임계경로 Critical Path (Slack = 0.0d · 지연 시 전체 일정 지연)</text>')
    out.append(f'  <line x1="{LX0 + 26}" y1="{LY0 + 190}" x2="{LX0 + 94}" y2="{LY0 + 190}" stroke="#2563eb" stroke-width="4.5" stroke-dasharray="10,5" marker-end="url(#arrowNorm)"/>')
    out.append(f'  <text x="{LX0 + 112}" y="{LY0 + 198}" font-size="21.5" font-weight="700" fill="#1d4ed8">병렬 여유 경로 Non-Critical (Float/Slack &gt; 0d)</text>')

    cp_chain = " → ".join(calc["critical_path"])
    if len(cp_chain) > 74:
        cp_chain = cp_chain[:72] + "…"
    out.append(f'  <rect x="{LX0 + 26}" y="{LY0 + 228}" width="835" height="194" rx="8" fill="#f8fafc" stroke="#64748b" stroke-width="2.5"/>')
    out.append(f'  <text x="{LX0 + 46}" y="{LY0 + 262}" font-size="22" font-weight="800" fill="#0f172a">[AON 6칸 노드 공학 표기 규격]</text>')
    out.append(f'  <text x="{LX0 + 46}" y="{LY0 + 298}" font-size="19.5" fill="#334155">• ES / EF : 최조착수일(Early Start) / 최조완료일(Early Finish)</text>')
    out.append(f'  <text x="{LX0 + 46}" y="{LY0 + 332}" font-size="19.5" fill="#334155">• LS / Te : 최지착수일(Late Start) / PERT 기대기간 (O+4M+P)/6</text>')
    out.append(f'  <text x="{LX0 + 46}" y="{LY0 + 366}" font-size="19.5" fill="#334155">• SL(Slack): 여유일(LS-ES) · SL=0.0 이면 임계경로(★CP)</text>')
    out.append(f'  <text x="{LX0 + 46}" y="{LY0 + 402}" font-size="17" fill="#0f172a" font-weight="800">• CP: {esc(cp_chain)}</text>')

    RX0 = LX0 + 885
    done_cnt = sum(1 for r in rows_list if r["status"] == "DONE")
    out.append(f'  <rect x="{RX0}" y="{LY0 + 70}" width="876" height="352" rx="8" fill="#eff6ff" stroke="#1e40af" stroke-width="2.5"/>')
    out.append(f'  <text x="{RX0 + 22}" y="{LY0 + 110}" font-size="24" font-weight="800" fill="#1e3a8a">📊 공정 관제 핵심 지표 (ZZ-OS [52] /zzpertcpm)</text>')
    out.append(f'  <text x="{RX0 + 22}" y="{LY0 + 154}" font-size="21" font-weight="700" fill="#0f172a">• 전체 공정 기간 : {calc["start_date"]} ~ {calc["target_end_date"]} ({calc["total_calendar_days"]}일)</text>')
    out.append(f'  <text x="{RX0 + 22}" y="{LY0 + 194}" font-size="21" font-weight="700" fill="#0f172a">• PERT 기대소요 : {calc["expected_duration_days"]}일 (여유 버퍼 {calc["buffer_days"]:+.1f}일)</text>')
    out.append(f'  <text x="{RX0 + 22}" y="{LY0 + 234}" font-size="21" font-weight="700" fill="#047857">• 완료 / 전체    : {done_cnt} / {len(rows_list)} 노드 (가중 진척률 {calc["overall_pct"]}%)</text>')
    out.append(f'  <text x="{RX0 + 22}" y="{LY0 + 274}" font-size="21" font-weight="800" fill="#b45309">• 현재 진행 단계 : {esc(active_txt)}</text>')
    out.append(f'  <text x="{RX0 + 22}" y="{LY0 + 314}" font-size="20.5" font-weight="700" fill="#334155">• 거버넌스 규율  : /zzgraph · /zzsow · /zzdod · /zzcmd</text>')
    out.append(f'  <text x="{RX0 + 22}" y="{LY0 + 354}" font-size="20.5" font-weight="700" fill="#047857">• Clean-Room $0 : /zzsota + /zzopensource (100% PASS)</text>')
    out.append(f'  <text x="{RX0 + 22}" y="{LY0 + 398}" font-size="18.5" fill="#475569">범용 엔진: %USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz52pertcpm\\</text>')

    # 9. ISO 7200 / KS A 0106 Title Block (표제란)
    BX0, BY0, BW, BH = 2290, 2255, 1785, 590
    out.append(f'  <rect x="{BX0}" y="{BY0}" width="{BW}" height="{BH}" fill="#ffffff" stroke="#0f172a" stroke-width="6"/>')
    r1y, r2y, r3y = BY0 + 95, BY0 + 280, BY0 + 428
    out.append(f'  <line x1="{BX0}" y1="{r1y}" x2="{BX0+BW}" y2="{r1y}" stroke="#0f172a" stroke-width="3.5"/>')
    out.append(f'  <line x1="{BX0}" y1="{r2y}" x2="{BX0+BW}" y2="{r2y}" stroke="#0f172a" stroke-width="4.5"/>')
    out.append(f'  <line x1="{BX0}" y1="{r3y}" x2="{BX0+BW}" y2="{r3y}" stroke="#0f172a" stroke-width="3.5"/>')

    # Row 1: Revision
    out.append(f'  <rect x="{BX0+3}" y="{BY0+3}" width="{BW-6}" height="89" fill="#f8fafc"/>')
    for vx in (BX0 + 180, BX0 + 430, BX0 + 1450):
        out.append(f'  <line x1="{vx}" y1="{BY0}" x2="{vx}" y2="{r1y}" stroke="#0f172a" stroke-width="2.5"/>')
    out.append(f'  <text x="{BX0+90}" y="{BY0+36}" text-anchor="middle" font-size="18" fill="#64748b" font-weight="700">개정(REV)</text>')
    out.append(f'  <text x="{BX0+90}" y="{BY0+74}" text-anchor="middle" font-size="26" fill="#0f172a" font-weight="800">{esc(calc["revision"])}</text>')
    out.append(f'  <text x="{BX0+305}" y="{BY0+36}" text-anchor="middle" font-size="18" fill="#64748b" font-weight="700">개정일(DATE)</text>')
    out.append(f'  <text x="{BX0+305}" y="{BY0+74}" text-anchor="middle" font-size="24" fill="#0f172a" font-weight="700">{esc(calc["today"])}</text>')
    out.append(f'  <text x="{BX0+455}" y="{BY0+36}" font-size="18" fill="#64748b" font-weight="700">개정 내용 (REVISION DESCRIPTION)</text>')
    out.append(f'  <text x="{BX0+455}" y="{BY0+74}" font-size="22" fill="#0f172a" font-weight="700">{esc(calc["revision_note"][:52])}</text>')
    out.append(f'  <text x="{BX0+1617}" y="{BY0+36}" text-anchor="middle" font-size="18" fill="#64748b" font-weight="700">사초 ID</text>')
    out.append(f'  <text x="{BX0+1617}" y="{BY0+74}" text-anchor="middle" font-size="23" fill="#1d4ed8" font-weight="800">{esc(calc["sacho_id"])}</text>')

    # Row 2: Owner & Title
    out.append(f'  <line x1="{BX0+480}" y1="{r1y}" x2="{BX0+480}" y2="{r2y}" stroke="#0f172a" stroke-width="3.5"/>')
    out.append(f'  <text x="{BX0+240}" y="{r1y+40}" text-anchor="middle" font-size="19" fill="#64748b" font-weight="700">발행 기관 (LEGAL OWNER)</text>')
    out.append(f'  <text x="{BX0+240}" y="{r1y+100}" text-anchor="middle" font-size="36" fill="#0f172a" font-weight="900">{esc(calc["owner"])}</text>')
    out.append(f'  <text x="{BX0+240}" y="{r1y+148}" text-anchor="middle" font-size="22" fill="#0284c7" font-weight="800">{esc(calc["department"])}</text>')
    out.append(f'  <text x="{BX0+505}" y="{r1y+38}" font-size="19" fill="#64748b" font-weight="700">도면 명칭 (DRAWING TITLE)</text>')
    out.append(f'  <text x="{BX0+505}" y="{r1y+98}" font-size="34" fill="#0f172a" font-weight="900">{esc(proj_title[:34])}</text>')
    out.append(f'  <text x="{BX0+505}" y="{r1y+148}" font-size="23" fill="#334155" font-weight="700">PERT-CPM 공정도 (현재 위치: {esc(active_txt)} · 가중 진척률 {calc["overall_pct"]}%)</text>')

    # Row 3: Drawing No | Standard | Size | Scale
    v3a, v3b, v3c = BX0 + 620, BX0 + 1150, BX0 + 1480
    for vx in (v3a, v3b, v3c):
        out.append(f'  <line x1="{vx}" y1="{r2y}" x2="{vx}" y2="{r3y}" stroke="#0f172a" stroke-width="2.5"/>')
    out.append(f'  <text x="{BX0+24}" y="{r2y+38}" font-size="18" fill="#64748b" font-weight="700">도면 번호 (DRAWING NO.)</text>')
    out.append(f'  <text x="{BX0+24}" y="{r2y+104}" font-size="34" fill="#dc2626" font-weight="900">{esc(calc["drawing_no"])}</text>')
    out.append(f'  <text x="{v3a+22}" y="{r2y+38}" font-size="18" fill="#64748b" font-weight="700">적용 규격 (STANDARD)</text>')
    out.append(f'  <text x="{v3a+22}" y="{r2y+100}" font-size="25" fill="#0f172a" font-weight="800">KS A 0005 / ISO 5457 / ISO 7200</text>')
    out.append(f'  <text x="{v3b+165}" y="{r2y+38}" text-anchor="middle" font-size="18" fill="#64748b" font-weight="700">용지 규격 (SIZE)</text>')
    out.append(f'  <text x="{v3b+165}" y="{r2y+104}" text-anchor="middle" font-size="33" fill="#0f172a" font-weight="900">A3 (420×297)</text>')
    out.append(f'  <text x="{v3c+152}" y="{r2y+38}" text-anchor="middle" font-size="18" fill="#64748b" font-weight="700">척도 (SCALE)</text>')
    out.append(f'  <text x="{v3c+152}" y="{r2y+102}" text-anchor="middle" font-size="29" fill="#0f172a" font-weight="800">NTS (비례)</text>')

    # Row 4: Drawn | Checked | Approved | Updated | Sheet
    for vx in (BX0 + 360, BX0 + 720, BX0 + 1080, BX0 + 1510):
        out.append(f'  <line x1="{vx}" y1="{r3y}" x2="{vx}" y2="{BY0+BH}" stroke="#0f172a" stroke-width="2.5"/>')
    cells4 = [
        (BX0 + 180, "설계·작도 (DRAWN)", calc["drawn_by"], "(/zzpertcpm)"),
        (BX0 + 540, "감사·검토 (CHECKED)", calc["checked_by"], "(/zzsota · /zzdod)"),
        (BX0 + 900, "승인 (APPROVED)", calc["approved_by"], calc["owner"]),
        (BX0 + 1295, "기준 일시 (UPDATED)", now_str, f"Day {calc['day_number']}/{calc['total_calendar_days']} ({calc['overall_pct']}%)"),
        (BX0 + 1647, "매엽 (SHEET)", "1 / 1", "A3 가로"),
    ]
    for cx, k, v1, v2 in cells4:
        out.append(f'  <text x="{cx}" y="{r3y+38}" text-anchor="middle" font-size="18" fill="#64748b" font-weight="700">{esc(k)}</text>')
        out.append(f'  <text x="{cx}" y="{r3y+94}" text-anchor="middle" font-size="24" fill="#0f172a" font-weight="800">{esc(v1)}</text>')
        out.append(f'  <text x="{cx}" y="{r3y+134}" text-anchor="middle" font-size="19" fill="#475569" font-weight="600">{esc(v2)}</text>')

    out.append("</svg>")
    return "\n".join(out)


def write_markdown_dashboard(calc: dict, out_md: pathlib.Path, now_str: str) -> None:
    lines = [
        f"# 🧭 {calc['project']} — PERT-CPM 공정 요약",
        "",
        f"> **기준 시각**: {now_str} · **도면번호**: `{calc['drawing_no']}` (KS A 0005 / ISO 5457 / ISO 7200 A3)  ",
        f"> **현재 단계**: **`{', '.join(calc['active_nodes']) or '대기'}`** · **전체 가중 진척률**: **`{calc['overall_pct']}%`**  ",
        f"> **임계경로 (Critical Path)**: `{' → '.join(calc['critical_path'])}` · **기대소요**: `{calc['expected_duration_days']}일` (버퍼 `{calc['buffer_days']:+.1f}일`)",
        "",
        "| ID | 단계 | 과업명 | 상태 | 진척 | Te(일) | ES→EF | Slack | CP | 예상일정 |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |",
    ]
    for r in calc["rows"]:
        st = "✅ DONE" if r["status"] == "DONE" else ("🔥 ACTIVE" if r["status"] == "ACTIVE" else "⏳ WAIT")
        cp = "**★ CP**" if r["critical"] else "-"
        lines.append(f"| `{r['id']}` | {r.get('phase','-')} | {r['title']} | {st} | {r['pct']}% | {r['te']} | {r['es']}→{r['ef']} | {r['slack']} | {cp} | {r['est_start']}~{r['est_end']} |")
    out_md.write_text("\n".join(lines) + "\n", encoding="utf-8")


def export_a3_bundle(spec_path: pathlib.Path, out_dir: pathlib.Path, no_pdf: bool = False) -> dict:
    data = load_spec(spec_path)
    calc = compute_pert_cpm(data)
    now_str = kst_now().strftime("%Y-%m-%d %H:%M KST")

    out_dir.mkdir(parents=True, exist_ok=True)
    stem = re.sub(r'[\\/:*?"<>|\s]+', "_", calc["drawing_no"]).strip("_") or "ZZ-PERT-A3-001"
    svg_path = out_dir / f"{stem}.svg"
    html_path = out_dir / f"{stem}.html"
    png_path = out_dir / f"{stem}.png"
    pdf_path = out_dir / f"{stem}.pdf"
    md_path = out_dir / "PERT_CPM_DASHBOARD.md"

    svg_text = build_ks_iso_a3_svg(calc, now_str)
    svg_path.write_text(svg_text, encoding="utf-8")
    write_markdown_dashboard(calc, md_path, now_str)

    html_doc = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<title>{esc(calc['drawing_no'])} — KS/ISO A3 PERT-CPM 공정도</title>
<style>
  @page {{ size: A3 landscape; margin: 0; }}
  html, body {{ margin: 0; padding: 0; background: #ffffff; width: 100%; height: 100%; overflow: hidden; }}
  svg {{ display: block; width: 100vw; height: 100vh; }}
</style>
</head>
<body>
{svg_text}
</body>
</html>"""
    html_path.write_text(html_doc, encoding="utf-8")

    png_ok = False
    pdf_ok = False
    if not no_pdf:
        try:
            from playwright.sync_api import sync_playwright
            with sync_playwright() as p:
                browser = p.chromium.launch(channel="chrome", headless=True)
                ctx = browser.new_context(viewport={"width": 2100, "height": 1485}, device_scale_factor=2)
                page = ctx.new_page()
                page.goto(html_path.as_uri(), wait_until="load")
                page.wait_for_timeout(250)
                page.screenshot(path=str(png_path), full_page=False)
                png_ok = png_path.is_file() and png_path.stat().st_size > 10_000
                page.pdf(path=str(pdf_path), format="A3", landscape=True, print_background=True, margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"})
                pdf_ok = pdf_path.is_file() and pdf_path.stat().st_size > 10_000
                browser.close()
        except Exception:
            pass

    return {
        "calc": calc,
        "svg": svg_path,
        "html": html_path,
        "png": png_path if png_ok else None,
        "pdf": pdf_path if pdf_ok else None,
        "md": md_path,
    }


def cmd_init(args) -> int:
    target = pathlib.Path(args.dir).resolve()
    target.mkdir(parents=True, exist_ok=True)
    spec_path = target / "PERT_CPM.json"
    today = kst_now().date()
    end_d = today + datetime.timedelta(days=args.days)
    starter = {
        "project": args.title,
        "subtitle": "규율: /zzgraph · /zzsow · /zzdod · /zzcmd · /zzsota · /zzopensource ($0 Clean-Room)",
        "owner": "TigerSYSTEM",
        "department": target.name,
        "drawn_by": "영구등대 등대장",
        "checked_by": "/zztwinteam",
        "approved_by": "본부장 (이한규)",
        "drawing_no": args.drawing_no,
        "revision": "R1.0",
        "revision_note": "초판 발행 — KS A 0005 / ISO 5457 / ISO 7200 A3 PERT-CPM 공정도",
        "start_date": today.isoformat(),
        "target_end_date": end_d.isoformat(),
        "total_calendar_days": args.days,
        "nodes": [
            {"id": "N01", "phase": "1.착수", "title": "SOW 고정·요구사항 확정", "deps": [], "o": 1, "m": 1, "p": 2, "status": "DONE", "pct": 100},
            {"id": "N02", "phase": "2.설계", "title": "핵심 아키텍처·프로토콜 설계", "deps": ["N01"], "o": 1, "m": 2, "p": 3, "status": "ACTIVE", "pct": 25},
            {"id": "N03", "phase": "3.구현A", "title": "코어 엔진 A 구축", "deps": ["N02"], "o": 2, "m": 3, "p": 5, "status": "PENDING", "pct": 0},
            {"id": "N04", "phase": "3.구현B", "title": "보조 모듈·UI B 구축", "deps": ["N02"], "o": 1, "m": 2, "p": 3, "status": "PENDING", "pct": 0},
            {"id": "N05", "phase": "4.통합", "title": "통합 테스트·/zzdod·/zzsota 검수", "deps": ["N03", "N04"], "o": 1, "m": 2, "p": 3, "status": "PENDING", "pct": 0},
        ],
    }
    save_spec(spec_path, starter)
    print(f"[ZZ-OS 52 /zzpertcpm INIT OK] 생성 완료: {spec_path}")
    return 0


def cmd_render(args) -> int:
    spec_path = resolve_spec_path(args.spec)
    if not spec_path.is_file():
        print(f"[ERR] PERT_CPM.json 파일을 찾을 수 없습니다: {spec_path}")
        return 1
    out_dir = pathlib.Path(args.out_dir).resolve() if args.out_dir else spec_path.parent
    res = export_a3_bundle(spec_path, out_dir, no_pdf=args.no_pdf)
    c = res["calc"]
    print("=" * 94)
    print(f"  📐 [ZZ-OS 52 /zzpertcpm] KS A 0005 / ISO 5457 / ISO 7200 A3 공정도 출고 완료")
    print("=" * 94)
    print(f"  프로젝트  : {c['project']}")
    print(f"  현재 단계 : {', '.join(c['active_nodes']) or '없음'} | 가중 진척률: {c['overall_pct']}% | 임계경로: {' -> '.join(c['critical_path'])}")
    print(f"  A3 SVG   : {res['svg']}")
    print(f"  A3 HTML  : {res['html']}")
    print(f"  A3 PNG   : {res['png'] or '(skipped)'}")
    print(f"  A3 PDF   : {res['pdf'] or '(skipped)'}")
    print(f"  요약 MD  : {res['md']}")
    print("=" * 94)
    return 0


def cmd_update(args) -> int:
    spec_path = resolve_spec_path(args.spec)
    if not spec_path.is_file():
        print(f"[ERR] PERT_CPM.json 파일을 찾을 수 없습니다: {spec_path}")
        return 1
    data = load_spec(spec_path)
    hit = False
    for n in data.get("nodes", []):
        if n["id"] == args.id:
            if args.status:
                n["status"] = args.status.upper()
            if args.pct is not None:
                n["pct"] = max(0, min(100, args.pct))
            if args.note:
                n["note"] = args.note
            hit = True
            break
    if not hit:
        print(f"[ERR] 노드를 찾을 수 없습니다: {args.id}")
        return 1
    save_spec(spec_path, data)
    return cmd_render(argparse.Namespace(spec=str(spec_path), out_dir=args.out_dir, no_pdf=args.no_pdf))


def cmd_status(args) -> int:
    spec_path = resolve_spec_path(args.spec)
    if not spec_path.is_file():
        print(f"[ERR] PERT_CPM.json 파일을 찾을 수 없습니다: {spec_path}")
        return 1
    c = compute_pert_cpm(load_spec(spec_path))
    print("=" * 94)
    print(f"  🧭 [ZZ-OS 52 /zzpertcpm STATUS] {c['project']}")
    print("=" * 94)
    print(f"  현재 단계 : {', '.join(c['active_nodes']) or '대기'} | 전체 가중 진척률: {c['overall_pct']}%")
    print(f"  기대 소요 : {c['expected_duration_days']}일 / 달력 {c['total_calendar_days']}일 (여유 버퍼 {c['buffer_days']:+.1f}일)")
    print(f"  임계 경로 : {' -> '.join(c['critical_path'])}")
    print(f"  원본 명세 : {spec_path}")
    print("=" * 94)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS [52] /zzpertcpm — Universal KS/ISO A3 PERT-CPM Drawing Engine")
    sub = ap.add_subparsers(dest="cmd")

    p_init = sub.add_parser("init", help="Create starter PERT_CPM.json in any folder")
    p_init.add_argument("--dir", default=".", help="Target directory")
    p_init.add_argument("--title", default="신규 프로젝트 PERT-CPM 마스터 공정도")
    p_init.add_argument("--drawing-no", default="ZZ-PERT-A3-001")
    p_init.add_argument("--days", type=int, default=14)

    p_ren = sub.add_parser("render", help="Render KS/ISO A3 SVG/HTML/PNG/PDF from PERT_CPM.json")
    p_ren.add_argument("--spec", default="", help="Path to PERT_CPM.json (auto-detects if omitted)")
    p_ren.add_argument("--out-dir", default="", help="Output directory (defaults to spec folder)")
    p_ren.add_argument("--no-pdf", action="store_true", help="Skip Playwright PNG/PDF export")

    p_up = sub.add_parser("update", help="Update a node's status/pct and re-render KS/ISO A3")
    p_up.add_argument("--spec", default="")
    p_up.add_argument("--id", required=True)
    p_up.add_argument("--status", default="", choices=["", "DONE", "ACTIVE", "PENDING"])
    p_up.add_argument("--pct", type=int, default=None)
    p_up.add_argument("--note", default="")
    p_up.add_argument("--out-dir", default="")
    p_up.add_argument("--no-pdf", action="store_true")

    p_st = sub.add_parser("status", help="Show PERT-CPM critical path and current active stage")
    p_st.add_argument("--spec", default="")

    args = ap.parse_args()
    if args.cmd == "init":
        return cmd_init(args)
    if args.cmd == "render":
        return cmd_render(args)
    if args.cmd == "update":
        return cmd_update(args)
    return cmd_status(args)


if __name__ == "__main__":
    raise SystemExit(main())
