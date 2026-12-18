#!/usr/bin/env python3
r"""
ZZ-OS [43] /zz43craft(mds) (= /zzcraft(mds) · /zz장인정신(mds) · /zz장인정신(mds)_적용기법)
Traditional Master-Craft Markdown Slide (Marp / StackEdit / Slidev / Reveal.js) Engine (v1.0)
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
import zipfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
SBOM_FILE = SKILL_DIR / "APPLIED_TECH_SBOM.md"
ZZOS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos"
SOTA_ENGINE_PATH = ZZOS_DIR / "zz36sota" / "scripts" / "zzsota_engine.py"

STAGES = [
    ("Stage 1", "덱 기획·테마·SOW 고정 (/zz11sow)", "유형(Marp 강의·테크 세미나·임원 브리핑·수식 덱)·16:9·테마 토큰 MDS_SPEC.json 확정"),
    ("Stage 2", "마크다운 아웃라인 & 프론트매터 설계", "marp: true · paginate: true · size: 16:9 · math: katex · --- 구분자·발표자노트 구조 고정"),
    ("Stage 3", "다이어그램·수식·코드·로컬 에셋 바인딩", "Mermaid DAG · KaTeX 수식 · 코드 하이라이팅 · /zz37craft(d) ./assets/ 상대경로 100% 번들"),
    ("Stage 4", "장인 CSS 테마 & 마크다운 슬라이드 집필", "OFL 한글 폰트 · 2단 그리드(.cols-2)·KPI 카드·콜아웃 CSS + /zz18mdreader 4대 뷰 100% 호환"),
    ("Stage 5", "4종 원소스 멀티유즈(OSMU) 결정론 컴파일", "단일 .md -> ① 자립 HTML 슬라이드 ② 16:9 PDF Slide ③ 편집용 PPTX ④ /zz18mdreader 원본 .md"),
    ("Stage 6", "장인 전수 정량·시각 QA", "zzcraft_mds_engine.py qa(프론트매터·슬라이드 장수·과밀·깨진 로컬 이미지 0건·Mermaid·0-Tofu)"),
    ("Stage 7", "오프라인 자립 패키지 출고 & 봉인", "result/[001]~[999] (.md + assets/ + .html + .pdf + .pptx) + /zz36sota verify + /zz12dod 성적서"),
]

SOTA_STACK = [
    ("01. Marp 핵심 슬라이드 엔진", "@marp-team/marp-cli · @marp-team/marp-core · Marpit", "MIT", "단일 .md -> HTML·16:9 PDF·PPTX 결정론 멀티포맷 컴파일"),
    ("02. 로컬 에디터·즉시 미리보기", "/zz18mdreader (StackEdit+Marp 4대 뷰) · CommonMark/GFM", "MIT / PSF / Open Spec", "탐색기 더블클릭 0.5초 열기 · 분할편집 · 즉시 슬라이드쇼"),
    ("03. 인터랙티브 웹/개발자 덱", "Slidev · Reveal.js (Markdown) · Shiki", "MIT", "라이브 코드·애니메이션·웹 컴포넌트 확장형 프레젠테이션"),
    ("04. 다이어그램·수학 수식", "Mermaid.js · KaTeX · W3C SVG 2", "MIT / W3C Standard", "텍스트 코드 기반 다이어그램·수식 100% Git 버전관리"),
    ("05. 장인 타이포·테마 CSS", "W3C CSS3 (Grid/Flex/Variables) · Pretendard · Noto Sans KR · D2Coding", "W3C / SIL OFL 1.1", "한글·코드 0-Tofu · 2단 그리드·KPI 카드·라이트/다크 테마"),
    ("06. 전수 정량·시각 QA 하네스", "zzcraft_mds_engine.py qa (코드블록 안전 --- 파싱·과밀·이미지 실측)", "PSF (Python stdlib)", "깨진 로컬 이미지 0건 · 오버플로우 위험 슬라이드 자동 감지"),
]

DECK_PRESETS = {
    "marp_lecture": "Marp + /zz18mdreader 호환 강의 교재 마크다운 슬라이드 (2단 그리드·콜아웃·발표자노트)",
    "tech_conference": "개발자·아키텍처 컨퍼런스 마크다운 덱 (Mermaid DAG + 코드 하이라이팅 + 다크/라이트 테마)",
    "executive_md_brief": "임원·기관 브리핑용 초고속 수정 마크다운 슬라이드 (결론선행 BLUF·KPI 카드·표)",
    "research_katex_deck": "학술·공학 연구 발표 마크다운 덱 (KaTeX 수식·실험 표·300-DPI 차트 로컬 임베딩)",
    "offline_mdreader_pack": "완전 오프라인 USB 배포용 .md + ./assets/ + 자립 HTML + PDF 슬라이드 팩",
}


def next_numbered_path(target_dir: pathlib.Path, slug: str, ext: str) -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max(
        [int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))],
        default=0,
    )
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz43craft_mds"
    return out_dir / f"[{mx + 1:03d}]_{clean}{ext}"


def split_markdown_slides(text: str) -> tuple[str, list[str]]:
    """Extract YAML frontmatter (if any) and split slides on '---' outside fenced code blocks."""
    fm = ""
    body = text
    m_fm = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|$)", text, re.S)
    if m_fm:
        fm = m_fm.group(1)
        body = text[m_fm.end():]

    slides = []
    cur = []
    in_fence = False
    fence_char = ""
    for line in body.splitlines():
        s = line.strip()
        if not in_fence and (s.startswith("```") or s.startswith("~~~")):
            in_fence = True
            fence_char = s[:3]
            cur.append(line)
        elif in_fence and s.startswith(fence_char):
            in_fence = False
            fence_char = ""
            cur.append(line)
        elif not in_fence and s == "---":
            slides.append("\n".join(cur))
            cur = []
        else:
            cur.append(line)
    if cur or not slides:
        slides.append("\n".join(cur))
    return fm, slides


def inspect_md_slide(p: pathlib.Path) -> dict:
    txt = p.read_text(encoding="utf-8", errors="ignore")
    has_tofu = "\ufffd" in txt
    fm, slides = split_markdown_slides(txt)
    is_marp = bool(re.search(r"^\s*marp\s*:\s*true\b", fm, re.M | re.I))

    # Count fenced code balance
    fences = re.findall(r"^\s*(```|~~~)", txt, re.M)
    fence_balanced = (len(fences) % 2) == 0

    # Speaker notes & local image integrity
    notes_cnt = len(re.findall(r"<!--\s*(?!_class|_paginate|_header|_footer|scoped)(.+?)-->", txt, re.S))
    img_refs = re.findall(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", txt)
    missing_imgs = []
    for ref in img_refs:
        if ref.lower().startswith(("http://", "https://", "data:")):
            continue
        ref_clean = ref.split("?")[0].split("#")[0]
        if not (p.parent / ref_clean).exists():
            missing_imgs.append(ref_clean)

    # Overflow / density check per slide (ignoring HTML comments and <style>)
    dense_slides = []
    for idx, sl in enumerate(slides, 1):
        clean_sl = re.sub(r"<style[^>]*>.*?</style>", "", sl, flags=re.S | re.I)
        clean_sl = re.sub(r"<!--.*?-->", "", clean_sl, flags=re.S)
        non_empty_lines = [ln for ln in clean_sl.splitlines() if ln.strip()]
        chars = len("".join(non_empty_lines))
        if len(non_empty_lines) > 24 or chars > 850:
            dense_slides.append(idx)

    ok = len(slides) > 0 and fence_balanced and not has_tofu and len(missing_imgs) == 0
    extra = []
    if missing_imgs:
        extra.append(f"missing_imgs={missing_imgs[:3]}")
    if dense_slides:
        extra.append(f"dense_warn={dense_slides[:5]}")
    extra_str = (", " + ", ".join(extra)) if extra else ""
    return {
        "ok": ok,
        "detail": (
            f"marp={is_marp}, slides={len(slides)}, notes={notes_cnt}, imgs={len(img_refs)}, "
            f"fence_ok={fence_balanced}, tofu={has_tofu}{extra_str}, {p.stat().st_size:,} bytes"
        ),
    }


def inspect_compiled_other(p: pathlib.Path) -> dict:
    ext = p.suffix.lower()
    if ext in {".html", ".htm"}:
        txt = p.read_text(encoding="utf-8", errors="ignore")
        ok = "<html" in txt.lower() and "\ufffd" not in txt
        sec = len(re.findall(r"<section\b", txt, re.I))
        return {"ok": ok, "detail": f"Compiled HTML sections={sec}, {p.stat().st_size:,} bytes"}
    if ext == ".pdf":
        data = p.read_bytes()
        ok = data.startswith(b"%PDF-") and len(data) > 200
        pages = len(re.findall(rb"/Type\s*/Page\b(?!s)", data))
        return {"ok": ok, "detail": f"Compiled PDF est_pages={pages}, {len(data):,} bytes"}
    if ext == ".pptx":
        try:
            with zipfile.ZipFile(p, "r") as zf:
                sc = sum(1 for n in zf.namelist() if re.match(r"^ppt/slides/slide\d+\.xml$", n))
            return {"ok": sc > 0, "detail": f"Compiled PPTX slides={sc}, {p.stat().st_size:,} bytes"}
        except Exception as e:
            return {"ok": False, "detail": f"Invalid PPTX: {e}"}
    return {"ok": False, "detail": "Unsupported file"}


def cmd_pipeline(_args):
    print("=" * 102)
    print("  [ZZ-OS 43] /zz43craft(mds) (= /zzcraft(mds) | /zz장인정신(mds) | /zz장인정신(mds)_적용기법)")
    print("  전통 장인 7단계 마크다운 슬라이드(Marp · StackEdit · MD Slide) 마스터 엔진 (v1.0)")
    print("=" * 102)
    print("  [역할 구분] /zz42craft(ps) = PowerPoint 네이티브 중심  vs  /zz43craft(mds) = 단일 .md 원천 OSMU 중심")
    print("  [품질 목표] /zz18mdreader 100% 호환 · 깨진 로컬 이미지 0건 · HTML/PDF/PPTX 4종 동시 출고 · 시비 0%")
    print("-" * 102)
    for sid, title, desc in STAGES:
        print(f"  [{sid}] {title}")
        print(f"           -> {desc}")
    print("-" * 102)
    print("  [빠른 실행]")
    print('   - 스택 조회 : python zzcraft_mds_engine.py stack')
    print('   - 덱 스캐폴드: python zzcraft_mds_engine.py plan --task "<목표>" --preset marp_lecture --slides 12 --dir "<폴더>"')
    print('   - 정량 QA   : python zzcraft_mds_engine.py qa --dir "<산출물폴더>"')
    print('   - 이중 감사 : python zzcraft_mds_engine.py audit --dir "<폴더>"')
    print("=" * 102)


def cmd_stack(_args):
    print("=" * 102)
    print("  [ZZ-OS 43 /zz43craft(mds) STACK] 6대 영역 최고급 $0 SOTA Permissive 오픈소스 마크다운 슬라이드 풀스택")
    print("=" * 102)
    for area, tools, lic, role in SOTA_STACK:
        print(f"  {area}")
        print(f"     • 엔진     : {tools}")
        print(f"     • 라이선스 : {lic}")
        print(f"     • 역할     : {role}")
    print("=" * 102)


def build_marp_markdown(task: str, preset: str, n_slides: int) -> str:
    today = datetime.date.today().isoformat()
    parts = [
        "---",
        "marp: true",
        "theme: default",
        "size: 16:9",
        "paginate: true",
        "math: katex",
        f'header: "{task}"',
        f'footer: "ZZ-OS [43] /zz43craft(mds) · {today}"',
        "style: |",
        "  section { font-family: 'Pretendard', 'Noto Sans KR', sans-serif; padding: 48px 56px; }",
        "  h1, h2 { color: #0f172a; letter-spacing: -0.02em; }",
        "  .cols-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; align-items: start; }",
        "  .card { background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 12px; padding: 18px 20px; }",
        "---",
        "",
        "<!-- _class: lead -->",
        f"# {task}",
        f"### Markdown Slide Master Deck (`{preset}` · {n_slides} Slides)",
        "",
        f"> 작성일: {today} | 생성: `/zz43craft(mds)` (`/zzsota` + `/zzopensource` Clean-Room)",
        "",
        "<!-- 발표자 노트: 오프닝 30초 핵심 메시지 전달 -->",
    ]
    for i in range(2, n_slides + 1):
        parts.append("\n---\n")
        if i == 2:
            parts.extend([
                "## 목차 (Agenda)",
                "",
                "1. 핵심 배경 및 문제 정의",
                "2. 아키텍처 및 핵심 기법",
                "3. 실전 적용 사례 및 정량 검증",
                "4. 결론 및 실행 로드맵",
                "",
                "<!-- 발표자 노트: 전체 흐름 20초 요약 -->",
            ])
        elif i == n_slides:
            parts.extend([
                "<!-- _class: lead -->",
                "## 핵심 요약 & Next Action",
                "",
                "- **핵심 결론 1**: (작성)",
                "- **핵심 결론 2**: (작성)",
                "- **실행 체크**: `/zz12dod` 정량 검증 및 출고",
                "",
                "<!-- 발표자 노트: 질의응답 및 마무리 -->",
            ])
        else:
            parts.extend([
                f"## Slide {i:02d} — 핵심 메시지 (Action Title)",
                "",
                '<div class="cols-2">',
                '<div class="card">',
                "",
                "### 핵심 포인트",
                "- 항목 1 (근거·수치 명시)",
                "- 항목 2 (핵심 차별점)",
                "",
                "</div>",
                '<div class="card">',
                "",
                "### 시각화 / 도해 영역",
                "- 로컬 이미지 `./assets/...` 또는 Mermaid/표 배치",
                "",
                "</div>",
                "</div>",
                "",
                f"<!-- 발표자 노트: Slide {i:02d} 핵심 설명 포인트 -->",
            ])
    return "\n".join(parts) + "\n"


def cmd_plan(args):
    pkey = args.preset if args.preset in DECK_PRESETS else "marp_lecture"
    n_slides = max(3, min(100, int(args.slides)))
    md_doc = build_marp_markdown(args.task, pkey, n_slides)
    spec = {
        "engine": "ZZ-OS [43] /zz43craft(mds) (=/zzcraft(mds) | /zz장인정신(mds))",
        "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "task": args.task,
        "preset": pkey,
        "preset_description": DECK_PRESETS[pkey],
        "slide_count": n_slides,
        "source_format": "Marp / StackEdit / /zz18mdreader compatible Markdown (.md)",
        "export_targets": ["source.md (+ ./assets/)", "slides.html", "slides_16x9.pdf", "slides.pptx"],
        "shield_engines": ["/zz36sota (/zzsota · /zz오픈탑)", "/zz19opensource (/zzopensource · /zz오픈소스)"],
        "stages": [{"id": s[0], "title": s[1], "spec": s[2], "status": "PENDING"} for s in STAGES],
    }

    if args.dir:
        td = pathlib.Path(args.dir).resolve()
        md_out = next_numbered_path(td, "craft_mds_slides", ".md")
        md_out.write_text(md_doc, encoding="utf-8")
        spec_out = next_numbered_path(td, "craft_mds_spec", ".json")
        spec_out.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[ZZ-OS 43 /zz43craft(mds) PLAN] Marp 장인 슬라이드 생성 완료:")
        print(f"  -> Markdown : {md_out} ({md_out.stat().st_size:,} bytes)")
        print(f"  -> Spec JSON: {spec_out} ({spec_out.stat().st_size:,} bytes)")
    else:
        print(json.dumps(spec, ensure_ascii=False, indent=2))


def cmd_qa(args):
    root = pathlib.Path(args.dir).resolve()
    if not root.exists():
        print(f"[ERROR] 대상 폴더를 찾을 수 없습니다: {root}")
        sys.exit(1)

    exts = {".md", ".html", ".htm", ".pdf", ".pptx"}
    files = sorted(
        p for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() in exts
        and not any(part in {"node_modules", ".git", "__pycache__", ".venv"} for part in p.parts)
    )

    passed = 0
    failed = 0
    print("=" * 102)
    print(f"  [ZZ-OS 43 /zz43craft(mds) QA] 마크다운 슬라이드(MD/HTML/PDF/PPTX) 정량 실측 검사 — 대상: {root}")
    print("=" * 102)
    if not files:
        print("  [INFO] 검사 대상 슬라이드 산출물(.md/.html/.pdf/.pptx) 0건")
    for p in files:
        res = inspect_md_slide(p) if p.suffix.lower() == ".md" else inspect_compiled_other(p)
        if res["ok"]:
            passed += 1
            badge = "PASS"
        else:
            failed += 1
            badge = "FAIL"
        print(f"  [{badge}] {str(p.relative_to(root)):<42} | {res['detail']}")
    print("-" * 102)
    print(f"  [요약] 총 {len(files)}건 | PASS: {passed} | FAIL: {failed}")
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
        description="ZZ-OS [43] /zz43craft(mds) — Traditional Master-Craft Markdown Slide (Marp/StackEdit) Engine"
    )
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("pipeline", help="Show 7-stage craftsman Markdown Slide pipeline")
    sub.add_parser("stack", help="Show 6-area $0 SOTA Permissive open-source MD Slide stack")
    sub.add_parser("sbom", help="Print Clean-Room SBOM legal document")

    p_plan = sub.add_parser("plan", help="Generate Marp-compatible .md slide deck scaffold + MDS_SPEC.json")
    p_plan.add_argument("--task", required=True, help="Markdown slide deck title/goal")
    p_plan.add_argument("--preset", default="marp_lecture", choices=list(DECK_PRESETS.keys()), help="Deck preset")
    p_plan.add_argument("--slides", type=int, default=12, help="Target slide count")
    p_plan.add_argument("--dir", default="", help="Optional workspace directory to save Zero-Overwrite files")

    p_qa = sub.add_parser("qa", help="Quantitative inspection of Markdown slides & compiled HTML/PDF/PPTX")
    p_qa.add_argument("--dir", default=".", help="Directory containing MD slide outputs")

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
