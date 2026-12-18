#!/usr/bin/env python3
r"""
ZZ-OS [42] /zz42craft(ps) (= /zzcraft(ps) · /zz장인정신(ps) · /zz장인정신(ps)_적용기법)
Traditional Master-Craft PPT Slide, DOCX Handout, PDF Slide & HTML Slide Engine (v1.0)
Built on /zz36sota (/zzsota) & /zz19opensource (/zzopensource) Clean-Room $0 SOTA stack.
Pure Python 3 standard library only (0 external packages, $0.00 API cost).
"""
import argparse
import datetime
import importlib.util
import json
import pathlib
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
SBOM_FILE = SKILL_DIR / "APPLIED_TECH_SBOM.md"
ZZOS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos"
SOTA_ENGINE_PATH = ZZOS_DIR / "zz36sota" / "scripts" / "zzsota_engine.py"

STAGES = [
    ("Stage 1", "발표 기획·DNA·SOW 고정 (/zz11sow)", "청중·16:9 규격·장수·DESIGN.md/BUSINESS_DNA.md 색·폰트·그리드 SLIDE_SPEC.json 확정"),
    ("Stage 2", "스토리라인·와이어프레임·데이터 JSON", "1슬라이드 1메시지(Action Title)·시각60%:텍스트40%·레이아웃 타입별 DECK_OUTLINE.json 고정"),
    ("Stage 3", "300-DPI 데이터 차트 & 장인 비주얼 에셋", "Matplotlib 300-DPI/ECharts 투명 차트 + /zz37craft(d) 일관 화풍 일러스트·다이어그램"),
    ("Stage 4", "4대 슬라이드 포맷 결정론 빌드", "python-pptx 네이티브 .PPTX(100% 수정가능) · OOXML 노트/내레이션 · PDF Slide · HTML Slide · DOCX 교안"),
    ("Stage 5", "타이포그래피·여백·정렬·오버플로우 차단", "OFL 한글 폰트(본문 >=14pt) · 경계 침범/텍스트 겹침 0건 · 슬라이드 마스터 통일"),
    ("Stage 6", "장인 전수 정량·시각 QA", "zzcraft_ps_engine.py qa(PPTX 16:9·XML·노트·과밀경고·0-Tofu) + 전수 슬라이드 PNG 컨택트시트 육안 검수"),
    ("Stage 7", "멀티포맷 출고 & 봉인", "result/[001]~[999] (PPTX + PDF Slide + HTML Slide + DOCX 교안) + /zz36sota verify + /zz12dod 성적서"),
]

SOTA_STACK = [
    ("01. 네이티브 PowerPoint (.PPTX)", "python-pptx · lxml (ECMA-376 PresentationML/DrawingML)", "MIT / BSD-3", "100% 수정가능 네이티브 텍스트·도형·표·차트 (통짜 이미지 금지)"),
    ("02. OOXML 발표자노트·음성·전환", "lxml + zipfile OOXML 직결 · edge-tts · Kokoro", "BSD-3 / MIT / Apache-2.0", "레이아웃 고정 상태에서 발표자노트·내레이션·자동전환 삽입"),
    ("03. 300-DPI 차트·도해·비주얼", "Matplotlib 300-DPI · ECharts · Pillow · /zz37craft(d)", "PSF / Apache-2.0 / MIT", "수치 100% 연동 고선명 차트 및 통일 화풍 그래픽 에셋"),
    ("04. PDF Slide · HTML Slide", "Typst (16:9 PDF) · Marp · Reveal.js · LibreOffice CLI(격리)", "Apache-2.0 / MIT / CLI격리", "배포용 고해상도 16:9 PDF 및 오프라인 인터랙티브 HTML 슬라이드"),
    ("05. DOCX PPT 유인물·교안", "python-docx · Noto Sans KR / Pretendard / NanumSquare", "MIT / SIL OFL 1.1", "발표 덱과 1:1 동기화된 인쇄용 교안·발표 스크립트"),
    ("06. 전수 정량·시각 QA 하네스", "zzcraft_ps_engine.py qa + 전수 슬라이드 PNG 컨택트시트", "PSF (Python stdlib)", "16:9 비율·과밀도·노트·0-Tofu·겹침 0건 자동+육안 실측"),
]

