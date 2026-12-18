#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 01: /zz01start (= /zzstart)
100% Portable Standalone Workspace Boot & Gold-5 Infrastructure Engine.
Zero third-party dependencies (Python 3 standard library only).
"""
from __future__ import annotations

import argparse
import json
import platform
import re
from pathlib import Path

GOLD_5 = [
    ("conversation", "지휘 대화 및 의사결정 로그 보존"),
    ("prompt", "아이디어([0]_IDEA) 및 원본 지시 프롬프트 보존"),
    ("zzcopy", "Win+Shift+S 화면 캡처 클립보드 저장고 ([001]~[999].png)"),
    ("result", "완제품·보고서 영구 자산화 ([001]~[999], 덮어쓰기 절대 금지)"),
    ("upload", "외부 원본 소스·자재 주입 창구"),
]

DOMAIN_MODES = {
    "all": ("유니버설 올인원", "전 영역 공통 부팅 + /zzopensource SOTA 오픈소스 최우선 장착"),
    "video": ("영상·미디어", "FFmpeg / 로컬 GPU / 오픈소스 영상·음성·자막 파이프라인 락온"),
    "영상": ("영상·미디어", "FFmpeg / 로컬 GPU / 오픈소스 영상·음성·자막 파이프라인 락온"),
    "doc": ("문서·보고서", "HWPX / DOCX / PDF / Markdown 정밀 문서 클로닝·편찬 락온"),
    "문서": ("문서·보고서", "HWPX / DOCX / PDF / Markdown 정밀 문서 클로닝·편찬 락온"),
    "web": ("웹앱·대시보드", "단일파일 HTML / React / 로컬 인터랙티브 웹앱 락온"),
    "웹앱": ("웹앱·대시보드", "단일파일 HTML / React / 로컬 인터랙티브 웹앱 락온"),
    "ppt": ("슬라이드·발표", "SVG / PPTX / Marp 슬라이드 프레젠테이션 락온"),
    "슬라이드": ("슬라이드·발표", "SVG / PPTX / Marp 슬라이드 프레젠테이션 락온"),
    "data": ("데이터·분석", "Python EDA / 통계 / ML / DB 자동 파이프라인 락온"),
    "데이터": ("데이터·분석", "Python EDA / 통계 / ML / DB 자동 파이프라인 락온"),
    "sys": ("시스템·자동화", "WBS 오케스트레이션 / OS 자동화 / 스킬 엔지니어링 락온"),
    "시스템": ("시스템·자동화", "WBS 오케스트레이션 / OS 자동화 / 스킬 엔지니어링 락온"),
    "physical": ("피지컬AI·로봇·CAD", "로봇 시뮬레이터 / 펌웨어 / 3D CAD / 설명도 락온"),
    "피지컬": ("피지컬AI·로봇·CAD", "로봇 시뮬레이터 / 펌웨어 / 3D CAD / 설명도 락온"),
}

NUM_RE = re.compile(r"^\[(\d{3})\]")


def next_seq_num(folder: Path) -> tuple[int, int]:
    """Return (existing_file_count, next_3digit_number) without ever reusing an existing number."""
    if not folder.exists():
        return 0, 1
    files = [p for p in folder.iterdir() if p.is_file()]
    max_num = 0
    for f in files:
        m = NUM_RE.match(f.name)
        if m:
            max_num = max(max_num, int(m.group(1)))
    return len(files), max_num + 1


def detect_installed_skills() -> dict[str, int]:
    skills_dir = Path.home() / ".gemini" / "config" / "skills"
    if not skills_dir.exists():
        return {"total": 0, "zzos": 0}
    dirs = [d for d in skills_dir.iterdir() if d.is_dir() and (d / "SKILL.md").is_file()]
    zz = [d for d in dirs if d.name.lower().startswith("zz")]
    return {"total": len(dirs), "zzos": len(zz)}


def boot_workspace(workspace: Path, mode: str, as_json: bool = False) -> dict:
    workspace = workspace.resolve()
    workspace.mkdir(parents=True, exist_ok=True)

    folders_report = []
    for name, role in GOLD_5:
        p = workspace / name
        existed = p.exists()
        p.mkdir(parents=True, exist_ok=True)
        cnt, nxt = next_seq_num(p)
        folders_report.append({
            "name": name,
            "path": str(p),
            "status": "EXISTS" if existed else "CREATED",
            "file_count": cnt,
            "next_tag": f"[{nxt:03d}]",
            "role": role,
        })

    mode_key = (mode or "all").strip().lower()
    mode_label, mode_desc = DOMAIN_MODES.get(mode_key, DOMAIN_MODES["all"])
    skills_info = detect_installed_skills()

    payload = {
        "ok": True,
        "command": "/zz01start (= /zzstart)",
        "workspace": str(workspace),
        "mode": mode_label,
        "mode_desc": mode_desc,
        "opensource_default": "ON (SOTA Open-Source First, Token Minimization, Tier-1 Quality)",
        "python": platform.python_version(),
        "os": f"{platform.system()} {platform.release()}",
        "installed_skills": skills_info,
        "gold5": folders_report,
        "next_result_tag": next(x["next_tag"] for x in folders_report if x["name"] == "result"),
        "next_zzcopy_tag": next(x["next_tag"] for x in folders_report if x["name"] == "zzcopy"),
    }

    if as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("=" * 64)
        print("  [ZZ-OS /zz01start (= /zzstart)] BOOT COMPLETE")
        print("=" * 64)
        print(f"  Workspace  : {payload['workspace']}")
        print(f"  Mode       : {mode_label} - {mode_desc}")
        print(f"  OpenSource : {payload['opensource_default']}")
        print(f"  Runtime    : Python {payload['python']} ({payload['os']}) | Skills: {skills_info['zzos']} zz / {skills_info['total']} total")
        print("-" * 64)
        print("  Gold-5 Infrastructure:")
        for item in folders_report:
            print(f"    [{item['status']:7s}] {item['name']:13s} | files={item['file_count']:3d} | next={item['next_tag']} | {item['role']}")
        print("=" * 64)
    return payload


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS /zz01start (= /zzstart) Workspace Boot Engine")
    ap.add_argument("--dir", default=".", help="Target workspace directory (default: current directory)")
    ap.add_argument("--mode", default="all", help="Domain mode: all|video|doc|web|ppt|data|sys|physical (or Korean)")
    ap.add_argument("--next-num", choices=["result", "zzcopy"], default=None, help="Print next [NNN] tag only")
    ap.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    args = ap.parse_args()

    if args.next_num:
        target = Path(args.dir).resolve() / args.next_num
        _, nxt = next_seq_num(target)
        print(f"[{nxt:03d}]")
        return 0

    boot_workspace(Path(args.dir), args.mode, as_json=args.json)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
