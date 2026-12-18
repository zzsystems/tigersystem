#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 01: /zz01basecamp (= /zzbasecamp · /zz베이스캠프 · /zz베이스캠프_적용기법) v2.0
===============================================================================
1. Pattern-Based Single or Multi-Subfolder (e.g. BS00~99, NAMWON00~19) 5-Folder Builder:
   - conversation/  : 지휘 대화 및 의사결정 로그
   - prompt/        : 아이디어 및 원본 지시 프롬프트
   - zzcopy/        : Win+Shift+S 클립보드 화면 캡처 저장고 (/zz07copy 직결)
   - result/        : 완제품·보고서·산출물
   - upload/        : 외부 원본 소스·자재
2. Strict [001]~[999] Sequential Numbering Guard (Zero Gap · Zero Duplicate):
   - Applies to ALL 5 golden folders across all child subfolders.
   - Auto-equips /zz19opensource (SOTA Open-Source First) & /zz17wthangeul (Anti-Garble).
   - `next`  : Returns the exact next [NNN] prefix cleanly (never overwrites).
   - `audit` : Scans 1 or 100+ basecamps for duplicate numbers, gaps, or unnumbered files.
Zero external dependencies (Python 3 standard library only · 100% portable).
===============================================================================
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

BASECAMP_5 = [
    ("conversation", "100% 토씨 무손실 전체 대화·작업과정 원문 아카이브 (요약·생략 절대 금지 · transcript_full.jsonl 직결 · [001]~[999])"),
    ("prompt", "아이디어([0]_IDEA) 및 지시 프롬프트 원문 ([001]~[999] 순차 기록)"),
    ("zzcopy", "Win+Shift+S 클립보드 화면 캡처 저장고 (/zz07copy 직결 · [001]~[999])"),
    ("result", "완제품·보고서·코드·산출물 ([001]~[999] 순차 기록)"),
    ("upload", "외부 원본 소스·자재·캡처 투입구 ([001]~[999] 순차 기록)"),
]
BASECAMP_4 = BASECAMP_5  # backward compatibility alias

NUM_PREFIX_RE = re.compile(r"^\[(\d{3})\]")
PATTERN_RE = re.compile(r"^([^\d~-]+?)?(\d+)\s*[~-]\s*(?:([^\d~-]+?))?(\d+)$")
SKIP_FILES = {"desktop.ini", "thumbs.db", ".ds_store", ".gitkeep"}


def expand_pattern(pattern_expr: str) -> list[str]:
    out: list[str] = []
    for token in [t.strip() for t in pattern_expr.split(",") if t.strip()]:
        m = PATTERN_RE.match(token)
        if not m:
            out.append(token)
            continue
        p1, s_str, p2, e_str = m.group(1) or "", m.group(2), m.group(3) or "", m.group(4)
        if p2 and p1 and p2 != p1:
            raise ValueError(f"Prefix mismatch in pattern '{token}': '{p1}' vs '{p2}'")
        prefix = p1 or p2
        start_n, end_n = int(s_str), int(e_str)
        if end_n < start_n:
            raise ValueError(f"End number ({end_n}) is smaller than start ({start_n}) in '{token}'")
        pad = max(len(s_str), len(e_str)) if (s_str.startswith("0") or len(s_str) == len(e_str)) else 0
        for n in range(start_n, end_n + 1):
            num_txt = f"{n:0{pad}d}" if pad > 1 else str(n)
            out.append(f"{prefix}{num_txt}")
    return out


def ensure_4_folders(target_dir: Path) -> dict:
    target_dir.mkdir(parents=True, exist_ok=True)
    created = 0
    existed = 0
    for name, _ in BASECAMP_4:
        sub = target_dir / name
        if sub.exists():
            existed += 1
        else:
            sub.mkdir(parents=True, exist_ok=True)
            created += 1
    return {"path": str(target_dir), "created": created, "existed": existed}