DECK_TYPES = {
    "lecture_textbook": "강의 교재·세미나 마스터 PPT + DOCX 교안 + PDF/HTML 슬라이드 (20~60장)",
    "gov_proposal_ppt": "정부·공공기관 보고·제안 프리미엄 덱 (DESIGN.md / BUSINESS_DNA.md 기준)",
    "executive_deck": "임원 보고·경영 전략 브리핑 덱 (결론선행 BLUF · KPI/차트 중심)",
    "investor_pitch": "IR·투자유치 피치덱 (12~20장 고임팩트 스토리텔링 + 재무 차트)",
    "multiformat_slide_pack": "PPTX + PDF Slide + HTML Slide + DOCX 유인물 4종 동시 원소스 멀티유즈 팩",
}


def next_numbered_path(target_dir: pathlib.Path, slug: str, ext: str) -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max(
        [int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))],
        default=0,
    )
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz42craft_ps"
    return out_dir / f"[{mx + 1:03d}]_{clean}{ext}"


def inspect_pptx(p: pathlib.Path) -> dict:
    try:
        with zipfile.ZipFile(p, "r") as zf:
            names = zf.namelist()
            slides = sorted(
                (n for n in names if re.match(r"^ppt/slides/slide\d+\.xml$", n)),
                key=lambda s: int(re.search(r"slide(\d+)\.xml$", s).group(1)),
            )
            notes = [n for n in names if re.match(r"^ppt/notesSlides/notesSlide\d+\.xml$", n)]
            media = [n for n in names if n.startswith("ppt/media/")]
            if not slides:
                return {"ok": False, "detail": "No slides found in PPTX"}

            aspect = "unknown"
            if "ppt/presentation.xml" in names:
                proot = ET.fromstring(zf.read("ppt/presentation.xml"))
                for elem in proot.iter():
                    if elem.tag.endswith("}sldSz") or elem.tag == "sldSz":
                        cx = int(elem.attrib.get("cx", "0"))
                        cy = int(elem.attrib.get("cy", "0"))
                        if cx > 0 and cy > 0:
                            ratio = cx / float(cy)
                            aspect = f"{ratio:.2f}:1 ({'16:9' if abs(ratio - 16 / 9) < 0.05 else 'custom'})"
                        break

            has_tofu = False
            dense_slides = []
            empty_slides = 0
            for idx, s in enumerate(slides, 1):
                raw = zf.read(s)
                root = ET.fromstring(raw)
                texts = [el.text for el in root.iter() if (el.tag.endswith("}t") or el.tag == "t") and el.text]
                joined = "".join(texts)
                if "\ufffd" in joined:
                    has_tofu = True
                chars = len(joined.strip())
                if chars == 0:
                    empty_slides += 1
                elif chars > 900:
                    dense_slides.append(idx)

            ok = len(slides) > 0 and not has_tofu
            dense_note = f", dense_warn={dense_slides[:5]}" if dense_slides else ""
            return {
                "ok": ok,
                "detail": (
                    f"slides={len(slides)}, notes={len(notes)}, media={len(media)}, "
                    f"aspect={aspect}, empty={empty_slides}, tofu={has_tofu}{dense_note}, {p.stat().st_size:,} bytes"
                ),
            }
    except Exception as e:
        return {"ok": False, "detail": f"Invalid PPTX: {e}"}


def inspect_pdf_slide(p: pathlib.Path) -> dict:
    data = p.read_bytes()
    if not data.startswith(b"%PDF-") or len(data) < 200:
        return {"ok": False, "detail": f"Invalid PDF ({len(data):,} bytes)"}
    pages = len(re.findall(rb"/Type\s*/Page\b(?!s)", data))
    return {"ok": True, "detail": f"PDF Slide est_pages={pages}, {len(data):,} bytes"}


def inspect_html_slide(p: pathlib.Path) -> dict:
    txt = p.read_text(encoding="utf-8", errors="ignore")
    ok = "<html" in txt.lower() and "\ufffd" not in txt
    sections = len(re.findall(r"<section\b|class=[\"'][^\"']*slide", txt, re.I))
    return {"ok": ok, "detail": f"HTML Slide sections={sections}, {p.stat().st_size:,} bytes"}


def inspect_docx_handout(p: pathlib.Path) -> dict:
    try:
        with zipfile.ZipFile(p, "r") as zf:
            if "word/document.xml" not in zf.namelist():
                return {"ok": False, "detail": "Missing word/document.xml"}
            raw = zf.read("word/document.xml")
            ET.fromstring(raw)
            paras = len(re.findall(rb"<w:p\b", raw))
            return {"ok": paras > 0, "detail": f"DOCX handout paragraphs={paras}, {p.stat().st_size:,} bytes"}
    except Exception as e:
        return {"ok": False, "detail": f"Invalid DOCX: {e}"}


