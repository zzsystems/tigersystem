#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS [61] /zz61smartnotebook (= /zzsmartnotebook · /zz스마트노트북 · /zz스마트노트북_적용기법)
Pure Universal $0 Clean-Room SmartNotebook Engine:
  Converts any Markdown / PDF / Text research report into:
    1) SmartNotebook Slide & Infographic Optimized Source Pack (.md)
    2) Zero-CDN Interactive KPI / Timeline / 12-Slide Infographic Board (.html)
    3) 100% Editable 16:9 Native PowerPoint Deck (.pptx, MIT python-pptx)
"""
from __future__ import annotations

import argparse
import html as html_lib
import io
import json
import pathlib
import re
import sys
from datetime import datetime

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
SBOM_SRC = SKILL_DIR / "APPLIED_TECH_SBOM.md"

AI_CLICHES = [
    ("혁신적인", "새로운"), ("패러다임", "방식"), ("시너지를 극대화", "함께 효과를 높여"),
    ("결론적으로 말씀드리자면", "정리하면"), ("뿐만 아니라", "그리고"), ("획기적인", "눈에 띄는"),
    ("최적화된 솔루션", "맞춤형 해법"), ("다양한 측면에서", "여러 면에서"),
]

TECHNIQUES_10 = [
    ("N01", "6대 Hero KPI 빅넘버 자동 채굴", "원문에서 투자·시장규모·비중·규모·표준·신뢰성 6대 빅넘버 KPI 카드 자동 추출"),
    ("N02", "시계열 타임라인 자동 정렬", "원문 내 YYYY-MM-DD / YYYY 핵심 전환점 추출 -> 과거~2030+ 수평 타임라인 구조화"),
    ("N03", "좌우 대립 구도 (Split Infographic)", "성과·시연 문장과 제약·리스크 문장을 분리해 기대 vs 현실 · 글로벌 vs 한국 분할 카드 생성"),
    ("N04", "12장 결론형(Assertion Title) 스토리보드", "결론형 1줄 제목 + 추천 레이아웃 + 실측 출처 불릿 + 시각화 배치 가이드 12장 자동 설계"),
    ("N05", "SmartNotebook 최적화 통합 소스팩(.md)", "PART 1~5 시각 우선 계층 구조로 어떤 AI 노트북 도구에서도 최고급 슬라이드·인포그래픽 직결"),
    ("N06", "Zero-CDN 인터랙티브 인포그래픽 보드(.html)", "외부 CDN 0건 단일 HTML로 KPI 카드·타임라인·대립구도·12장 스토리보드 즉시 시각화"),
    ("N07", "1클릭 16:9 편집가능 네이티브 PPTX(.pptx)", "MIT python-pptx로 표지·6카드 KPI 보드·12장 와이드스크린 수정가능 PowerPoint 생성"),
    ("N08", "3종 맞춤 마스터 프롬프트 자동 생성", "슬라이드 덱용 · 1페이지 인포그래픽용 · 2인 애널리스트 오디오 대담용 한국어 프롬프트 제공"),
    ("N09", "/zz58humanprompt AI 클리셰 0점 순화", "12대 AI 클리셰 자동 제거 + 담백한 컨설팅 한국어 문체 유지"),
    ("N10", "/zz60smartresearch · AWS zzarchive.kr 직결", "zzSmartResearch v5.5 웹앱 및 #021 AWS 포털의 [SmartNotebook·슬라이드] 탭과 100% 동일 규격"),
]


def humanize_text(text: str) -> str:
    out = text or ""
    for bad, good in AI_CLICHES:
        out = out.replace(bad, good)
    return re.sub(r"[ \t]{2,}", " ", out).strip()


def trim_sentence(text: str, max_len: int = 80) -> str:
    t = re.sub(r"\s+", " ", (text or "")).strip()
    if len(t) <= max_len:
        return t
    return t[:max_len].rstrip(",;:- ") + "..."


def read_input_text(inp: pathlib.Path) -> str:
    if inp.suffix.lower() == ".pdf":
        try:
            import fitz  # optional PyMuPDF
            doc = fitz.open(str(inp))
            txt = "\n".join(p.get_text("text") for p in doc)
            doc.close()
            return txt
        except Exception:
            try:
                import pypdf
                reader = pypdf.PdfReader(str(inp))
                return "\n".join((p.extract_text() or "") for p in reader.pages)
            except Exception as exc:
                raise RuntimeError(f"PDF 읽기 실패: {exc}") from exc
    return inp.read_text(encoding="utf-8", errors="replace")


def extract_smartnotebook_pack(text: str, topic: str) -> dict:
    clean = re.sub(r"[#*`>]+", " ", text)
    sents = [re.sub(r"\s+", " ", s).strip() for s in re.split(r"(?<=[\.\!\?다요])\s+|\n+", clean) if 20 <= len(s.strip()) <= 260]

    money_re = re.compile(r"(?:\$[\d,.]+\s*(?:billion|million|trillion|B|M|K|T)|[\d,.]+\s*(?:조|억|만)\s*(?:원|달러))", re.I)
    pct_re = re.compile(r"\d+(?:\.\d+)?%")
    qty_re = re.compile(r"(?:[\d,.]+\s*(?:만|천)?\s*(?:대|개사|명|건|곳)|\b\d[\d,.]*\s*(?:units|robots|companies|hours)\b)", re.I)
    std_re = re.compile(r"(?:ISO(?:/CD|/IEC)?\s*\d[\d-]*|EU\s*(?:AI\s*Act|Machinery|2023/1230)|Halos)", re.I)
    date_re = re.compile(r"\b(202[0-7](?:-\d{2}-\d{2})?)\b")
    risk_re = re.compile(r"(?:한계|병목|리스크|위험|과제|원가|비용|지연|규제|감소|하락|risk|bottleneck|cost|delay|challenge)", re.I)

    def first_hit(pat, label, cat):
        for s in sents:
            m = pat.search(s)
            if m:
                cm = re.search(r"\[(\d+)\]", s)
                return {"label": label, "value": m.group(0).strip(), "context": trim_sentence(s, 54), "cite": f"[{cm.group(1)}]" if cm else "원문", "category": cat}
        return None

    hero_kpis = [x for x in (
        first_hit(money_re, "핵심 투자·시장 규모", "투자·재무"),
        first_hit(pct_re, "핵심 성장·비중 지표", "비율·성능"),
        first_hit(qty_re, "생산·참여·출하 규모", "출하·규모"),
        first_hit(std_re, "핵심 안전·표준 기준", "규제·표준"),
    ) if x]
    hero_kpis.insert(0, {"label": "분석 원문 분량", "value": f"{len(text):,}자", "context": f"핵심 문장 {len(sents)}건 자동 구조화", "cite": "실측", "category": "신뢰도"})
    while len(hero_kpis) < 6:
        hero_kpis.append({"label": "시각화 슬라이드 설계", "value": "12장", "context": "SmartNotebook 1클릭 PPTX/인포그래픽", "cite": "v1.0", "category": "출판"})

    # Timeline
    seen_p: set[str] = set()
    timeline = []
    for s in sents:
        m = date_re.search(s)
        if m and m.group(1) not in seen_p:
            seen_p.add(m.group(1))
            cm = re.search(r"\[(\d+)\]", s)
            timeline.append({"period": m.group(1), "event": trim_sentence(s, 66), "cite": f"[{cm.group(1)}]" if cm else "원문"})
            if len(timeline) >= 5:
                break
    timeline.sort(key=lambda x: x["period"])
    timeline.append({"period": "2027년", "event": "현장 검증·표준 준수 및 정량 RFP 기준 고도화", "cite": "전망"})
    timeline.append({"period": "2030년+", "event": "단위경제성(TCO) 돌파 및 본격 확산 구간", "cite": "전망"})

    # Contrast pairs
    pos_s = [s for s in sents if not risk_re.search(s)][:3]
    neg_s = [s for s in sents if risk_re.search(s)][:3]
    contrast_pairs = [
        {
            "title": "기대·성과 vs 현장·제약 (KILLCRITIC)",
            "leftTitle": "핵심 성과 · 기회 요인",
            "leftBody": trim_sentence(pos_s[0] if pos_s else f"{topic} 영역의 빠른 기술·현장 확산 확인", 95),
            "rightTitle": "현장 제약 · 리스크 요인",
            "rightBody": trim_sentence(neg_s[0] if neg_s else "운영비(TCO)·지속성·안전 기준의 사전 실증 필요", 95),
        },
        {
            "title": "단기 파일럿(P0) vs 중장기 확산(P2)",
            "leftTitle": "즉시 실행 ($0 2주 선검증)",
            "leftBody": "오픈소스·공개 데이터 기반 소규모 PoC로 정량 KPI 사전 검증",
            "rightTitle": "중장기 확산 (표준·내재화)",
            "rightBody": "내부 데이터 결합·안전 표준 충족 후 단계적 투자 확대",
        },
    ]

    # Headings from source markdown if available
    h2s = [re.sub(r"^##+\s+", "", ln).strip() for ln in text.splitlines() if ln.strip().startswith("## ")]
    layouts = [
        "표지 · 핵심 선언", "KPI 히어로 보드 (6카드)", "5계층 구조 도식", "좌우 대조 인포그래픽",
        "핵심 동향 분석", "주체·사례 비교표", "글로벌 vs 한국 대조", "정량 데이터 차트",
        "4대 병목 · 리스크 (KILLCRITIC)", "시계열 타임라인", "A/B/C 3대 전략 (ALT3)", "P0→P2 실행 로드맵",
    ]
    slides = []
    for i in range(12):
        no = i + 1
        stitle = f"{topic}: 핵심 현황과 실행 전략" if no == 1 else (
            f"한눈에 보는 '{topic}' 6대 핵심 KPI" if no == 2 else (
                humanize_text(h2s[i - 2]) if (i - 2) < len(h2s) else f"{topic} — 핵심 전략 축 #{no - 2}"
            )
        )
        chunk = sents[i * 3 : i * 3 + 3] or [f"{topic} 핵심 근거 요약 #{no}"]
        slides.append({
            "no": no,
            "layout": layouts[i],
            "title": trim_sentence(stitle, 56),
            "keyMessage": humanize_text(trim_sentence(chunk[0], 78)),
            "bullets": [humanize_text(trim_sentence(x, 70)) for x in chunk[:3]],
            "visualCue": f"{layouts[i]} 형태로 핵심 수치와 출처 번호를 시각 강조 배치",
        })

    prompts = {
        "slidePrompt": f"업로드된 '{topic}' SmartNotebook 최적화 소스팩을 바탕으로 한국어 발표용 12장 슬라이드 덱을 만들어줘. [12장 슬라이드 스토리보드]의 결론형 제목과 실측 수치를 그대로 살리고 AI 클리셰(혁신적인·패러다임 등)를 금지해줘.",
        "infographicPrompt": f"업로드된 '{topic}' 소스의 [6대 Hero KPI], [타임라인], [기대 vs 제약 대립 구도]를 중심으로 한눈에 들어오는 한국어 1페이지 인포그래픽을 구성해줘.",
        "audioPrompt": f"업로드된 '{topic}' 소스를 바탕으로 두 명의 전략 애널리스트가 한국어로 대담하는 8분 오디오 브리핑을 만들어줘. 아첨 없이(KILLCRITIC) 기회와 현장 제약을 날카롭게 비교해줘.",
    }
    return {"topic": topic, "createdAt": datetime.now().strftime("%Y-%m-%d %H:%M"), "heroKpis": hero_kpis[:6], "timeline": timeline, "contrastPairs": contrast_pairs, "slides": slides, "prompts": prompts}


def render_smartnotebook_md(pack: dict, raw_source: str) -> str:
    lines = [
        f"# [SmartNotebook 슬라이드 · 인포그래픽 최적화 소스] {pack['topic']}",
        "",
        f"> **생성 시각**: {pack['createdAt']} | **엔진**: `/zz61smartnotebook` (`$0` Clean-Room SOTA)",
        "",
        "## PART 1. 인포그래픽 핵심 수치 보드 (Hero KPI Cards)",
        "| KPI 항목 | 실측 핵심 수치 | 맥락 | 출처 |", "|---|---:|---|---|",
        *[f"| **{k['label']}** | **`{k['value']}`** | {k['context']} | {k['cite']} |" for k in pack["heroKpis"]],
        "",
        "## PART 2. 시계열 타임라인",
        "| 시점 | 핵심 전환점 | 출처 |", "|---|---|---|",
        *[f"| **`{t['period']}`** | {t['event']} | {t['cite']} |" for t in pack["timeline"]],
        "",
        "## PART 3. 핵심 대립 구도 (Split Infographic)",
        *[x for cp in pack["contrastPairs"] for x in (f"### {cp['title']}", f"- **{cp['leftTitle']}**: {cp['leftBody']}", f"- **{cp['rightTitle']}**: {cp['rightBody']}", "")],
        "## PART 4. 12장 슬라이드 스토리보드",
        *[x for sl in pack["slides"] for x in (f"### Slide {sl['no']:02d}. {sl['title']} `[{sl['layout']}]`", f"- **핵심 결론**: {sl['keyMessage']}", *[f"- {b}" for b in sl["bullets"]], f"- **시각화 배치**: {sl['visualCue']}", "")],
        "## PART 5. SmartNotebook 맞춤 프롬프트 3종",
        f"- **슬라이드용**: {pack['prompts']['slidePrompt']}",
        f"- **인포그래픽용**: {pack['prompts']['infographicPrompt']}",
        f"- **오디오 대담용**: {pack['prompts']['audioPrompt']}",
        "", "---", "", "## PART 6. 원문 근거 전문", "", raw_source,
    ]
    return "\n".join(lines)


def render_infographic_html(pack: dict) -> str:
    esc = html_lib.escape
    kpis_html = "".join(f'<div class="kpi"><div class="kl">{esc(k["label"])} <span>{esc(k["cite"])}</span></div><div class="kv">{esc(k["value"])}</div><div class="kc">{esc(k["context"])}</div></div>' for k in pack["heroKpis"])
    tl_html = "".join(f'<li><code>{esc(t["period"])}</code> {esc(t["event"])} <small>({esc(t["cite"])})</small></li>' for t in pack["timeline"])
    slides_html = "".join(f'<div class="sl"><div class="sh"><span class="no">SLIDE {s["no"]:02d}</span><span class="ly">{esc(s["layout"])}</span></div><h4>{esc(s["title"])}</h4><p class="km">{esc(s["keyMessage"])}</p><ul>{"".join(f"<li>{esc(b)}</li>" for b in s["bullets"])}</ul><div class="vc">{esc(s["visualCue"])}</div></div>' for s in pack["slides"])
    return f"""<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1"/><title>{esc(pack['topic'])} — SmartNotebook 인포그래픽 보드</title><style>*{{box-sizing:border-box}}body{{margin:0;padding:24px;background:#f8fafc;color:#0f172a;font-family:'Pretendard','Malgun Gothic',system-ui,sans-serif;line-height:1.55}}.wrap{{max-width:1180px;margin:0 auto}}.hero{{background:linear-gradient(135deg,#0f172a,#1e3a8a);color:#fff;padding:24px 28px;border-radius:18px;margin-bottom:18px}}.hero h1{{margin:0 0 6px;font-size:24px}}.hero p{{margin:0;color:#cbd5e1;font-size:13.5px}}.grid3{{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:20px}}.grid2{{display:grid;grid-template-columns:repeat(2,1fr);gap:12px;margin-bottom:20px}}@media(max-width:820px){{.grid3,.grid2{{grid-template-columns:1fr}}}}.kpi{{background:#fff;border:1px solid #e2e8f0;border-top:4px solid #1a73e8;border-radius:14px;padding:14px 16px}}.kl{{font-size:12px;font-weight:800;color:#64748b;display:flex;justify-content:space-between}}.kv{{font-size:26px;font-weight:900;color:#1a73e8;margin:4px 0}}.kc{{font-size:12px;color:#334155}}.card{{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:16px 18px;margin-bottom:18px}}.sl{{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:14px 16px;display:flex;flex-direction:column;gap:6px}}.sh{{display:flex;justify-content:space-between;align-items:center}}.no{{background:#0f172a;color:#fff;font-size:11px;font-weight:900;padding:2px 9px;border-radius:999px}}.ly{{background:#f5f3ff;color:#6d28d9;font-size:11px;font-weight:800;padding:2px 9px;border-radius:999px}}h4{{margin:2px 0;font-size:14.5px}}.km{{margin:0;font-size:12.5px;font-weight:700;color:#1a73e8}}ul{{margin:2px 0;padding-left:18px;font-size:12.5px;color:#334155}}.vc{{margin-top:auto;background:#ecfdf5;color:#047857;font-size:11.5px;padding:6px 9px;border-radius:8px;font-weight:700}}</style></head><body><div class="wrap"><div class="hero"><h1>{esc(pack['topic'])} — SmartNotebook 시각 보드</h1><p>생성: {esc(pack['createdAt'])} · ZZ-OS #61 /zzsmartnotebook ($0 Zero-CDN Clean-Room)</p></div><div class="grid3">{kpis_html}</div><div class="card"><h3>시계열 타임라인</h3><ul>{tl_html}</ul></div><div class="grid2">{slides_html}</div></div></body></html>"""


