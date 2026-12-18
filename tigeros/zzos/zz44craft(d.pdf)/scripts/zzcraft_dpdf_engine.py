#!/usr/bin/env python3
r"""
ZZ-OS [44] /zz44craft(d.pdf) (= /zzcraft(d.pdf) · /zz장인정신(d.pdf) · /zz장인정신(d.pdf)_적용기법)
Traditional Master-Craft Dynamic Interactive PDF (Clickable Buttons, AcroForm, Outlines) Engine (v1.0)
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

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
SBOM_FILE = SKILL_DIR / "APPLIED_TECH_SBOM.md"
ZZOS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos"
SOTA_ENGINE_PATH = ZZOS_DIR / "zz36sota" / "scripts" / "zzsota_engine.py"

STAGES = [
    ("Stage 1", "인터랙션 맵·SOW 고정 (/zz11sow)", "유형(화보집·공학마스터북·현장QC폼·강의워크북)·용지(KS A3/A4)·버튼 UI 규격 DPDF_SPEC.json 확정"),
    ("Stage 2", "네비게이션 그래프 & Named Destination 설계", "전 페이지 고유 dest_id 부여 · 양방향 점프 NAV_GRAPH.json (깨진 타깃·고아페이지 0건 단언)"),
    ("Stage 3", "300-DPI 비주얼·도면 & 클릭 버튼 UI 컴포넌트", "/zz37craft(d) 도면·화보 + 통일 내비바([목차][이전][다음][상세직행]) + OFL 한글 폰트"),
    ("Stage 4", "Dual Engine 결정론 동적 PDF 컴파일", "Track 1: ReportLab AcroForm(초고밀도 버튼·체크박스·위젯) | Track 2: Typst(ISO PDF/A+UA 내부점프)"),
    ("Stage 5", "다중 계층 북마크(/Outlines) & 크로스-뷰어 호환", "Acrobat·Chrome·Edge·Foxit·모바일 공통 ISO 32000 표준 /GoTo·/URI·AcroForm 어노테이션"),
    ("Stage 6", "장인 전수 링크·버튼·위젯 정량 QA", "zzcraft_dpdf_engine.py qa(/Link·/GoTo·/URI·/AcroForm·/Widget·/Outlines + NAV_GRAPH 0결함)"),
    ("Stage 7", "연동 패키지 출고 & 봉인", "result/[001]~[999] (동적 .pdf + NAV_GRAPH.json + 연동 에셋) + /zz36sota verify + /zz12dod 성적서"),
]

SOTA_STACK = [
    ("01. 초고밀도 버튼·AcroForm 엔진", "ReportLab (linkRect · linkURL · bookmarkPage · acroForm)", "BSD-3", "수백~수천 개 클릭 버튼 + 체크박스·입력란·서명 인터랙티브 위젯"),
    ("02. ISO PDF/A+UA 동적 마스터북", "Typst (--pdf-standard a-2a,ua-1 · #link(<dest>) · #outline)", "Apache-2.0", "전자태그 장기보존 PDF + 본문 내비바 양방향 내부 점프"),
    ("03. PDF 어노테이션·링크 후가공", "pypdf · pikepdf · qpdf (CLI 격리)", "BSD-3 / MPL-2.0 / Apache-2.0", "기존 PDF에 클릭 버튼·북마크·메타데이터 무손실 주입"),
    ("04. 300-DPI 도면·버튼 그래픽", "Matplotlib · Pillow · CairoSVG · /zz37craft(d)", "PSF / MIT / Apache-2.0", "선명한 도면·인포그래픽 및 일관된 클릭 버튼 UI 배지"),
    ("05. 한글 0-Tofu 오픈 폰트", "Noto Sans KR · Pretendard · NanumGothic", "SIL OFL 1.1", "버튼 라벨·폼 입력·북마크 한글 깨짐 0건 보장"),
    ("06. 전수 링크·위젯 정량 QA", "zzcraft_dpdf_engine.py qa (/Link·/GoTo·/URI·/Widget·NAV_GRAPH)", "PSF (Python stdlib)", "정적 PDF 위장 차단 · 깨진 타깃 0건 수학적 실측"),
]

DPDF_TYPES = {
    "interactive_catalog_pdf": "클릭형 멀티버튼 화보집·포트폴리오·제품 카탈로그 (ReportLab AcroForm 특화)",
    "engineering_masterbook_pdf": "KS A3/A4 공학·건축·로봇 마스터북 (목차↔모듈↔정식원도↔STL↔3대BOM 양방향 직행버튼)",
    "qc_checklist_form_pdf": "현장 검수·서명용 인터랙티브 AcroForm 체크박스·입력란·합격서명 PDF",
    "lecture_workbook_pdf": "강의 교재·동적 워크북 (슬라이드/영상/웹허브 외부 URI + 챕터 점프 + 복습 체크 위젯)",
}


def next_numbered_path(target_dir: pathlib.Path, slug: str, ext: str) -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max(
        [int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))],
        default=0,
    )
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz44craft_dpdf"
    return out_dir / f"[{mx + 1:03d}]_{clean}{ext}"


def inspect_dynamic_pdf(p: pathlib.Path) -> dict:
    data = p.read_bytes()
    if not data.startswith(b"%PDF-") or len(data) < 200:
        return {"ok": False, "detail": f"Invalid PDF header ({len(data):,} bytes)"}
    ver = data[:8].decode("ascii", errors="replace").strip()
    pages = len(re.findall(rb"/Type\s*/Page\b(?!s)", data))
    links = len(re.findall(rb"/Subtype\s*/Link\b", data))
    widgets = len(re.findall(rb"/Subtype\s*/Widget\b", data))
    gotos = len(re.findall(rb"/S\s*/GoTo\b|/Dest\s*\[", data))
    uris = len(re.findall(rb"/S\s*/URI\b", data))
    has_acro = b"/AcroForm" in data
    has_outlines = b"/Outlines" in data
    has_struct = b"/StructTreeRoot" in data
    interactive_cnt = links + widgets
    ok = interactive_cnt > 0
    tag_note = "DYNAMIC_OK" if ok else "STATIC_ONLY(클릭버튼/위젯 0건)"
    return {
        "ok": ok,
        "detail": (
            f"{tag_note} | {ver}, est_pages={pages}, links={links} (GoTo={gotos}, URI={uris}), "
            f"widgets={widgets}, AcroForm={has_acro}, Outlines={has_outlines}, Tagged={has_struct}, {len(data):,} bytes"
        ),
    }


def inspect_nav_graph(p: pathlib.Path) -> dict:
    try:
        obj = json.loads(p.read_text(encoding="utf-8"))
        nodes = obj.get("nodes", [])
        edges = obj.get("buttons", [])
        node_ids = {n.get("dest_id") for n in nodes if n.get("dest_id")}
        dangling = []
        ext_cnt = 0
        for e in edges:
            tgt = e.get("target", "")
            kind = e.get("kind", "internal")
            if kind == "external" or tgt.startswith(("http://", "https://")):
                ext_cnt += 1
            elif tgt not in node_ids:
                dangling.append(f"{e.get('from')}->{tgt}")
        ok = len(node_ids) > 0 and len(edges) > 0 and len(dangling) == 0
        extra = f", dangling={dangling[:3]}" if dangling else ""
        return {
            "ok": ok,
            "detail": f"NAV_GRAPH nodes={len(node_ids)}, buttons={len(edges)} (ext={ext_cnt}), dangling={len(dangling)}{extra}",
        }
    except Exception as e:
        return {"ok": False, "detail": f"Invalid NAV_GRAPH JSON: {e}"}


def cmd_pipeline(_args):
    print("=" * 102)
    print("  [ZZ-OS 44] /zz44craft(d.pdf) (= /zzcraft(d.pdf) | /zz장인정신(d.pdf) | /zz장인정신(d.pdf)_적용기법)")
    print("  전통 장인 7단계 동적 PDF(Dynamic Interactive PDF) 마스터 엔진 (v1.0 | /zzsota + /zzopensource)")
    print("=" * 102)
    print("  [역할 구분] /zz41craft(t) = 정적 문서·보고서 중심  vs  /zz44craft(d.pdf) = 버튼클릭·위젯 동적 PDF 중심")
    print("  [품질 목표] 클릭버튼·AcroForm·북마크 100% 실측 · 깨진 링크 0건 · 크로스뷰어 호환 · 불법복제 시비 0%")
    print("-" * 102)
    for sid, title, desc in STAGES:
        print(f"  [{sid}] {title}")
        print(f"           -> {desc}")
    print("-" * 102)
    print("  [빠른 실행]")
    print('   - 스택 조회 : python zzcraft_dpdf_engine.py stack')
    print('   - 명세 생성 : python zzcraft_dpdf_engine.py plan --task "<목표>" --type interactive_catalog_pdf --pages 24 --dir "<폴더>"')
    print('   - 정량 QA   : python zzcraft_dpdf_engine.py qa --dir "<산출물폴더>"')
    print('   - 이중 감사 : python zzcraft_dpdf_engine.py audit --dir "<폴더>"')
    print("=" * 102)


def cmd_stack(_args):
    print("=" * 102)
    print("  [ZZ-OS 44 /zz44craft(d.pdf) STACK] 6대 영역 최고급 $0 SOTA Permissive 오픈소스 동적 PDF 풀스택")
    print("=" * 102)
    for area, tools, lic, role in SOTA_STACK:
        print(f"  {area}")
        print(f"     • 엔진     : {tools}")
        print(f"     • 라이선스 : {lic}")
        print(f"     • 역할     : {role}")
    print("=" * 102)


def cmd_plan(args):
    tkey = args.type if args.type in DPDF_TYPES else "interactive_catalog_pdf"
    n_pages = max(2, min(500, int(args.pages)))
    nodes = [{"dest_id": "HOME_TOC", "page": 1, "title": "표지 및 인터랙티브 마스터 목차"}]
    buttons = []
    for pno in range(2, n_pages + 1):
        did = f"PAGE_{pno:03d}"
        nodes.append({"dest_id": did, "page": pno, "title": f"섹션/페이지 {pno:03d}"})
        buttons.append({"from": "HOME_TOC", "label": f"P.{pno:02d} 이동", "kind": "internal", "target": did})
        buttons.append({"from": did, "label": "목차로", "kind": "internal", "target": "HOME_TOC"})
        if pno > 2:
            buttons.append({"from": did, "label": "이전", "kind": "internal", "target": f"PAGE_{pno - 1:03d}"})
        if pno < n_pages:
            buttons.append({"from": did, "label": "다음", "kind": "internal", "target": f"PAGE_{pno + 1:03d}"})

    nav_graph = {
        "engine": "ZZ-OS [44] /zz44craft(d.pdf)",
        "task": args.task,
        "page_count": n_pages,
        "nodes": nodes,
        "buttons": buttons,
    }
    spec = {
        "engine": "ZZ-OS [44] /zz44craft(d.pdf) (=/zzcraft(d.pdf) | /zz장인정신(d.pdf))",
        "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "task": args.task,
        "dpdf_type": tkey,
        "dpdf_description": DPDF_TYPES[tkey],
        "paper_standard": args.paper,
        "page_count": n_pages,
        "planned_button_count": len(buttons),
        "primary_engines": ["ReportLab (AcroForm + High-Density Click Buttons)", "Typst (ISO PDF/A-2a + PDF/UA-1 Internal Links)"],
        "shield_engines": ["/zz36sota (/zzsota · /zz오픈탑)", "/zz19opensource (/zzopensource · /zz오픈소스)"],
        "quality_rules": [
            "실제 클릭 어노테이션(/Subtype /Link 또는 /Widget) 실측 > 0 (정적 PDF 위장 0%)",
            "NAV_GRAPH.json 깨진 타깃(dangling_dest) 0건 · 모든 페이지 [목차]/[이전]/[다음] 복귀 경로 완비",
            "Typst ISO PDF/A+UA 모드 시 page.header(/Artifact) 링크 배치 금지 — 본문 컨테이너에 배치",
            "Permissive 오픈소스·OFL 폰트 전용 · 크로스-뷰어(Acrobat/Chrome/Edge/모바일) 100% 호환",
        ],
        "stages": [{"id": s[0], "title": s[1], "spec": s[2], "status": "PENDING"} for s in STAGES],
    }

    if args.dir:
        td = pathlib.Path(args.dir).resolve()
        s_out = next_numbered_path(td, "craft_dpdf_spec", ".json")
        s_out.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n_out = next_numbered_path(td, "craft_dpdf_nav_graph", ".json")
        n_out.write_text(json.dumps(nav_graph, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("[ZZ-OS 44 /zz44craft(d.pdf) PLAN] 동적 PDF 설계 명세서 & 버튼 그래프 생성 완료:")
        print(f"  -> Spec JSON : {s_out} ({s_out.stat().st_size:,} bytes)")
        print(f"  -> Nav Graph : {n_out} ({n_out.stat().st_size:,} bytes, buttons={len(buttons)})")
    else:
        print(json.dumps(spec, ensure_ascii=False, indent=2))


def cmd_qa(args):
    root = pathlib.Path(args.dir).resolve()
    if not root.exists():
        print(f"[ERROR] 대상 폴더를 찾을 수 없습니다: {root}")
        sys.exit(1)

    pdfs = sorted(
        p for p in root.rglob("*.pdf")
        if p.is_file() and not any(part in {"node_modules", ".git", "__pycache__", ".venv"} for part in p.parts)
    )
    navs = sorted(
        p for p in root.rglob("*nav_graph*.json")
        if p.is_file() and not any(part in {"node_modules", ".git", "__pycache__", ".venv"} for part in p.parts)
    )

    passed = 0
    failed = 0
    print("=" * 102)
    print(f"  [ZZ-OS 44 /zz44craft(d.pdf) QA] 동적 PDF 클릭버튼·위젯·네비그래프 정량 실측 검사 — 대상: {root}")
    print("=" * 102)
    if not pdfs and not navs:
        print("  [INFO] 검사 대상 동적 PDF(.pdf) 또는 *nav_graph*.json 0건")
    for p in pdfs:
        res = inspect_dynamic_pdf(p)
        if res["ok"]:
            passed += 1
            badge = "PASS"
        else:
            failed += 1
            badge = "FAIL"
        print(f"  [{badge}] {str(p.relative_to(root)):<40} | {res['detail']}")
    for p in navs:
        res = inspect_nav_graph(p)
        if res["ok"]:
            passed += 1
            badge = "PASS"
        else:
            failed += 1
            badge = "FAIL"
        print(f"  [{badge}] {str(p.relative_to(root)):<40} | {res['detail']}")
    print("-" * 102)
    print(f"  [요약] 총 {len(pdfs) + len(navs)}건 | PASS: {passed} | FAIL: {failed}")
    print("=" * 102)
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
        description="ZZ-OS [44] /zz44craft(d.pdf) — Traditional Master-Craft Dynamic Interactive PDF Engine"
    )
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("pipeline", help="Show 7-stage craftsman Dynamic PDF pipeline")
    sub.add_parser("stack", help="Show 6-area $0 SOTA Permissive open-source Dynamic PDF stack")
    sub.add_parser("sbom", help="Print Clean-Room SBOM legal document")

    p_plan = sub.add_parser("plan", help="Generate DPDF_SPEC.json + bidirectional NAV_GRAPH.json")
    p_plan.add_argument("--task", required=True, help="Dynamic PDF task description")
    p_plan.add_argument("--type", default="interactive_catalog_pdf", choices=list(DPDF_TYPES.keys()), help="Dynamic PDF type")
    p_plan.add_argument("--paper", default="KS A3 Landscape", help="Paper size standard")
    p_plan.add_argument("--pages", type=int, default=20, help="Target page count")
    p_plan.add_argument("--dir", default="", help="Optional workspace directory to save Zero-Overwrite JSONs")

    p_qa = sub.add_parser("qa", help="Quantitative inspection of Dynamic PDF links/widgets & NAV_GRAPH")
    p_qa.add_argument("--dir", default=".", help="Directory containing Dynamic PDF outputs")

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