def cmd_pipeline(_args):
    print("=" * 100)
    print("  [ZZ-OS 42] /zz42craft(ps) (= /zzcraft(ps) | /zz장인정신(ps) | /zz장인정신(ps)_적용기법)")
    print("  전통 장인 7단계 PPT 슬라이드·DOCX 교안·PDF/HTML 슬라이드 마스터 엔진 (v1.0)")
    print("=" * 100)
    print("  [트랙 구분] /zz28direct(ps) = 초고속 슬라이드 시안 (1~2)  vs  /zz42craft(ps) = 네이티브 완제품 덱 (10)")
    print("  [품질 목표] 100% 수정가능 네이티브 PPTX · 겹침 0건 · 전수 시각 QA · 불법복제 시비 0%")
    print("-" * 100)
    for sid, title, desc in STAGES:
        print(f"  [{sid}] {title}")
        print(f"           -> {desc}")
    print("-" * 100)
    print("  [빠른 실행]")
    print('   - 스택 조회 : python zzcraft_ps_engine.py stack')
    print('   - 명세 생성 : python zzcraft_ps_engine.py plan --task "<목표>" --type lecture_textbook --slides 30 --dir "<폴더>"')
    print('   - 정량 QA   : python zzcraft_ps_engine.py qa --dir "<산출물폴더>"')
    print('   - 이중 감사 : python zzcraft_ps_engine.py audit --dir "<폴더>"')
    print("=" * 100)


def cmd_stack(_args):
    print("=" * 100)
    print("  [ZZ-OS 42 /zz42craft(ps) STACK] 6대 영역 최고급 $0 SOTA Permissive 오픈소스 슬라이드 풀스택")
    print("=" * 100)
    for area, tools, lic, role in SOTA_STACK:
        print(f"  {area}")
        print(f"     • 엔진     : {tools}")
        print(f"     • 라이선스 : {lic}")
        print(f"     • 역할     : {role}")
    print("=" * 100)


def cmd_plan(args):
    tkey = args.type if args.type in DECK_TYPES else "lecture_textbook"
    n_slides = max(5, min(120, int(args.slides)))
    fmts = [x.strip().lower() for x in args.formats.split(",") if x.strip()]
    layouts = ["hero_cover", "agenda_toc", "kpi_grid", "2col_compare", "process_flow", "chart_insight", "case_table", "summary_cta"]
    outline = []
    for i in range(1, n_slides + 1):
        if i == 1:
            ltype = "hero_cover"
        elif i == 2:
            ltype = "agenda_toc"
        elif i == n_slides:
            ltype = "summary_cta"
        else:
            ltype = layouts[2 + ((i - 3) % (len(layouts) - 3))]
        outline.append({
            "slide_no": i,
            "layout_type": ltype,
            "action_title": f"Slide {i:02d} — 핵심 메시지 (TBD)",
            "visual_asset": "300-DPI chart | /zz37craft(d) diagram | native cards",
            "speaker_notes": "",
        })

    spec = {
        "engine": "ZZ-OS [42] /zz42craft(ps) (=/zzcraft(ps) | /zz장인정신(ps))",
        "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "task": args.task,
        "deck_type": tkey,
        "deck_description": DECK_TYPES[tkey],
        "slide_ratio": "16:9 Widescreen (13.333 x 7.5 in)",
        "slide_count": n_slides,
        "export_formats": fmts,
        "fonts_ofl": ["Pretendard", "Noto Sans KR", "NanumSquare"],
        "min_body_font_pt": 14,
        "shield_engines": ["/zz36sota (/zzsota · /zz오픈탑)", "/zz19opensource (/zzopensource · /zz오픈소스)"],
        "quality_rules": [
            "100% 수정가능 네이티브 PPTX 개체 생성 (통짜 이미지 슬라이드 금지)",
            "1슬라이드 1핵심메시지(Action Title) · 시각 60% : 텍스트 40% · 본문 >=14pt",
            "전수 슬라이드 PNG 컨택트시트 육안 검수 (겹침·잘림·0-Tofu 0건)",
            "Permissive 오픈소스·OFL 폰트 전용 · 타사 유료 템플릿/상표 복제 0%",
        ],
        "stages": [{"id": s[0], "title": s[1], "spec": s[2], "status": "PENDING"} for s in STAGES],
        "deck_outline_skeleton": outline,
    }

    if args.dir:
        out_path = next_numbered_path(pathlib.Path(args.dir).resolve(), "craft_ps_slide_spec", ".json")
        out_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[ZZ-OS 42 /zz42craft(ps) PLAN] 7단계 장인 슬라이드 설계 명세서 저장 완료: {out_path} ({out_path.stat().st_size:,} bytes)")
    else:
        print(json.dumps(spec, ensure_ascii=False, indent=2))