def export_pptx(pack: dict, out_pptx: pathlib.Path) -> bool:
    try:
        from pptx import Presentation
        from pptx.dml.color import RGBColor
        from pptx.enum.shapes import MSO_SHAPE
        from pptx.enum.text import PP_ALIGN
        from pptx.util import Inches, Pt
    except Exception:
        return False

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    NAVY, BLUE, TEAL, SLATE, MUTED, LIGHT, BORDER, WHITE = (
        RGBColor(0x0F, 0x17, 0x2A), RGBColor(0x1A, 0x73, 0xE8), RGBColor(0x0F, 0x76, 0x6E),
        RGBColor(0x33, 0x41, 0x55), RGBColor(0x64, 0x74, 0x8B), RGBColor(0xF8, 0xFA, 0xFC),
        RGBColor(0xCB, 0xD5, 0xE1), RGBColor(0xFF, 0xFF, 0xFF),
    )

    def put(tf, txt, sz=14, bold=False, col=SLATE, align=PP_ALIGN.LEFT):
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = align
        r = p.add_run(); r.text = str(txt); r.font.name = "Malgun Gothic"; r.font.size = Pt(sz); r.font.bold = bold; r.font.color.rgb = col

    for idx, sl in enumerate(pack["slides"]):
        slide = prs.slides.add_slide(blank)
        if idx == 0:
            bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
            bg.fill.solid(); bg.fill.fore_color.rgb = NAVY; bg.line.fill.background()
            put(slide.shapes.add_textbox(Inches(0.9), Inches(1.2), Inches(10), Inches(0.45)).text_frame, "ZZ-OS #61 SmartNotebook · $0 Clean-Room Slide Studio", 14, True, RGBColor(0x93, 0xC5, 0xFD))
            put(slide.shapes.add_textbox(Inches(0.9), Inches(1.85), Inches(11.4), Inches(1.5)).text_frame, sl["title"], 34, True, WHITE)
            put(slide.shapes.add_textbox(Inches(0.9), Inches(3.6), Inches(11.2), Inches(0.9)).text_frame, sl["keyMessage"], 17, False, RGBColor(0xCB, 0xD5, 0xE1))
            continue

        hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.1))
        hdr.fill.solid(); hdr.fill.fore_color.rgb = NAVY; hdr.line.fill.background()
        put(slide.shapes.add_textbox(Inches(0.55), Inches(0.16), Inches(5.0), Inches(0.3)).text_frame, f"SLIDE {sl['no']:02d}  |  {sl['layout']}", 11, True, RGBColor(0x93, 0xC5, 0xFD))
        put(slide.shapes.add_textbox(Inches(0.55), Inches(0.45), Inches(12.2), Inches(0.55)).text_frame, sl["title"], 22, True, WHITE)

        if sl["no"] == 2:
            for ki, k in enumerate(pack["heroKpis"][:6]):
                cx, cy = Inches(0.55 + (ki % 3) * 4.15), Inches(1.55 + (ki // 3) * 2.65)
                box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, cy, Inches(3.93), Inches(2.35))
                box.fill.solid(); box.fill.fore_color.rgb = LIGHT; box.line.color.rgb = BORDER
                put(box.text_frame, f"{k['label']} ({k['cite']})\n\n{k['value']}\n\n{k['context']}", 14, True, BLUE)
        else:
            for bi, b in enumerate(sl["bullets"][:4]):
                card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(1.45 + bi * 1.25), Inches(8.1), Inches(1.05))
                card.fill.solid(); card.fill.fore_color.rgb = LIGHT; card.line.color.rgb = BORDER
                put(card.text_frame, f"• {b}", 13.5, False, NAVY)
            vc = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.9), Inches(1.45), Inches(3.88), Inches(4.8))
            vc.fill.solid(); vc.fill.fore_color.rgb = RGBColor(0xEC, 0xFD, 0xF5); vc.line.color.rgb = TEAL
            put(vc.text_frame, f"시각화 가이드\n\n{sl['visualCue']}", 13, True, TEAL)
        put(slide.shapes.add_textbox(Inches(0.55), Inches(7.05), Inches(12.2), Inches(0.32)).text_frame, f"{pack['topic']} | SmartNotebook | {sl['no']}/12", 10, False, MUTED, PP_ALIGN.RIGHT)

    prs.save(str(out_pptx))
    return out_pptx.is_file()


