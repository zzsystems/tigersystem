# -*- coding: utf-8 -*-
"""
[0023] E2P (Event-to-PPT) 마스터 빌더 엔진 — 40장 모던 벡터 PPTX · PDF · 1920x1080 PNG
- 300DPI matplotlib 벡터급 차트 자동 생성 (Malgun Gothic 표준 화살표 '→' 강제)
- 9종 전용 레이아웃 템플릿 (하단 동영상 자막 Safe Zone y <= 6.45" 엄격 준수)
- PIL.Image 비율 계산 기반 차트 카드 정중앙 자동 피팅
- Microsoft PowerPoint COM 네이티브 PDF + PyMuPDF 1920x1080 PNG 내보내기

재활용 사용법:
  python e2p_ppt_engine.py --data-dir "<slides_part1/2 폴더>" --out-dir "<result 폴더>" --work-dir "<중간작업 폴더>" --prefix "[002]_행사명"
"""
import argparse, os, sys, math, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

FONT_MAIN = "Malgun Gothic"
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False

C_FOREST   = RGBColor(0x14, 0x3D, 0x2B)
C_EMERALD  = RGBColor(0x2E, 0x7D, 0x5B)
C_TIMBER   = RGBColor(0x8B, 0x5A, 0x2B)
C_GOLD     = RGBColor(0xC4, 0x8A, 0x47)
C_EMBER    = RGBColor(0xC8, 0x4B, 0x31)
C_NAVY     = RGBColor(0x1E, 0x3A, 0x5F)
C_BG       = RGBColor(0xF7, 0xF6, 0xF2)
C_WHITE    = RGBColor(0xFF, 0xFF, 0xFF)
C_BORDER   = RGBColor(0xDD, 0xDA, 0xD0)
C_INK      = RGBColor(0x1C, 0x23, 0x20)
C_MUTED    = RGBColor(0x5A, 0x65, 0x60)
C_SOFT_GRN = RGBColor(0xEA, 0xF2, 0xEE)
C_SOFT_GLD = RGBColor(0xFA, 0xF3, 0xE8)

SEC_COLORS = {0: C_FOREST, 1: C_FOREST, 2: C_EMBER, 3: C_NAVY, 4: C_EMERALD, 5: C_TIMBER}

def hex_to_rgb(h):
    h = h.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

def set_slide_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, x, y, w, h, fill_color, border_color=None, border_pt=1.0, rounded=False):
    st = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(st, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded:
        shp.adjustments[0] = 0.06
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill_color
    if border_color:
        shp.line.color.rgb = border_color
        shp.line.width = Pt(border_pt)
    else:
        shp.line.fill.background()
    return shp

def add_textbox(slide, x, y, w, h, text, size=14, bold=False, color=C_INK,
                align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, line_spacing=1.22):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.05)
    tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    for idx, ln in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line_spacing
        p.space_after = Pt(4)
        run = p.add_run()
        run.text = ln
        run.font.name = FONT_MAIN
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
    return tb