def inspect_folder_numbering(folder: Path) -> dict:
    if not folder.exists():
        return {"exists": False, "file_count": 0, "next_tag": "[001]", "duplicates": [], "gaps": [], "unnumbered": []}

    files = sorted([f for f in folder.iterdir() if f.is_file() and f.name.lower() not in SKIP_FILES], key=lambda x: x.name)
    nums: list[int] = []
    unnumbered: list[str] = []

    for f in files:
        m = NUM_PREFIX_RE.match(f.name)
        if m:
            nums.append(int(m.group(1)))
        else:
            unnumbered.append(f.name)

    counts = Counter(nums)
    duplicates = sorted([f"[{n:03d}] (x{c})" for n, c in counts.items() if c > 1])
    unique_nums = sorted(counts.keys())
    gaps: list[str] = []
    if unique_nums:
        expected = set(range(1, max(unique_nums) + 1))
        missing = sorted(expected - set(unique_nums))
        gaps = [f"[{n:03d}]" for n in missing]
        next_num = max(unique_nums) + 1
    else:
        next_num = 1

    return {
        "exists": True,
        "file_count": len(files),
        "next_num": next_num,
        "next_tag": f"[{next_num:03d}]",
        "duplicates": duplicates,
        "gaps": gaps,
        "unnumbered": unnumbered,
        "ok": (len(duplicates) == 0 and len(gaps) == 0 and len(unnumbered) == 0),
    }


