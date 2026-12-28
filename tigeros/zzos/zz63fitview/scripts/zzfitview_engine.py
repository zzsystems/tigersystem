#!/usr/bin/env python3
"""
ZZ-OS [63] /zz63fitview (= /zzfitview · /zz시인성 · /zz시인성_적용기법)
1-Screen Zero-Scroll Viewport Fit & WCAG AAA Legibility Engine (v1.0)
=====================================================================
- Pure Python 3 stdlib ($0.00 · Clean-Room PSF-2.0 · W3C CSS3/HTML5 · WCAG 2.1 AAA)
- Priority 1: Zero downward scroll overflow on desktop viewports (1280x720 ~ 1920x1080) with generous margins
- Priority 2: High legibility Korean font stack, readable font floor (>=13px labels, >=15px body), AAA contrast, live controls

Subcommands:
  audit   Score any HTML file (0~100) for 1-screen fit, tiny font violations, low-contrast colors, dark bg, and typography
  inject  Safely back up and inject FitView CSS + live typography/contrast switcher into any HTML file
  verify  Run self-check on sample markup
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import shutil
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FITVIEW_MARKER = "<!-- ZZ-FITVIEW-V1 -->"

FITVIEW_CSS_BLOCK = """<!-- ZZ-FITVIEW-V1 -->
<style id="zz-fitview-style">
  :root {
    --fv-scale: 1;
    --fv-font-sans: "Pretendard Variable", "Pretendard", "SUIT", "Noto Sans KR", "Apple SD Gothic Neo", "Malgun Gothic", -apple-system, sans-serif;
    --fv-font-serif: "Noto Serif KR", "Batang", "AppleMyungjo", Georgia, serif;
    --fv-font-mono: "D2Coding", "JetBrains Mono", Consolas, monospace;
    --fv-ink: #111827;
    --fv-ink-sub: #374151;
  }
  html {
    font-size: calc(16px * var(--fv-scale));
  }
  body {
    font-family: var(--fv-font-sans);
    color: var(--fv-ink);
    font-variant-numeric: tabular-nums;
    text-rendering: optimizeLegibility;
  }
  body.fv-serif { font-family: var(--fv-font-serif) !important; }
  body.fv-hc {
    --ink: #000000 !important;
    --ink-2: #1f2937 !important;
    --ink-3: #374151 !important;
    --border: #6b7280 !important;
    --border-soft: #9ca3af !important;
    color: #000000 !important;
  }
  .fv-dock {
    position: fixed;
    right: 16px;
    bottom: 14px;
    z-index: 9999;
    display: inline-flex;
    align-items: center;
    gap: 4px;
    background: rgba(255, 255, 255, 0.96);
    border: 1.5px solid #cbd5e1;
    border-radius: 999px;
    padding: 4px 8px;
    box-shadow: 0 4px 16px rgba(15, 23, 42, 0.12);
    font-family: var(--fv-font-sans);
  }
  .fv-btn {
    border: none;
    background: transparent;
    color: #1f2937;
    font-size: 13px;
    font-weight: 700;
    padding: 4px 9px;
    border-radius: 999px;
    cursor: pointer;
  }
  .fv-btn:hover { background: #f1f5f9; }
  .fv-btn.on { background: #1a73e8; color: #ffffff; }
  @media print { .fv-dock { display: none !important; } }
</style>"""

FITVIEW_WIDGET_HTML = """
<div class="fv-dock" id="zzFitviewDock" role="region" aria-label="시인성 조절">
  <button type="button" class="fv-btn on" data-fv-size="1" onclick="zzFvScale(1,this)">가</button>
  <button type="button" class="fv-btn" data-fv-size="1.08" onclick="zzFvScale(1.08,this)">가+</button>
  <button type="button" class="fv-btn" data-fv-size="1.16" onclick="zzFvScale(1.16,this)">특대</button>
  <button type="button" class="fv-btn" id="zzFvFontBtn" onclick="zzFvFont()">명조</button>
  <button type="button" class="fv-btn" id="zzFvHcBtn" onclick="zzFvHc()">고대비</button>
</div>
<script id="zz-fitview-script">
  function zzFvScale(s, btn) {
    document.documentElement.style.setProperty("--fv-scale", String(s));
    document.querySelectorAll("[data-fv-size]").forEach(b => b.classList.remove("on"));
    if (btn) btn.classList.add("on");
  }
  function zzFvFont() {
    const on = document.body.classList.toggle("fv-serif");
    const b = document.getElementById("zzFvFontBtn");
    if (b) { b.classList.toggle("on", on); b.textContent = on ? "고딕" : "명조"; }
  }
  function zzFvHc() {
    const on = document.body.classList.toggle("fv-hc");
    const b = document.getElementById("zzFvHcBtn");
    if (b) b.classList.toggle("on", on);
  }
</script>
"""


def audit_html(html_text: str) -> dict:
    checks = []
    score = 0

    # 1. Viewport 1-screen fit (25 pts): uses 100dvh / 100vh + max-height compact media query
    has_dvh = bool(re.search(r"100d?vh|calc\(100d?vh", html_text))
    has_h_mq = bool(re.search(r"max-height\s*:\s*\d+px", html_text))
    fit_pts = (15 if has_dvh else 0) + (10 if has_h_mq else 0)
    score += fit_pts
    checks.append({
        "id": "FV-01",
        "name": "1-Screen 화면맞춤 (100dvh + 높이 반응형)",
        "points": fit_pts,
        "max": 25,
        "pass": fit_pts == 25,
        "detail": f"dvh/vh={has_dvh}, max-height media query={has_h_mq}",
    })

    # 2. Pure Light Background / Zero Dark Navy Slop (20 pts)
    dark_hits = re.findall(r"#0b1020|#070b16|#121a30|#0f172a\s*;\s*/\*\s*bg", html_text, re.I)
    has_white_bg = bool(re.search(r"--bg\s*:\s*#fff(?:fff)?|background\s*:\s*#fff(?:fff)?", html_text, re.I))
    light_pts = 20 if (has_white_bg and len(dark_hits) == 0) else (10 if has_white_bg else 0)
    score += light_pts
    checks.append({
        "id": "FV-02",
        "name": "순백 쾌적 배경 (다크 슬롭 0건)",
        "points": light_pts,
        "max": 20,
        "pass": light_pts == 20,
        "detail": f"white_bg={has_white_bg}, dark_bg_hits={len(dark_hits)}",
    })

    # 3. Minimum Readable Font Size Floor (20 pts): flag < 0.81rem (<13px) or < 13px in CSS
    small_rem = [float(x) for x in re.findall(r"font-size\s*:\s*(0\.\d+)\s*rem", html_text) if float(x) < 0.81]
    small_px = [int(x) for x in re.findall(r"font-size\s*:\s*(\d+)\s*px", html_text) if int(x) < 13]
    tiny_cnt = len(small_rem) + len(small_px)
    size_pts = 20 if tiny_cnt == 0 else (12 if tiny_cnt <= 2 else 4)
    score += size_pts
    checks.append({
        "id": "FV-03",
        "name": "최소 글씨 크기 하한선 (>=13px / 0.8125rem)",
        "points": size_pts,
        "max": 20,
        "pass": tiny_cnt == 0,
        "detail": f"tiny_font_violations={tiny_cnt} (rem<0.81:{small_rem}, px<13:{small_px})",
    })

    # 4. High Contrast Ink & Korean Legible Font Stack (20 pts)
    has_kr_font = bool(re.search(r"Pretendard|SUIT|Noto Sans KR|Malgun Gothic", html_text))
    has_tabular = "tabular-nums" in html_text
    has_aaa_ink = bool(re.search(r"#111827|#0f172a|#1f1f1f|#000000", html_text, re.I))
    low_contrast = re.findall(r"color\s*:\s*#(?:80868b|94a3b8|9aa0a6|cbd5e1)", html_text, re.I)
    type_pts = (8 if has_kr_font else 0) + (6 if has_aaa_ink else 0) + (3 if has_tabular else 0) + (3 if len(low_contrast) == 0 else 0)
    score += type_pts
    checks.append({
        "id": "FV-04",
        "name": "한글 최적 글자체 & WCAG AAA 고대비",
        "points": type_pts,
        "max": 20,
        "pass": type_pts >= 17,
        "detail": f"kr_font={has_kr_font}, aaa_ink={has_aaa_ink}, tabular={has_tabular}, low_contrast_hits={len(low_contrast)}",
    })

    # 5. Live Legibility Switcher (Font size / Font family / High contrast) (15 pts)
    has_scale_var = "--fv-scale" in html_text
    has_controls = ("zzFvScale" in html_text) or ("setFontScale" in html_text)
    ctrl_pts = (8 if has_scale_var else 0) + (7 if has_controls else 0)
    score += ctrl_pts
    checks.append({
        "id": "FV-05",
        "name": "실시간 시인성 조절(크기·글꼴·고대비)",
        "points": ctrl_pts,
        "max": 15,
        "pass": ctrl_pts == 15,
        "detail": f"scale_var={has_scale_var}, live_controls={has_controls}",
    })

    grade = "S (최적)" if score >= 95 else ("A (우수)" if score >= 85 else ("B (보완권장)" if score >= 70 else "C (개선필요)"))
    return {"score": score, "grade": grade, "checks": checks}


def cmd_audit(args: argparse.Namespace) -> int:
    path = pathlib.Path(args.file).resolve()
    if not path.is_file():
        print(f"[ERROR] 파일이 존재하지 않습니다: {path}")
        return 1
    res = audit_html(path.read_text(encoding="utf-8"))
    print("=" * 74)
    print(f"  [ZZ-OS 63] /zzfitview (= /zz시인성) — 화면맞춤 · 시인성 정량 감사")
    print("=" * 74)
    print(f"  대상 파일 : {path}")
    print(f"  종합 점수 : {res['score']} / 100  |  등급: {res['grade']}")
    print("-" * 74)
    for c in res["checks"]:
        mark = "PASS" if c["pass"] else "WARN"
        print(f"  [{mark}] {c['id']} {c['name']} ({c['points']}/{c['max']})")
        print(f"         └─ {c['detail']}")
    print("=" * 74)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


def cmd_inject(args: argparse.Namespace) -> int:
    path = pathlib.Path(args.file).resolve()
    if not path.is_file():
        print(f"[ERROR] 파일이 존재하지 않습니다: {path}")
        return 1
    raw = path.read_text(encoding="utf-8")
    if FITVIEW_MARKER in raw:
        print(f"[SKIP] 이미 FitView 시인성 모듈이 적용되어 있습니다: {path}")
        return 0
    backup = path.with_suffix(path.suffix + ".bak")
    if not backup.exists():
        shutil.copy2(path, backup)
    updated = raw.replace("</head>", FITVIEW_CSS_BLOCK + "\n</head>", 1)
    updated = updated.replace("</body>", FITVIEW_WIDGET_HTML + "\n</body>", 1)
    path.write_text(updated, encoding="utf-8")
    print(f"[OK] FitView 시인성 모듈 적용 완료: {path} (백업: {backup.name})")
    return 0


def cmd_verify(_: argparse.Namespace) -> int:
    sample = f"""<!doctype html><html><head><style>
    :root {{ --bg: #ffffff; --fv-scale: 1; }}
    body {{ font-family: "Pretendard", sans-serif; color: #111827; font-variant-numeric: tabular-nums; font-size: 16px; }}
    .stage {{ height: calc(100dvh - 56px); }}
    @media (max-height: 780px) {{ .stage {{ padding: 12px; }} }}
    </style>{FITVIEW_CSS_BLOCK}</head><body>{FITVIEW_WIDGET_HTML}</body></html>"""
    res = audit_html(sample)
    assert res["score"] == 100, f"Expected 100, got {res['score']}"
    print("[ZZ-OS 63] zzfitview_engine.py SELF-VERIFY PASS (100/100)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS [63] /zzfitview — 1-Screen Fit & Legibility Engine")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_a = sub.add_parser("audit")
    p_a.add_argument("--file", required=True)
    p_a.add_argument("--json", action="store_true")
    p_i = sub.add_parser("inject")
    p_i.add_argument("--file", required=True)
    sub.add_parser("verify")
    args = ap.parse_args()
    if args.cmd == "audit":
        return cmd_audit(args)
    if args.cmd == "inject":
        return cmd_inject(args)
    return cmd_verify(args)


if __name__ == "__main__":
    raise SystemExit(main())