def add_header_footer(slide, data, total_slides, footer_left_prefix, footer_right_tag):
    sec_col = SEC_COLORS.get(data["section_id"], C_FOREST)
    add_rect(slide, 0, 0, 13.333, 0.08, sec_col)
    badge = add_rect(slide, 0.55, 0.24, 2.65, 0.30, sec_col, rounded=True)
    badge.adjustments[0] = 0.25
    add_textbox(slide, 0.60, 0.24, 2.55, 0.30, data["section"],
                size=10.5, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    if data.get("kicker"):
        add_textbox(slide, 3.35, 0.25, 7.6, 0.28, data["kicker"],
                    size=10.5, bold=True, color=C_TIMBER, valign=MSO_ANCHOR.MIDDLE)
    add_textbox(slide, 11.75, 0.22, 1.05, 0.32, f"{data['num']:02d} / {total_slides:02d}",
                size=12, bold=True, color=C_MUTED, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)
    t_size = 22 if len(data["title"]) <= 34 else (20 if len(data["title"]) <= 44 else 18.5)
    add_textbox(slide, 0.55, 0.60, 12.23, 0.52, data["title"],
                size=t_size, bold=True, color=C_INK, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.1)
    add_rect(slide, 0.55, 1.15, 12.23, 0.025, C_BORDER)
    add_rect(slide, 0.55, 1.15, 2.20, 0.035, C_GOLD)
    # Safe Zone Footer (y = 7.00 ~ 7.36)
    add_rect(slide, 0.55, 7.00, 12.23, 0.012, C_BORDER)
    add_textbox(slide, 0.55, 7.04, 8.8, 0.32, f"{footer_left_prefix}  |  출처: {data['source']}",
                size=9.5, color=C_MUTED, valign=MSO_ANCHOR.MIDDLE)
    add_textbox(slide, 9.6, 7.04, 3.18, 0.32, footer_right_tag,
                size=9.5, bold=True, color=sec_col, align=PP_ALIGN.RIGHT, valign=MSO_ANCHOR.MIDDLE)

def render_slide(slide, d, ctx):
    layout = d["layout"]
    total = ctx["total"]
    fl, fr = ctx["footer_left"], ctx["footer_right"]
    chart_dir = ctx["chart_dir"]

    if layout == "cover":
        set_slide_bg(slide, C_FOREST)
        add_rect(slide, 9.45, 0, 3.883, 7.5, RGBColor(0x0E, 0x2C, 0x1F))
        add_rect(slide, 9.45, 0, 0.10, 7.5, C_GOLD)
        b = add_rect(slide, 0.80, 0.85, 4.4, 0.42, C_GOLD, rounded=True)
        b.adjustments[0] = 0.2
        add_textbox(slide, 0.85, 0.85, 4.3, 0.42, d.get("badge", "EVENT EXECUTIVE EDITION"),
                    size=11.5, bold=True, color=C_FOREST, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(slide, 0.80, 1.55, 8.3, 1.95, d["title"], size=38, bold=True, color=C_WHITE, line_spacing=1.2)
        add_rect(slide, 0.80, 3.60, 2.8, 0.06, C_GOLD)
        add_textbox(slide, 0.80, 3.85, 8.2, 0.85, d["subtitle"], size=17, color=RGBColor(0xD8, 0xE6, 0xDE), line_spacing=1.35)
        add_rect(slide, 0.80, 4.88, 8.2, 1.50, RGBColor(0x1B, 0x4B, 0x36), border_color=C_EMERALD, border_pt=1.0, rounded=True)
        add_textbox(slide, 1.00, 4.98, 7.85, 1.32, "\n".join("▸  " + m for m in d["meta"]),
                    size=12.5, color=C_WHITE, line_spacing=1.38)
        pillars = d.get("pillars") or [
            ("01", "핵심 집중축 1", "주요 정책·자원 전략", "#2E7D5B"),
            ("02", "핵심 집중축 2", "현장 사례·경제효과", "#C84B31"),
            ("03", "핵심 집중축 3", "기술·제도 혁신과제", "#1E3A5F"),
        ]
        for i, (num, ttl, desc, col_h) in enumerate(pillars):
            col = hex_to_rgb(col_h) if isinstance(col_h, str) else col_h
            cy = 1.05 + i * 1.85
            add_rect(slide, 9.85, cy, 3.05, 1.55, C_WHITE, rounded=True)
            add_rect(slide, 9.85, cy, 0.14, 1.55, col)
            add_textbox(slide, 10.12, cy + 0.12, 2.65, 0.30, f"FOCUS {num}", size=10, bold=True, color=col)
            add_textbox(slide, 10.12, cy + 0.40, 2.65, 0.36, ttl, size=14.5, bold=True, color=C_INK)
            add_textbox(slide, 10.12, cy + 0.80, 2.65, 0.65, desc, size=11, color=C_MUTED, line_spacing=1.25)

    elif layout == "divider":
        col = hex_to_rgb(d.get("theme_color", "#143D2B"))
        set_slide_bg(slide, col)
        add_rect(slide, 0, 0, 0.28, 7.5, C_GOLD)
        add_textbox(slide, 0.95, 1.05, 10.5, 0.40, d["part_label"], size=13, bold=True, color=C_GOLD)
        add_textbox(slide, 0.95, 1.60, 11.4, 2.00, d["title"], size=42, bold=True, color=C_WHITE, line_spacing=1.18)
        add_rect(slide, 0.95, 3.80, 3.2, 0.06, C_GOLD)
        add_textbox(slide, 0.95, 4.08, 11.2, 0.72, d["subtitle"], size=17, color=RGBColor(0xE8, 0xEE, 0xEA))
        add_rect(slide, 0.95, 5.02, 11.4, 1.25, C_WHITE, rounded=True)
        add_rect(slide, 0.95, 5.02, 0.15, 1.25, C_GOLD)
        add_textbox(slide, 1.25, 5.14, 10.9, 1.02, "\n".join("●  " + s for s in d["speakers_info"]),
                    size=13.5, bold=True, color=C_INK, line_spacing=1.45, valign=MSO_ANCHOR.MIDDLE)
        add_textbox(slide, 11.5, 0.35, 1.3, 0.35, f"{d['num']:02d} / {total:02d}", size=12, bold=True,
                    color=RGBColor(0xCC, 0xD6, 0xD0), align=PP_ALIGN.RIGHT)

    elif layout == "kpi_grid":
        set_slide_bg(slide, C_BG)
        add_header_footer(slide, d, total, fl, fr)
        cw, gap = 2.86, 0.26
        for i, (val, ttl, desc, hex_c) in enumerate(d["kpis"]):
            cx, cy, ch = 0.55 + i * (cw + gap), 1.42, 3.55
            col = hex_to_rgb(hex_c)
            add_rect(slide, cx, cy, cw, ch, C_WHITE, border_color=C_BORDER, border_pt=1.0, rounded=True)
            add_rect(slide, cx, cy, cw, 0.14, col)
            add_textbox(slide, cx + 0.15, cy + 0.42, cw - 0.30, 0.92, val, size=30, bold=True, color=col, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
            add_rect(slide, cx + 0.55, cy + 1.44, cw - 1.10, 0.025, C_BORDER)
            add_textbox(slide, cx + 0.15, cy + 1.60, cw - 0.30, 0.52, ttl, size=14.5, bold=True, color=C_INK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
            add_textbox(slide, cx + 0.18, cy + 2.20, cw - 0.36, 1.20, desc, size=12, color=C_MUTED, align=PP_ALIGN.CENTER, line_spacing=1.3)
        add_rect(slide, 0.55, 5.22, 12.23, 1.15, C_FOREST, rounded=True)
        add_rect(slide, 0.55, 5.22, 0.16, 1.15, C_GOLD)
        add_textbox(slide, 0.88, 5.30, 11.7, 1.00, d["banner"], size=13.5, bold=True, color=C_WHITE, valign=MSO_ANCHOR.MIDDLE, line_spacing=1.35)

    elif layout == "chart_split":
        set_slide_bg(slide, C_BG)
        add_header_footer(slide, d, total, fl, fr)
        add_rect(slide, 0.55, 1.35, 5.85, 5.05, C_WHITE, border_color=C_BORDER, border_pt=1.0, rounded=True)
        ch_path = chart_dir / f"{d['chart']}.png"
        if ch_path.exists():
            with Image.open(ch_path) as im:
                iw, ih = im.size
            ratio = min(5.45 / iw, 4.65 / ih)
            pw, ph = iw * ratio, ih * ratio
            slide.shapes.add_picture(str(ch_path), Inches(0.55 + (5.85 - pw)/2), Inches(1.35 + (5.05 - ph)/2), width=Inches(pw), height=Inches(ph))
        pts = d["points"]
        gap = 0.15
        ch = (5.05 - gap * (len(pts) - 1)) / len(pts)
        sec_col = SEC_COLORS.get(d["section_id"], C_FOREST)
        for i, (head, body) in enumerate(pts):
            cy = 1.35 + i * (ch + gap)
            add_rect(slide, 6.62, cy, 6.16, ch, C_WHITE, border_color=C_BORDER, border_pt=1.0, rounded=True)
            add_rect(slide, 6.62, cy, 0.10, ch, sec_col if i % 2 == 0 else C_GOLD)
            add_textbox(slide, 6.84, cy + 0.08, 5.82, 0.36, head, size=13, bold=True, color=sec_col)
            add_textbox(slide, 6.84, cy + 0.42, 5.82, ch - 0.48, body, size=11.5, color=C_INK, line_spacing=1.22)

    elif layout == "two_col_vs":
        set_slide_bg(slide, C_BG)
        add_header_footer(slide, d, total, fl, fr)
        for cx, ttl, col, items in [
            (0.55, d["left_title"], hex_to_rgb(d["left_color"]), d["left_items"]),
            (6.82, d["right_title"], hex_to_rgb(d["right_color"]), d["right_items"]),
        ]:
            w = 5.96
            add_rect(slide, cx, 1.35, w, 5.05, C_WHITE, border_color=C_BORDER, border_pt=1.0, rounded=True)
            add_rect(slide, cx, 1.35, w, 0.56, col)
            add_textbox(slide, cx + 0.20, 1.38, w - 0.40, 0.50, ttl, size=14.5, bold=True, color=C_WHITE, valign=MSO_ANCHOR.MIDDLE)
            item_h = 4.25 / len(items)
            for idx, it in enumerate(items):
                iy = 2.04 + idx * item_h
                dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx + 0.22), Inches(iy + 0.08), Inches(0.28), Inches(0.28))
                dot.fill.solid(); dot.fill.fore_color.rgb = col; dot.line.fill.background()
                add_textbox(slide, cx + 0.22, iy + 0.07, 0.28, 0.28, str(idx + 1), size=10, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
                add_textbox(slide, cx + 0.60, iy + 0.02, w - 0.80, item_h - 0.06, it, size=12.2 if len(items) <= 3 else 11.4, color=C_INK, line_spacing=1.24)
                if idx < len(items) - 1:
                    add_rect(slide, cx + 0.25, iy + item_h - 0.06, w - 0.50, 0.01, C_BORDER)

    elif layout == "cards_4":
        set_slide_bg(slide, C_BG)
        add_header_footer(slide, d, total, fl, fr)
        cw, gap = 2.88, 0.236
        for i, (tag, ttl, sub, desc, hex_c) in enumerate(d["cards"]):
            cx, cy, ch, col = 0.55 + i * (cw + gap), 1.38, 4.18, hex_to_rgb(hex_c)
            add_rect(slide, cx, cy, cw, ch, C_WHITE, border_color=C_BORDER, border_pt=1.0, rounded=True)
            add_rect(slide, cx, cy, cw, 0.44, col)
            add_textbox(slide, cx + 0.14, cy + 0.04, cw - 0.28, 0.36, tag, size=11.5, bold=True, color=C_WHITE, valign=MSO_ANCHOR.MIDDLE)
            add_textbox(slide, cx + 0.16, cy + 0.56, cw - 0.32, 0.60, ttl, size=14.5, bold=True, color=C_INK, line_spacing=1.15)
            add_rect(slide, cx + 0.16, cy + 1.22, cw - 0.32, 0.34, C_SOFT_GLD, rounded=True)
            add_textbox(slide, cx + 0.20, cy + 1.22, cw - 0.40, 0.34, sub, size=10.5, bold=True, color=col, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
            add_textbox(slide, cx + 0.16, cy + 1.68, cw - 0.32, 2.38, desc, size=11.6, color=C_INK, line_spacing=1.30)
        if d.get("footer_note"):
            add_rect(slide, 0.55, 5.72, 12.23, 0.68, C_SOFT_GRN, border_color=C_EMERALD, border_pt=1.0, rounded=True)
            add_textbox(slide, 0.75, 5.76, 11.83, 0.60, "▸  " + d["footer_note"], size=11.8, bold=True, color=C_FOREST, valign=MSO_ANCHOR.MIDDLE)

    elif layout == "cards_3":
        set_slide_bg(slide, C_BG)
        add_header_footer(slide, d, total, fl, fr)
        cw, gap = 3.88, 0.295
        for i, (tag, ttl, desc, hex_c) in enumerate(d["cards"]):
            cx, cy, ch, col = 0.55 + i * (cw + gap), 1.38, 4.18, hex_to_rgb(hex_c)
            add_rect(slide, cx, cy, cw, ch, C_WHITE, border_color=C_BORDER, border_pt=1.0, rounded=True)
            add_rect(slide, cx, cy, cw, 0.50, col)
            add_textbox(slide, cx + 0.18, cy + 0.05, cw - 0.36, 0.40, tag, size=13, bold=True, color=C_WHITE, valign=MSO_ANCHOR.MIDDLE)
            add_textbox(slide, cx + 0.18, cy + 0.64, cw - 0.36, 0.55, ttl, size=15, bold=True, color=col, line_spacing=1.18)
            add_rect(slide, cx + 0.18, cy + 1.24, cw - 0.36, 0.02, C_BORDER)
            add_textbox(slide, cx + 0.18, cy + 1.38, cw - 0.36, 2.65, desc, size=12.2, color=C_INK, line_spacing=1.34)
        if d.get("footer_note"):
            add_rect(slide, 0.55, 5.72, 12.23, 0.68, C_SOFT_GRN, border_color=C_EMERALD, border_pt=1.0, rounded=True)
            add_textbox(slide, 0.75, 5.76, 11.83, 0.60, "▸  " + d["footer_note"], size=12, bold=True, color=C_FOREST, valign=MSO_ANCHOR.MIDDLE)

    elif layout == "process_flow":
        set_slide_bg(slide, C_BG)
        add_header_footer(slide, d, total, fl, fr)
        steps = d["steps"]
        sec_col = SEC_COLORS.get(d["section_id"], C_FOREST)
        step_cols = [C_FOREST, C_EMERALD, C_TIMBER, C_NAVY]
        cw, gap = 2.82, 0.315
        for i, (st_lbl, ttl, desc) in enumerate(steps):
            cx, cy, ch, col = 0.55 + i * (cw + gap), 1.48, 2.82, step_cols[i % 4]
            add_rect(slide, cx, cy, cw, ch, C_WHITE, border_color=col, border_pt=1.4, rounded=True)
            add_rect(slide, cx, cy, cw, 0.48, col)
            add_textbox(slide, cx + 0.12, cy + 0.04, cw - 0.24, 0.40, st_lbl, size=12, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
            add_textbox(slide, cx + 0.14, cy + 0.62, cw - 0.28, 0.58, ttl, size=14.5, bold=True, color=C_INK, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
            add_textbox(slide, cx + 0.16, cy + 1.28, cw - 0.32, 1.42, desc, size=12, color=C_MUTED, align=PP_ALIGN.CENTER, line_spacing=1.32)
            if i < len(steps) - 1:
                arr = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(cx + cw + 0.06), Inches(cy + 1.24), Inches(0.20), Inches(0.32))
                arr.fill.solid(); arr.fill.fore_color.rgb = C_GOLD; arr.line.fill.background()
        add_rect(slide, 0.55, 4.55, 12.23, 1.85, C_WHITE, border_color=sec_col, border_pt=1.5, rounded=True)
        add_rect(slide, 0.55, 4.55, 0.16, 1.85, sec_col)
        add_textbox(slide, 0.88, 4.66, 11.7, 0.42, d["bottom_box_title"], size=14, bold=True, color=sec_col)
        add_textbox(slide, 0.88, 5.10, 11.7, 1.20, d["bottom_box_text"], size=12.2, color=C_INK, line_spacing=1.35)

    elif layout == "table_insight":
        set_slide_bg(slide, C_BG)
        add_header_footer(slide, d, total, fl, fr)
        headers, rows = d["headers"], d["rows"]
        sec_col = SEC_COLORS.get(d["section_id"], C_FOREST)
        tbl = slide.shapes.add_table(len(rows) + 1, len(headers), Inches(0.55), Inches(1.38), Inches(12.23), Inches(4.18)).table
        col_ratios = [0.18, 0.27, 0.34, 0.21] if len(headers) == 4 else [1.0 / len(headers)] * len(headers)
        for ci, r in enumerate(col_ratios):
            tbl.columns[ci].width = Inches(12.23 * r)
        for ci, htxt in enumerate(headers):
            cell = tbl.cell(0, ci)
            cell.fill.solid(); cell.fill.fore_color.rgb = sec_col; cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            p = cell.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
            run = p.add_run(); run.text = htxt; run.font.name = FONT_MAIN; run.font.size = Pt(12); run.font.bold = True; run.font.color.rgb = C_WHITE
        fsize = 11.0 if len(rows) <= 5 else 10.2
        for ri, rdata in enumerate(rows):
            bg_c = C_WHITE if ri % 2 == 0 else RGBColor(0xF1, 0xF3, 0xF0)
            for ci, val in enumerate(rdata):
                cell = tbl.cell(ri + 1, ci)
                cell.fill.solid(); cell.fill.fore_color.rgb = bg_c; cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                p = cell.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER if ci == 0 else PP_ALIGN.LEFT; p.line_spacing = 1.15
                run = p.add_run(); run.text = val; run.font.name = FONT_MAIN; run.font.size = Pt(fsize); run.font.bold = (ci == 0); run.font.color.rgb = sec_col if ci == 0 else C_INK
        add_rect(slide, 0.55, 5.72, 12.23, 0.68, C_SOFT_GLD, border_color=C_GOLD, border_pt=1.2, rounded=True)
        add_textbox(slide, 0.75, 5.76, 11.83, 0.60, "★  " + d["insight"], size=12, bold=True, color=C_TIMBER, valign=MSO_ANCHOR.MIDDLE)

    elif layout == "checklist_action":
        set_slide_bg(slide, C_BG)
        add_header_footer(slide, d, total, fl, fr)
        actions = d["actions"]
        gap = 0.14
        rh = (5.04 - gap * (len(actions) - 1)) / len(actions)
        cols = [C_FOREST, C_EMERALD, C_EMBER, C_NAVY, C_TIMBER]
        for i, (code, ttl, desc) in enumerate(actions):
            cy, col = 1.36 + i * (rh + gap), cols[i % 5]
            add_rect(slide, 0.55, cy, 12.23, rh, C_WHITE, border_color=C_BORDER, border_pt=1.0, rounded=True)
            add_rect(slide, 0.55, cy, 1.55, rh, col)
            add_textbox(slide, 0.60, cy, 1.45, rh, code, size=12.5, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
            add_textbox(slide, 2.28, cy + 0.06, 10.35, 0.34, ttl, size=13.5, bold=True, color=col)
            add_textbox(slide, 2.28, cy + 0.40, 10.35, rh - 0.44, desc, size=11.5, color=C_INK, line_spacing=1.2)

def run_e2p(data_dir: pathlib.Path, out_dir: pathlib.Path, work_dir: pathlib.Path,
            pptx_name: str, pdf_name: str, footer_left: str, footer_right: str):
    sys.path.insert(0, str(data_dir))
    from slides_part1 import SLIDES_PART1
    from slides_part2 import SLIDES_PART2
    all_slides = SLIDES_PART1 + SLIDES_PART2
    chart_dir = work_dir / "charts"
    png_dir = work_dir / "slide_pngs"
    chart_dir.mkdir(parents=True, exist_ok=True)
    png_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)

    # Optional chart generator module in data_dir
    if (data_dir / "charts_gen.py").exists():
        import charts_gen
        charts_gen.generate_all_charts(chart_dir)

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    ctx = {"total": len(all_slides), "footer_left": footer_left, "footer_right": footer_right, "chart_dir": chart_dir}
    for d in all_slides:
        slide = prs.slides.add_slide(blank)
        render_slide(slide, d, ctx)
        slide.notes_slide.notes_text_frame.text = (
            f"[{d['section']} | 화자: {'남성 전문가' if d['speaker']=='M' else '여성 아나운서'} | 출처: {d['source']}]\n\n{d['narration']}"
        )

    pptx_path = out_dir / pptx_name
    pdf_path = out_dir / pdf_name
    prs.save(str(pptx_path))
    import win32com.client, fitz
    ppt_app = win32com.client.Dispatch("PowerPoint.Application")
    pres = ppt_app.Presentations.Open(str(pptx_path), ReadOnly=True, Untitled=False, WithWindow=False)
    try:
        pres.SaveAs(str(pdf_path), 32)
    finally:
        pres.Close()
        ppt_app.Quit()
    doc = fitz.open(str(pdf_path))
    for i, page in enumerate(doc):
        pix = page.get_pixmap(matrix=fitz.Matrix(1920.0 / page.rect.width, 1080.0 / page.rect.height), alpha=False)
        pix.save(str(png_dir / f"slide_{i+1:02d}.png"))
    doc.close()
    print(f"[E2P OK] PPTX={pptx_path}, PDF={pdf_path}, PNGs={len(all_slides)}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--work-dir", required=True)
    ap.add_argument("--pptx-name", default="[002]_E2P_40장_상세교육자료집.pptx")
    ap.add_argument("--pdf-name", default="[003]_E2P_40장_상세교육자료집.pdf")
    ap.add_argument("--footer-left", default="정부·기관 이벤트 핵심 요약")
    ap.add_argument("--footer-right", default="상세 교육자료집")
    args = ap.parse_args()
    run_e2p(pathlib.Path(args.data_dir), pathlib.Path(args.out_dir), pathlib.Path(args.work_dir),
            args.pptx_name, args.pdf_name, args.footer_left, args.footer_right)
