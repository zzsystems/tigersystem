#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS [31] /zz31nanobanana3 (= /zznanobanana3 · /zz나노바나나3) Engine
===============================================================================
SOTA 오픈소스($0) 차세대 레이어·하드마스크·라이브SVG·PSD/PPTX 스튜디오 엔진
Commands:
  - info     : 마스터 앱 SHA-256 무결성 및 지원 엔진 조회
  - generate : 지정 폴더의 result/[NNN]_zz31nanobanana3_studio/ 로 자립 앱 패키지 무덮어쓰기 배포
  - serve    : 지정 폴더를 export 대상으로 즉시 로컬 FastAPI 스튜디오 기동 (http://127.0.0.1:7860)
===============================================================================
"""
from __future__ import annotations

import argparse
import hashlib
import os
import pathlib
import re
import shutil
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
APP_DIR = SKILL_DIR / "app"
MASTER_FILES = [
    APP_DIR / "server.py",
    APP_DIR / "static" / "index.html",
    APP_DIR / "run_zz_nanobanana3.bat",
    APP_DIR / "zz_nanobanana3_colab_gpu_server.ipynb",
]


def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


def next_numbered_dir(result_dir: pathlib.Path, slug: str) -> pathlib.Path:
    result_dir.mkdir(parents=True, exist_ok=True)
    mx = 0
    for it in result_dir.iterdir():
        m = re.match(r"^\[(\d{3})\]_", it.name)
        if m:
            mx = max(mx, int(m.group(1)))
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz31nanobanana3_studio"
    cand = result_dir / f"[{mx + 1:03d}]_{clean}"
    while cand.exists():
        mx += 1
        cand = result_dir / f"[{mx + 1:03d}]_{clean}"
    return cand


def cmd_info() -> int:
    print("=" * 84)
    print("  [ZZ-OS 31] /zz31nanobanana3 (= /zznanobanana3 · /zz나노바나나3) — 마스터 금고")
    print("=" * 84)
    missing = 0
    for f in MASTER_FILES:
        if f.is_file():
            print(f"  OK  | {f.relative_to(SKILL_DIR)} | {f.stat().st_size:,} bytes | SHA-256: {sha256(f)[:16]}...")
        else:
            print(f"  MISS| {f.relative_to(SKILL_DIR)}")
            missing += 1
    print("-" * 84)
    print("  핵심기능 : RGBA 누끼 | 4-Layer 분해&배경복원 | 하드마스크 0% 픽셀락 | 라이브 <text> SVG")
    print("            Dense Perception 3종맵 | 2K/4K/8K 업스케일 | PSD/PPTX/SVG/PNG 4종 내보내기")
    print("  GPU브리지: 로컬 CPU/ONNX ($0) + Google Colab 무료 GPU 노트북 + HF ZeroGPU + ComfyUI 어댑터")
    print("=" * 84)
    return 0 if missing == 0 else 1


def cmd_generate(target_dir: str, title: str) -> int:
    root = pathlib.Path(target_dir).resolve()
    result_dir = root / "result"
    dest = next_numbered_dir(result_dir, title)
    dest.mkdir(parents=True, exist_ok=False)

    shutil.copytree(APP_DIR, dest, dirs_exist_ok=True)
    # Customize .bat so exports go directly into <root>/result
    bat_path = dest / "run_zz_nanobanana3.bat"
    bat_content = (
        "@echo off\n"
        "chcp 65001 >nul\n"
        "title zz나노바나나3 (/zz31nanobanana3) - $0 SOTA Open-Source Studio\n"
        f'set "ZZ_NANOBANANA3_WORKDIR={root}"\n'
        f'set "ZZ_NANOBANANA3_EXPORT_DIR={result_dir}"\n'
        'cd /d "%~dp0"\n'
        'python "%~dp0server.py" --host 127.0.0.1 --port 7860\n'
        "pause\n"
    )
    bat_path.write_text(bat_content, encoding="utf-8")
    print(f"[ZZ-OS 31 /zz31nanobanana3] DEPLOYED STUDIO BUNDLE: {dest}")
    print(f"  -> 실행기: {bat_path}")
    print(f"  -> Colab 무료 GPU 노트북: {dest / 'zz_nanobanana3_colab_gpu_server.ipynb'}")
    return 0


def cmd_serve(target_dir: str, host: str, port: int, no_browser: bool) -> int:
    root = pathlib.Path(target_dir).resolve()
    env = dict(os.environ)
    env["ZZ_NANOBANANA3_WORKDIR"] = str(root)
    env["ZZ_NANOBANANA3_EXPORT_DIR"] = str(root / "result")
    cmd = [sys.executable, str(APP_DIR / "server.py"), "--host", host, "--port", str(port)]
    if no_browser:
        cmd.append("--no-browser")
    return subprocess.call(cmd, env=env)


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS [31] /zz31nanobanana3 Studio Engine")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("info", help="마스터 앱 무결성(SHA-256) 조회")

    g = sub.add_parser("generate", help="대상 폴더의 result/에 독립 앱 패키지 무덮어쓰기 배포")
    g.add_argument("--dir", default=".")
    g.add_argument("--title", default="zz31nanobanana3_studio")

    s = sub.add_parser("serve", help="즉시 로컬 FastAPI 스튜디오 기동")
    s.add_argument("--dir", default=".")
    s.add_argument("--host", default="127.0.0.1")
    s.add_argument("--port", type=int, default=7860)
    s.add_argument("--no-browser", action="store_true")

    args = ap.parse_args()
    if args.cmd == "generate":
        return cmd_generate(args.dir, args.title)
    if args.cmd == "serve":
        return cmd_serve(args.dir, args.host, args.port, args.no_browser)
    return cmd_info()


if __name__ == "__main__":
    raise SystemExit(main())