def cmd_init(args: argparse.Namespace) -> int:
    t0 = time.perf_counter()
    root = Path(args.dir).resolve()
    root.mkdir(parents=True, exist_ok=True)

    targets: list[Path] = []
    if args.pattern:
        for nm in expand_pattern(args.pattern):
            targets.append(root / nm)
    elif args.count and args.count > 0:
        width = max(3, len(str(args.start + args.count - 1)))
        prefix = args.prefix or "project"
        for i in range(args.start, args.start + args.count):
            folder_name = f"{prefix}_{i:0{width}d}" if prefix else f"{i:0{width}d}"
            targets.append(root / folder_name)
    elif args.names:
        for raw in args.names.split(","):
            nm = raw.strip()
            if nm:
                targets.append(root / nm)
    elif args.names_file:
        nf = Path(args.names_file)
        for line in nf.read_text(encoding="utf-8").splitlines():
            nm = line.strip()
            if nm and not nm.startswith("#"):
                targets.append(root / nm)
    elif args.existing_subdirs:
        base_names = {n for n, _ in BASECAMP_4}
        for d in sorted(root.iterdir()):
            if d.is_dir() and d.name not in base_names and not d.name.startswith("."):
                targets.append(d)
    else:
        targets.append(root)

    total_created = 0
    total_existed = 0
    for td in targets:
        res = ensure_4_folders(td)
        total_created += res["created"]
        total_existed += res["existed"]

    dt_ms = (time.perf_counter() - t0) * 1000.0
    summary = {
        "ok": True,
        "root": str(root),
        "basecamp_count": len(targets),
        "folders_per_basecamp": [n for n, _ in BASECAMP_5],
        "subfolders_created": total_created,
        "subfolders_existed": total_existed,
        "mode": args.mode,
        "opensource_armed": True,
        "elapsed_ms": round(dt_ms, 1),
        "numbering_rule": "ALL 5 golden folders strictly require [001]~[999] sequential order (0 gaps, 0 duplicates, 0 overwrites).",
        "conversation_rule": "conversation/ MUST preserve 100% verbatim lossless full transcript & work logs (transcript_full.jsonl -> 0% summary/omission).",
    }

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print("=" * 72)
        print("  [ZZ-OS 01 /zz01basecamp (= /zzbasecamp · /zz베이스캠프)] v2.0 SETUP COMPLETE")
        print("=" * 72)
        print(f"  Root Path     : {summary['root']}")
        print(f"  Basecamps     : {summary['basecamp_count']} target(s) x 5 folders = {summary['basecamp_count'] * 5} dirs")
        print(f"  Created/Exist : {total_created} created / {total_existed} already existed ({dt_ms:.1f} ms)")
        print("  5 Folders     : conversation/ | prompt/ | zzcopy/ | result/ | upload/")
        print(f"  Active Mode   : {args.mode}  |  /zz19opensource (SOTA $0 최우선) 기본 장착 ON")
        print("  Number Rule   : [001]~[999] 순차 번호 의무 (누락 0 · 중첩 0 · 덮어쓰기 0)")
        print("  Conv Rule     : conversation/ 요약·생략 0% — transcript_full.jsonl 100% 토씨 무손실 원문 필수")
        if len(targets) <= 5:
            for t in targets:
                print(f"    -> {t}")
        else:
            print(f"    -> {targets[0].name} ... {targets[-1].name} ({len(targets)} folders)")
        _hg = Path(__file__).resolve().parents[2] / "zz17wthangeul" / "scripts" / "zzwthangeul_engine.py"
        if _hg.is_file():
            try:
                _p = subprocess.run([sys.executable, str(_hg), "apply", "--quiet"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=8)
                if _p.stdout.strip():
                    print(_p.stdout.strip())
            except Exception:
                pass
        print("=" * 72)
    return 0


def cmd_next(args: argparse.Namespace) -> int:
    folder = Path(args.folder).resolve()
    info = inspect_folder_numbering(folder)
    if info["next_num"] > 999:
        print(f"[ERROR] {folder} reached maximum [999] limit!", file=sys.stderr)
        return 1
    if args.filename:
        clean_name = re.sub(r"^\[\d{3}\]_?", "", args.filename.strip())
        print(f"{info['next_tag']}_{clean_name}")
    else:
        print(info["next_tag"])
    return 0


def cmd_audit(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    base_names = [n for n, _ in BASECAMP_4]

    has_direct_4 = any((root / n).is_dir() for n in base_names)
    basecamps: list[Path] = []
    if has_direct_4 and not args.recursive:
        basecamps.append(root)
    else:
        for d in sorted(root.iterdir()):
            if d.is_dir() and not d.name.startswith(".") and any((d / n).is_dir() for n in base_names):
                basecamps.append(d)
        if has_direct_4:
            basecamps.insert(0, root)

    issues = []
    checked_folders = 0
    total_files = 0
    missing_base_folders = 0

    for bc in basecamps:
        for bn in base_names:
            fdir = bc / bn
            checked_folders += 1
            if not fdir.is_dir():
                missing_base_folders += 1
                issues.append({"basecamp": bc.name, "folder": bn, "type": "MISSING_4FOLDER"})
                continue
            info = inspect_folder_numbering(fdir)
            total_files += info["file_count"]
            if not info["ok"]:
                issues.append({
                    "basecamp": bc.name,
                    "folder": bn,
                    "duplicates": info["duplicates"],
                    "gaps": info["gaps"],
                    "unnumbered": info["unnumbered"],
                })

    report = {
        "ok": len(issues) == 0,
        "root": str(root),
        "basecamps_audited": len(basecamps),
        "folders_audited": checked_folders,
        "total_files": total_files,
        "missing_4folders": missing_base_folders,
        "issue_count": len(issues),
        "issues": issues[:50],
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        status = "100% PASS (0-Gap · 0-Duplicate · 0-Unnumbered)" if report["ok"] else f"ISSUES FOUND ({len(issues)})"
        print("=" * 68)
        print(f"  [ZZ-OS /zz01basecamp AUDIT] {status}")
        print("=" * 68)
        print(f"  Root      : {root}")
        print(f"  Audited   : {len(basecamps)} basecamp(s) | {checked_folders} folders | {total_files} files")
        for iss in issues[:20]:
            print(f"  [WARN] {iss['basecamp']}/{iss['folder']}: {iss}")
        print("=" * 68)
    return 0 if report["ok"] else 2


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS /zz01basecamp — 4-Folder Batch Builder & [001]~[999] Numbering Guard")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init", help="Create 5-folder golden basecamp(s) in single or 100+ subfolders")
    p_init.add_argument("--dir", default=".", help="Root directory")
    p_init.add_argument("--pattern", default="", help="Range pattern e.g. 'BS00~99', 'NAMWON00~19', 'EP001~100'")
    p_init.add_argument("--mode", default="all", help="Specialized mode: all|video|doc|web|ppt|data|sys|physical")
    p_init.add_argument("--count", type=int, default=0, help="Number of numbered subfolders to create (e.g. 100)")
    p_init.add_argument("--start", type=int, default=1, help="Starting index for --count (default: 1)")
    p_init.add_argument("--prefix", default="project", help="Subfolder name prefix for --count")
    p_init.add_argument("--names", default="", help="Comma-separated list of subfolder names")
    p_init.add_argument("--names-file", default="", help="Text file with one subfolder name per line")
    p_init.add_argument("--existing-subdirs", action="store_true", help="Install 4 folders inside all existing child directories")
    p_init.add_argument("--json", action="store_true")
    p_init.set_defaults(func=cmd_init)

    p_next = sub.add_parser("next", help="Get exact next [NNN] number for any of the 4 folders")
    p_next.add_argument("folder", help="Target folder path (conversation, prompt, result, or upload)")
    p_next.add_argument("--filename", default="", help="Optional base filename to prefix with [NNN]_")
    p_next.set_defaults(func=cmd_next)

    p_aud = sub.add_parser("audit", help="Audit 1 or 100+ basecamps for missing 4-folders, gaps, duplicates, unnumbered files")
    p_aud.add_argument("--dir", default=".", help="Root directory to audit")
    p_aud.add_argument("--recursive", action="store_true", help="Audit all child basecamps under --dir")
    p_aud.add_argument("--json", action="store_true")
    p_aud.set_defaults(func=cmd_audit)

    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
