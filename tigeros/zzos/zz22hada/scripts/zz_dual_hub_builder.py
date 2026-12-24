#!/usr/bin/env python3
"""
TigerOS v3.0 Universal Dual-Display Studio Builder (Shared across m, webapp, t, ps, mds, d.pdf, d.html).
Generates zero-CDN, single-file interactive Dual-Display (Top Input + Left DIRECT / Right CRAFT + Fullscreen)
ready for 2027 3-Stage Online Launch (ModuAI -> AWS zzarchive.kr -> YouTube).
Pure Python 3 stdlib ($0, Clean-Room PSF).
"""
import argparse
import html
import json
import pathlib
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DOMAIN_PRESETS = {
    "m": ("음악·작곡·6-Stem 마스터링", "EBU R128 -14 LUFS · 6-Stem 분리 · MIDI 전사", "BPM / 조성 / 믹싱 밸런스"),
    "webapp": ("반응형 웹·PWA·풀스택 앱", "외부 CDN 0건 · Playwright 콘솔에러 0건", "컴포넌트 / 상태관리 / 반응형 브레이크포인트"),
    "t": ("HWPX·DOCX·ISO PDF/A 문서 조판", "Zero-Drift · 0-Tofu 한글 출판 품질", "여백 / 폰트 / 표·각주·목차 정밀 제어"),
    "ps": ("100% 수정가능 네이티브 PPTX 슬라이드", "텍스트 겹침 0건 · 차트·발표자 노트", "레이아웃 그리드 / 슬라이드 마스터 / 타이포"),
    "mds": ("단일 마크다운 4종 멀티포맷 컴파일", "MD -> Marp·HTML·PDF·PPTX 원소스 멀티유즈", "테마 토큰 / 페이지 분할 / 내보내기 포맷"),
    "d.pdf": ("버튼 클릭·AcroForm 동적 인터랙티브 PDF", "다중 북마크 양방향 이동 · 폼 검증", "북마크 맵 / 인터랙션 버튼 / 인쇄 프로파일"),
    "d.html": ("자립형 동적 HTML 허브 (+ 선택적 Supabase)", "외부 CDN 0건 · localStorage + RLS 보안", "라우트 버튼맵 / 모달·전체화면 / DB 스키마"),
}

TPL_PATH = pathlib.Path(__file__).resolve().parents[2] / "zz50skillcreator" / "references" / "DUAL_DISPLAY_TEMPLATE.html"


def main():
    ap = argparse.ArgumentParser(description="TigerOS v3.0 Universal Dual-Display Studio Builder")
    ap.add_argument("action", choices=["build", "list", "status"], default="status", nargs="?")
    ap.add_argument("--domain", choices=list(DOMAIN_PRESETS.keys()), default="webapp")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--title", default="")
    args = ap.parse_args()

    if args.action == "list":
        for k, v in DOMAIN_PRESETS.items():
            print(f"  {k:<8} | {v[0]} — {v[1]}")
        return 0
    if args.action == "status":
        print(json.dumps({"engine": "zz_dual_hub_builder", "domains": list(DOMAIN_PRESETS.keys()), "status": "PASS"}, ensure_ascii=False))
        return 0

    label, qa_line, craft_line = DOMAIN_PRESETS[args.domain]
    title = args.title.strip() or f"TigerOS v3.0 ({args.domain}) {label} Dual-Display 스튜디오"
    tpl = TPL_PATH.read_text(encoding="utf-8")
    out_html = tpl.replace("{{TITLE}}", html.escape(title)).replace(
        "{{DEFAULT_PROMPT}}", f"[{args.domain}] {label} — {qa_line} | 장인제어: {craft_line}"
    )
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "index.html"
    target.write_text(out_html, encoding="utf-8")
    print(f"[OK] ({args.domain}) Dual-Display 웹앱 생성 완료: {target} ({len(out_html):,} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
