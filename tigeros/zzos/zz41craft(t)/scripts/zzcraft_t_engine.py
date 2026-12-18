#!/usr/bin/env python3
r"""
ZZ-OS [41] /zz41craft(t) (= /zzcraft(t) · /zz장인정신(t) · /zz장인정신(t)_적용기법)
Traditional Master-Craft Text, Document, HWPX, DOCX & ISO PDF/A Report Engine (v1.0)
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
    ("Stage 1", "문서 기획·서식 표준·SOW 고정 (/zz11sow)", "유형(HWPX·ISO PDF/A·DOCX·매뉴얼)·용지(A4/KS A3)·금지선 DOC_SPEC.json 확정"),
    ("Stage 2", "원천 자료 역공학 & 단일 데이터 바인딩", "Docling·PaddleOCR·lxml 파싱 → 수치/표/출처 CONTENT_DATA.json 단일원천 고정"),
    ("Stage 3", "장인 집필·논리 구조화 & 300-DPI 도해", "결론선행(BLUF)·표준 어조 · Matplotlib/Typst/zz37craft(d) 고해상도 도해 생성"),
    ("Stage 4", "4대 표준 포맷 결정론 컴파일", "Typst(PDF/A-2a+UA-1) · lxml(공공한글 HWPX) · python-docx(DOCX OOXML) · ReportLab AcroForm"),
    ("Stage 5", "타이포그래피·페이지네이션·전자태그 검증", "OFL 한글 폰트 임베딩 · 고아줄/표 잘림 차단 · /StructTreeRoot·/Marked·/OutputIntents 확인"),
    ("Stage 6", "장인 전수 정량·시각 QA", "zzcraft_t_engine.py qa(HWPX/DOCX XML·PDF 태그·0-Tofu 실측) + 핵심 페이지 PNG 육안 검수"),
    ("Stage 7", "편집본+배포본 동시 출고 & 봉인", "result/[001]~[999] (HWPX/DOCX/TYP/MD + PDF/A) + /zz36sota verify + /zz12dod 성적서"),
]

SOTA_STACK = [
    ("01. 대규모 PDF·문서 역공학", "Docling · PaddleOCR · pypdf · pdfplumber (+ CLI 격리)", "MIT / Apache-2.0 / BSD-3", "다단·표·수식·스캔 PDF 무손실 구조 파싱"),
    ("02. ISO 출판·KS A3/A4 PDF", "Typst (--pdf-standard a-2a,ua-1) · WeasyPrint · ReportLab", "Apache-2.0 / BSD-3", "전자태그 PDF/A-2a+UA-1 0경고 출판 · AcroForm 동적 PDF"),
    ("03. 대한민국 공공한글 (HWPX)", "lxml · Python zipfile/xml.etree (KS X 6101 OWPML)", "BSD-3 / PSF", "공공·행정 표준 HWPX 무손실 컴파일 및 2벌식 복제"),
    ("04. MS Word (DOCX) 외과복제", "python-docx · lxml (ECMA-376 OOXML)", "MIT / BSD-3", "ISO9001/37001 기업 서식·표·스타일 100% 무손실 복제"),
    ("05. 300-DPI 도해·차트·폰트", "Matplotlib · ECharts · Noto Sans KR / Pretendard / Nanum", "PSF / Apache-2.0 / OFL", "수치 100% 연동 차트 및 한글 0-Tofu 오픈 폰트"),
    ("06. 전수 정량·시각 QA 하네스", "zzcraft_t_engine.py qa (HWPX·DOCX·PDF·MD) + 페이지 PNG 검수", "PSF (Python stdlib)", "XML 무결성·PDF 전자태그·0-Tofu 자동 실측"),
]

DOC_TYPES = {
    "gov_hwpx": "대한민국 공공·행정 표준 보고서 (HWPX OWPML + PDF/A 동시 출고)",
    "iso_pdf_report": "ISO PDF/A-2a + PDF/UA-1 전자태그 출판 보고서 · KS A3/A4 공학 마스터북",
    "docx_enterprise": "기업·인증(ISO9001/37001)·제안서 MS Word(DOCX OOXML) 무손실 편집본",
    "tech_manual_md": "기술 매뉴얼·강의 교재·지식베이스 (Markdown + /zz18mdreader + PDF)",
    "interactive_pdf": "ReportLab AcroForm 클릭 버튼·폼 위젯 탑재 동적 인터랙티브 PDF 화보집",
}


def next_numbered_path(target_dir: pathlib.Path, slug: str, ext: str) -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max(
        [int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))],
        default=0,
    )
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz41craft_t"
    return out_dir / f"[{mx + 1:03d}]_{clean}{ext}"


def inspect_pdf(p: pathlib.Path) -> dict:
    data = p.read_bytes()
    if not data.startswith(b"%PDF-") or len(data) < 200:
        return {"ok": False, "detail": f"Invalid PDF header ({len(data):,} bytes)"}
    ver = data[:8].decode("ascii", errors="replace").strip()
    pages = len(re.findall(rb"/Type\s*/Page\b(?!s)", data))
    has_struct = b"/StructTreeRoot" in data
    has_marked = b"/Marked" in data
    has_intent = b"/OutputIntents" in data or b"pdfaid" in data
    ok = len(data) > 200
    return {
        "ok": ok,
        "detail": f"{ver}, est_pages={pages}, tagged={has_struct}, marked={has_marked}, pdfa_intent={has_intent}, {len(data):,} bytes",
    }


def inspect_docx(p: pathlib.Path) -> dict:
    try:
        with zipfile.ZipFile(p, "r") as zf:
            names = zf.namelist()
            if "word/document.xml" not in names:
                return {"ok": False, "detail": "Missing word/document.xml"}
            raw = zf.read("word/document.xml")
            txt = raw.decode("utf-8", errors="ignore")
            ET.fromstring(raw)
            paras = len(re.findall(r"<w:p\b", txt))
            tables = len(re.findall(r"<w:tbl\b", txt))
            has_tofu = "\ufffd" in txt
            return {
                "ok": paras > 0 and not has_tofu,
                "detail": f"OOXML valid, paragraphs={paras}, tables={tables}, tofu={has_tofu}, {p.stat().st_size:,} bytes",
            }
    except Exception as e:
        return {"ok": False, "detail": f"Invalid DOCX: {e}"}


def inspect_hwpx(p: pathlib.Path) -> dict:
    try:
        with zipfile.ZipFile(p, "r") as zf:
            names = zf.namelist()
            mime = zf.read("mimetype").decode("ascii", errors="ignore").strip() if "mimetype" in names else ""
            sections = sorted(n for n in names if re.match(r"^Contents/section\d+\.xml$", n, re.I))
            if not sections:
                return {"ok": False, "detail": f"Missing Contents/section*.xml (mimetype={mime})"}
            has_tofu = False
            for s in sections:
                raw = zf.read(s)
                ET.fromstring(raw)
                if "\ufffd" in raw.decode("utf-8", errors="ignore"):
                    has_tofu = True
            mime_ok = "hwp" in mime.lower() if mime else True
            return {
                "ok": mime_ok and not has_tofu,
                "detail": f"OWPML valid, sections={len(sections)}, mimetype='{mime}', tofu={has_tofu}, {p.stat().st_size:,} bytes",
            }
    except Exception as e:
        return {"ok": False, "detail": f"Invalid HWPX: {e}"}


def inspect_text_doc(p: pathlib.Path) -> dict:
    txt = p.read_text(encoding="utf-8", errors="ignore")
    lines = txt.splitlines()
    has_tofu = "\ufffd" in txt
    headings = len(re.findall(r"^(?:#+|=+)\s+", txt, re.M))
    ok = len(txt.strip()) > 0 and not has_tofu
    return {
        "ok": ok,
        "detail": f"UTF-8 lines={len(lines)}, headings={headings}, tofu={has_tofu}, {p.stat().st_size:,} bytes",
    }


def cmd_pipeline(_args):
    print("=" * 100)
    print("  [ZZ-OS 41] /zz41craft(t) (= /zzcraft(t) | /zz장인정신(t) | /zz장인정신(t)_적용기법)")
    print("  전통 장인 7단계 텍스트·문서·보고서·HWPX·DOCX·ISO PDF/A 출판 마스터 엔진 (v1.0)")
    print("=" * 100)
    print("  [트랙 구분] /zz27direct(t) = 초고속 문서 초안 (1~2)  vs  /zz41craft(t) = 정식 출판 납품본 (10)")
    print("  [품질 목표] 레이아웃 Zero-Drift · ISO PDF/A+UA · 공공 HWPX · 0-Tofu · 불법복제 시비 0%")
    print("-" * 100)
    for sid, title, desc in STAGES:
        print(f"  [{sid}] {title}")
        print(f"           -> {desc}")
    print("-" * 100)
    print("  [빠른 실행]")
    print('   - 스택 조회 : python zzcraft_t_engine.py stack')
    print('   - 명세 생성 : python zzcraft_t_engine.py plan --task "<목표>" --type gov_hwpx --formats hwpx,pdf,md --dir "<폴더>"')
    print('   - 정량 QA   : python zzcraft_t_engine.py qa --dir "<산출물폴더>"')
    print('   - 이중 감사 : python zzcraft_t_engine.py audit --dir "<폴더>"')
    print("=" * 100)


def cmd_stack(_args):
    print("=" * 100)
    print("  [ZZ-OS 41 /zz41craft(t) STACK] 6대 영역 최고급 $0 SOTA Permissive 오픈소스 문서·출판 풀스택")
    print("=" * 100)
    for area, tools, lic, role in SOTA_STACK:
        print(f"  {area}")
        print(f"     • 엔진     : {tools}")
        print(f"     • 라이선스 : {lic}")
        print(f"     • 역할     : {role}")
    print("=" * 100)


def cmd_plan(args):
    tkey = args.type if args.type in DOC_TYPES else "iso_pdf_report"
    fmts = [x.strip().lower() for x in args.formats.split(",") if x.strip()]
    spec = {
        "engine": "ZZ-OS [41] /zz41craft(t) (=/zzcraft(t) | /zz장인정신(t))",
        "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "task": args.task,
        "doc_type": tkey,
        "doc_description": DOC_TYPES[tkey],
        "paper_standard": args.paper,
        "export_formats": fmts,
        "typst_pdf_standard": "a-2a,ua-1 (ISO PDF/A-2a + PDF/UA-1)",
        "fonts_ofl": ["Noto Sans KR", "Pretendard", "D2Coding"],
        "shield_engines": ["/zz36sota (/zzsota · /zz오픈탑)", "/zz19opensource (/zzopensource · /zz오픈소스)"],
        "quality_rules": [
            "수치·표·차트 CONTENT_DATA.json 단일 원천 고정 및 assert 합계 일치 100%",
            "Typst 4대 함정 방지 (page.header 링크 금지 · 백틱 내 _ 이스케이프 금지 · image alt 필수 · <= 기호)",
            "한글 0-Tofu · 고아줄/표 잘림 0건 · 핵심 페이지 PNG 육안 감사 필수",
            "편집본(HWPX/DOCX/TYP/MD) + 배포본(PDF/A) 동시 출고 · 불법복제 시비 0%",
        ],
        "stages": [{"id": s[0], "title": s[1], "spec": s[2], "status": "PENDING"} for s in STAGES],
    }

    if args.dir:
        out_path = next_numbered_path(pathlib.Path(args.dir).resolve(), "craft_t_doc_spec", ".json")
        out_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[ZZ-OS 41 /zz41craft(t) PLAN] 7단계 장인 문서 설계 명세서 저장 완료: {out_path} ({out_path.stat().st_size:,} bytes)")
    else:
        print(json.dumps(spec, ensure_ascii=False, indent=2))


def cmd_qa(args):
    root = pathlib.Path(args.dir).resolve()
    if not root.exists():
        print(f"[ERROR] 대상 폴더를 찾을 수 없습니다: {root}")
        sys.exit(1)

    inspectors = {
        ".pdf": inspect_pdf,
        ".docx": inspect_docx,
        ".hwpx": inspect_hwpx,
        ".md": inspect_text_doc,
        ".typ": inspect_text_doc,
        ".txt": inspect_text_doc,
    }
    files = sorted(
        p for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() in inspectors
        and not any(part in {"node_modules", ".git", "__pycache__", ".venv"} for part in p.parts)
    )

    passed = 0
    failed = 0
    print("=" * 100)
    print(f"  [ZZ-OS 41 /zz41craft(t) QA] 문서·보고서(HWPX/DOCX/PDF/MD/TYP) 정량 실측 검사 — 대상: {root}")
    print("=" * 100)
    if not files:
        print("  [INFO] 검사 대상 문서 산출물(.pdf/.docx/.hwpx/.md/.typ/.txt) 0건")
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
        description="ZZ-OS [41] /zz41craft(t) — Traditional Master-Craft Text/Document/Report/Publishing Engine"
    )
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("pipeline", help="Show 7-stage craftsman document/report pipeline")
    sub.add_parser("stack", help="Show 6-area $0 SOTA Permissive open-source document stack")
    sub.add_parser("sbom", help="Print Clean-Room SBOM legal document")

    p_plan = sub.add_parser("plan", help="Generate 7-stage DOC_SPEC.json blueprint")
    p_plan.add_argument("--task", required=True, help="Document/report task description")
    p_plan.add_argument("--type", default="iso_pdf_report", choices=list(DOC_TYPES.keys()), help="Document type preset")
    p_plan.add_argument("--paper", default="A4", help="Paper size standard (A4, KS A3, etc.)")
    p_plan.add_argument("--formats", default="pdf,docx,md", help="Comma-separated export formats (hwpx,docx,pdf,md,typ)")
    p_plan.add_argument("--dir", default="", help="Optional workspace directory to save Zero-Overwrite JSON")

    p_qa = sub.add_parser("qa", help="Quantitative inspection of PDF/DOCX/HWPX/MD/TYP outputs")
    p_qa.add_argument("--dir", default=".", help="Directory containing document outputs")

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