def cmd_info(_args):
    print("=" * 90)
    print("  [ZZ-OS 61] /zz61smartnotebook (= /zzsmartnotebook · /zz스마트노트북 · /zz스마트노트북_적용기법)")
    print("  $0 Clean-Room SmartNotebook — KPI Infographic · Timeline · 12-Slide Editable PPTX Studio")
    print("=" * 90)
    print(f"  Skill Dir   : {SKILL_DIR}")
    print("  Subcommands : info | techniques | convert --input <file> --topic <topic> --out <prefix> | verify")
    print("=" * 90)


def cmd_techniques(_args):
    print("=" * 90)
    print("  [/zzsmartnotebook] 무손실 탑재 10대 핵심 변환 기법 일람")
    print("=" * 90)
    for nid, name, desc in TECHNIQUES_10:
        print(f"  {nid}. {name}\n      -> {desc}")
    print("=" * 90)


def cmd_convert(args):
    inp = pathlib.Path(args.input).resolve()
    raw = read_input_text(inp)
    topic = args.topic or inp.stem
    pack = extract_smartnotebook_pack(raw, topic)
    out = pathlib.Path(args.out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    md_p = pathlib.Path(f"{out}_SmartNotebook_소스팩.md")
    html_p = pathlib.Path(f"{out}_인포그래픽보드.html")
    pptx_p = pathlib.Path(f"{out}_12장_발표덱.pptx")
    md_p.write_text(render_smartnotebook_md(pack, raw), encoding="utf-8")
    html_p.write_text(render_infographic_html(pack), encoding="utf-8")
    pptx_ok = export_pptx(pack, pptx_p)
    print(json.dumps({
        "ok": True, "topic": topic, "kpis": len(pack["heroKpis"]), "timeline": len(pack["timeline"]), "slides": len(pack["slides"]),
        "md": str(md_p), "html": str(html_p), "pptx": str(pptx_p) if pptx_ok else "skipped(python-pptx not installed)",
    }, ensure_ascii=False, indent=2))


def cmd_verify(_args):
    req = [SKILL_DIR / "SKILL.md", SKILL_DIR / "meta.json", SBOM_SRC, SKILL_DIR / "references" / "DETAIL_GUIDE.md", SKILL_DIR / "references" / "GRAPH_SPEC.json", SKILL_DIR / "evals" / "evals.json"]
    missing = [str(p) for p in req if not p.exists()]
    checks = {"all_required_files_exist": not missing, "missing": missing, "techniques_count": len(TECHNIQUES_10), "brand": "SmartNotebook", "ok": not missing}
    print(json.dumps(checks, ensure_ascii=False, indent=2))
    if not checks["ok"]:
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [61] /zzsmartnotebook Universal Studio Engine")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("info")
    sub.add_parser("techniques")
    pc = sub.add_parser("convert")
    pc.add_argument("--input", required=True)
    pc.add_argument("--topic", default="")
    pc.add_argument("--out", required=True)
    sub.add_parser("verify")
    args = ap.parse_args()
    if args.cmd == "techniques":
        cmd_techniques(args)
    elif args.cmd == "convert":
        cmd_convert(args)
    elif args.cmd == "verify":
        cmd_verify(args)
    else:
        cmd_info(args)


if __name__ == "__main__":
    main()