def cmd_qa(args):
    root = pathlib.Path(args.dir).resolve()
    if not root.exists():
        print(f"[ERROR] 대상 폴더를 찾을 수 없습니다: {root}")
        sys.exit(1)

    inspectors = {
        ".pptx": inspect_pptx,
        ".pdf": inspect_pdf_slide,
        ".html": inspect_html_slide,
        ".htm": inspect_html_slide,
        ".docx": inspect_docx_handout,
    }
    files = sorted(
        p for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() in inspectors
        and not any(part in {"node_modules", ".git", "__pycache__", ".venv"} for part in p.parts)
    )

    passed = 0
    failed = 0
    print("=" * 100)
    print(f"  [ZZ-OS 42 /zz42craft(ps) QA] PPT 슬라이드·멀티포맷 덱 정량 실측 검사 — 대상: {root}")
    print("=" * 100)
    if not files:
        print("  [INFO] 검사 대상 슬라이드 산출물(.pptx/.pdf/.html/.docx) 0건")
    for p in files:
        res = inspectors[p.suffix.lower()](p)
        if res["ok"]:
            passed += 1
            badge = "PASS"
        else:
            failed += 1
            badge = "FAIL"
        print(f"  [{badge}] {str(p.relative_to(root)):<42} | {res['detail']}")
    print("-" * 100)
    print(f"  [요약] 총 {len(files)}건 | PASS: {passed} | FAIL: {failed}")
    print("=" * 100)
    if failed > 0:
        sys.exit(2)


def cmd_audit(args):
    if not SOTA_ENGINE_PATH.exists():
        print(f"[ERROR] /zz36sota 엔진을 찾을 수 없습니다: {SOTA_ENGINE_PATH}")
        sys.exit(1)
    spec = importlib.util.spec_from_file_location("zzsota_engine", str(SOTA_ENGINE_PATH))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    target = str(pathlib.Path(args.dir).resolve())
    mod.cmd_verify(argparse.Namespace(dir=target, with_opensource=True))


def cmd_sbom(_args):
    if SBOM_FILE.exists():
        print(SBOM_FILE.read_text(encoding="utf-8"))
    else:
        print(f"[ERROR] SBOM 문서를 찾을 수 없습니다: {SBOM_FILE}")


def main():
    parser = argparse.ArgumentParser(
        description="ZZ-OS [42] /zz42craft(ps) — Traditional Master-Craft PPT Slide & Multiformat Presentation Engine"
    )
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("pipeline", help="Show 7-stage craftsman PPT slide pipeline")
    sub.add_parser("stack", help="Show 6-area $0 SOTA Permissive open-source slide stack")
    sub.add_parser("sbom", help="Print Clean-Room SBOM legal document")

    p_plan = sub.add_parser("plan", help="Generate 7-stage SLIDE_SPEC.json + deck outline skeleton")
    p_plan.add_argument("--task", required=True, help="Presentation/slide task description")
    p_plan.add_argument("--type", default="lecture_textbook", choices=list(DECK_TYPES.keys()), help="Deck type preset")
    p_plan.add_argument("--slides", type=int, default=20, help="Target slide count")
    p_plan.add_argument("--formats", default="pptx,pdf,html,docx", help="Comma-separated export formats")
    p_plan.add_argument("--dir", default="", help="Optional workspace directory to save Zero-Overwrite JSON")

    p_qa = sub.add_parser("qa", help="Quantitative inspection of PPTX/PDF/HTML/DOCX slide outputs")
    p_qa.add_argument("--dir", default=".", help="Directory containing slide outputs")

    p_audit = sub.add_parser("audit", help="Run /zz36sota + /zz19opensource Clean-Room & $0 audit")
    p_audit.add_argument("--dir", default=str(SKILL_DIR), help="Directory to audit")

    args = parser.parse_args()
    if args.cmd == "stack":
        cmd_stack(args)
    elif args.cmd == "plan":
        cmd_plan(args)
    elif args.cmd == "qa":
        cmd_qa(args)
    elif args.cmd == "audit":
        cmd_audit(args)
    elif args.cmd == "sbom":
        cmd_sbom(args)
    else:
        cmd_pipeline(args)


if __name__ == "__main__":
    main()
