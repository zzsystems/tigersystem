#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS [60] /zz60smartresearch (= /zzsmartresearch · /zz스마트리서치 · /zz스마트리서치_적용기법)
Pure Universal $0 Unlimited Deep Research Studio Engine (Clean-Room SOTA · Zero Paid Lock-in).
"""
from __future__ import annotations
import argparse
import json
import pathlib
import shutil
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
CORE_ENGINE = SCRIPTS_DIR / "deepresearch_engine.py"
WEBAPP_TPL = SCRIPTS_DIR / "zzsmartresearch_webapp.html"
BAT_TPL = SCRIPTS_DIR / "실행_무제한딥리서치.bat"
SBOM_SRC = SKILL_DIR / "APPLIED_TECH_SBOM.md"

TECHNIQUES_14 = [
    ("R01", "2-Pane Clean-Room 계획·실시간 3열 칩 UI", "수정 가능 4단계 연구계획 + 로컬 PDF/MD/TXT 첨부 + 접힘형 '생각하는 과정 표시'(3열 칩 + ✦ 스트림)"),
    ("R02", "10축 단문 병렬 직접URL 뉴스 수집", "2~4단어 단문 병렬 Bing News RSS(en-US/ko-KR) + url= 직접 퍼블리셔 언래핑(래퍼 0건)"),
    ("R03", "도메인 다양성 3-Pass 상한제", "Pass 0(전 검색축 1석 보장) + Pass 1(학술/GitHub/위키/테크 쿼터) + Pass 2(일반 2건·애그리게이터 1건) -> 100~140+ 고유도메인"),
    ("R04", "엔티티 기반 Round 3 재귀 추적", "1~2라운드 발견 핵심 엔티티 상위 8종 자동 추출 -> 8축 후속 단문 병렬 재귀 탐색"),
    ("R05", "Wikimedia 규정 준수 UA & 8대 공개 학술/오픈소스 채널", "OpenAlex(CC0)·CrossRef·arXiv·Europe PMC·GitHub Public API·HN Algolia·Wikipedia/Wikidata 규정 UA"),
    ("R06", "85페이지 병렬 Full-Text HTML/PDF 원문 정독기", "유료 페이월 제외 공개 HTML/PDF 85페이지 병렬 정독(BeautifulSoup4[MIT] + UTF-8/CP949/EUC-KR + PyMuPDF)"),
    ("R07", "6대 정량 팩트 채굴 & 다중 도메인 교차/상충 검증", "투자·비율·출하·공학·TCO·표준 6대 지표 추출 + 복수 도메인 교차검증 및 상충·양면 검증 자동 분류"),
    ("R08", "한국어 팩트 요약 소화 (digest_fact_ko)", "영문 원문 정량 팩트의 숫자·일자·엔티티를 100% 보존하며 자연스러운 한국어 진단문으로 변환"),
    ("R09", "무보일러플레이트 10장 컨설팅 본문 합성", "10개 장별 고유 논지·근거·스펙트럼·시사점 전개로 반복 문장(보일러플레이트) 0건"),
    ("R10", "A++ 정확도 자가검증 인장 (Accuracy Seal)", "깨진 각주 0건·최신성(%)·교차/상충 팩트 수·AI 클리셰 0점 실시간 감사 인장 표시"),
    ("R11", "Zero-CDN 벡터 SVG 4종 & 구조화 표 6종", "5계층 아키텍처·멀티소스·시계열·6대팩트 SVG 4종 + 엔티티/한-글로벌/44팩트/스펙트럼/10축/X10THINK 표 6종"),
    ("R12", "/zz58humanprompt 5대 코드 & AI 티 0점 감사", "KILLCRITIC·X10THINK·/HUMAN·ALT3·ELI10 통합 + 12대 AI 클리셰 진단기 및 원클릭 /HUMAN 순화"),
    ("R13", "1클릭 MD · 무헤더 A4 PDF · 5종 출판", "[⬇ MD] / [⬇ PDF](--no-pdf-header-footer 0-Tofu) + HTML + 16:9 슬라이드 + JSON + 깨끗한 단일앱 추출"),
    ("R14", "Dual-Mode 0-에러 자립 & 선택적 LLM 확장", "로컬 서버(12초 완주) + 정적 file:// 모두 콘솔 에러 0건 · 기본 $0 위에 Ollama/외부 AI 선택 병합"),
]


def cmd_info(_args):
    print("=" * 92)
    print("  [ZZ-OS 60] /zz60smartresearch (= /zzsmartresearch · /zz스마트리서치 · /zz스마트리서치_적용기법)")
    print("  Pure Universal $0 Unlimited Deep Research Studio (14 Techniques · D01~D04 95.6% vs Gemini)")
    print("=" * 92)
    print(f"  Skill Dir   : {SKILL_DIR}")
    print(f"  Core Engine : {CORE_ENGINE.name} ({CORE_ENGINE.stat().st_size:,} bytes)" if CORE_ENGINE.exists() else "  Core Engine : MISSING")
    print(f"  WebApp Core : {WEBAPP_TPL.name} ({WEBAPP_TPL.stat().st_size:,} bytes, Zero-CDN)" if WEBAPP_TPL.exists() else "  WebApp Core : MISSING")
    print("  Subcommands : info | techniques | scaffold --dir <path> | serve | run | audit | verify")
    print("=" * 92)


def cmd_techniques(_args):
    print("=" * 92)
    print("  [/zzsmartresearch] 무손실 탑재 14대 핵심 기법 일람 ($0 Clean-Room SOTA)")
    print("=" * 92)
    for rid, name, desc in TECHNIQUES_14:
        print(f"  {rid}. {name}")
        print(f"      -> {desc}")
    print("=" * 92)


def cmd_scaffold(args):
    out = pathlib.Path(args.dir).resolve()
    app_dir = out / "app"
    app_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(WEBAPP_TPL, app_dir / "index.html")
    shutil.copy2(CORE_ENGINE, app_dir / "deepresearch_engine.py")
    shutil.copy2(BAT_TPL, app_dir / "실행_무제한딥리서치.bat")
    shutil.copy2(SBOM_SRC, app_dir / "APPLIED_TECH_SBOM.md")
    print(f"[SCAFFOLD OK] Universal zzDeepResearch Studio v5.0 deployed to: {app_dir}")
    print(f"  - WebApp (Zero-CDN) : {app_dir / 'index.html'}")
    print(f"  - Local Server CLI  : {app_dir / 'deepresearch_engine.py'}")
    print(f"  - 1-Click Launcher  : {app_dir / '실행_무제한딥리서치.bat'}")


def cmd_verify(_args):
    required = [
        SKILL_DIR / "SKILL.md",
        SKILL_DIR / "meta.json",
        SBOM_SRC,
        SKILL_DIR / "references" / "DETAIL_GUIDE.md",
        SKILL_DIR / "references" / "GRAPH_SPEC.json",
        SKILL_DIR / "evals" / "evals.json",
        CORE_ENGINE,
        WEBAPP_TPL,
        BAT_TPL,
    ]
    missing = [str(p) for p in required if not p.exists()]
    py_txt = CORE_ENGINE.read_text(encoding="utf-8") if CORE_ENGINE.exists() else ""
    html_txt = WEBAPP_TPL.read_text(encoding="utf-8") if WEBAPP_TPL.exists() else ""
    checks = {
        "all_required_files_exist": len(missing) == 0,
        "missing": missing,
        "has_10axis_ontology": "build_10_axis_ontology" in py_txt and "short_news_queries" in py_txt,
        "has_fulltext_85_reader": "extract_page_fulltext" in py_txt and "decode_smart" in py_txt,
        "has_6class_fact_corroborator": "extract_quant_facts" in py_txt and "digest_fact_ko" in py_txt,
        "has_accuracy_seal_app": "verify_citation_integrity" in py_txt and "A++ (최고 정밀)" in py_txt,
        "has_wiki_compliant_ua": "WIKI_UA" in py_txt,
        "has_headerless_pdf": "--no-pdf-header-footer" in py_txt,
        "has_zero_cdn_webapp": ("https://cdn" not in html_txt.lower()) and ("INITIAL_CLEAN_HTML" in html_txt),
        "has_1click_md_pdf_ui": ('id="btnDlMd"' in html_txt) and ('id="btnDlPdf"' in html_txt),
        "has_4_svgs_and_tables": ("svgFactRadar" in html_txt) and ("spectrumTable" in html_txt) and ("axisTable" in html_txt),
        "webapp_bytes": WEBAPP_TPL.stat().st_size if WEBAPP_TPL.exists() else 0,
        "engine_bytes": CORE_ENGINE.stat().st_size if CORE_ENGINE.exists() else 0,
        "techniques_count": len(TECHNIQUES_14),
    }
    print(json.dumps(checks, ensure_ascii=False, indent=2))
    ok = all(v is True for k, v in checks.items() if k.startswith(("all_", "has_")))
    if not ok:
        sys.exit(1)


def delegate_core(subcmd: str, extra: list[str]):
    """Delegate serve / run / audit directly to core deepresearch_engine.py using temporary/bundled webapp."""
    if subcmd == "serve":
        # Ensure index.html sits alongside deepresearch_engine.py inside scripts/ when served directly
        idx = SCRIPTS_DIR / "index.html"
        if not idx.exists() or idx.stat().st_size != WEBAPP_TPL.stat().st_size:
            shutil.copy2(WEBAPP_TPL, idx)
    cmd = [sys.executable, str(CORE_ENGINE), subcmd, *extra]
    sys.exit(subprocess.call(cmd))


def main():
    if len(sys.argv) >= 2 and sys.argv[1] in ("serve", "run", "audit"):
        delegate_core(sys.argv[1], sys.argv[2:])
        return

    ap = argparse.ArgumentParser(description="ZZ-OS [60] /zzsmartresearch Universal Deep Research Engine")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("info")
    sub.add_parser("techniques")
    p_sc = sub.add_parser("scaffold")
    p_sc.add_argument("--dir", required=True)
    sub.add_parser("verify")

    args = ap.parse_args()
    if args.cmd == "techniques":
        cmd_techniques(args)
    elif args.cmd == "scaffold":
        cmd_scaffold(args)
    elif args.cmd == "verify":
        cmd_verify(args)
    else:
        cmd_info(args)


if __name__ == "__main__":
    main()
