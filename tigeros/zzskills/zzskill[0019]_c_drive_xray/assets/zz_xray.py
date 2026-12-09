#!/usr/bin/env python3
"""
/zz엑스레이 (zz_xray.py) — C: 드라이브 속성·공간여유·DriveFS 캐시·20TB 포털 초고속 진단 엔진
- 기본 모드 (0.5초 즉답): C: 전체/사용/여유/비율 + 500GB/300GB 신호등 + DriveFS 대기캐시 + 실질 여유공간 + 연결 드라이브 + 20TB 포털 수
- 상세 모드 (--deep, ~10초): C:\\ 루트 · %USERPROFILE% · AppData\\Local · AppData\\Roaming 용량 TOP 10 정밀 X-레이
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import string
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

KST = timezone(timedelta(hours=9))
ROOT = Path(__file__).resolve().parent.parent
POLICY_PATH = ROOT / "catalog" / "library_policy.json"


def now_iso() -> str:
    return datetime.now(KST).strftime("%Y-%m-%d %H:%M:%S KST")


def gb(num_bytes: int) -> float:
    return num_bytes / (1024 ** 3)


def make_bar(used_pct: float, width: int = 28) -> str:
    filled = max(0, min(width, int(round(used_pct / 100.0 * width))))
    return "[" + ("#" * filled) + ("-" * (width - filled)) + f"] {used_pct:5.1f}% 사용"


def fast_dir_bytes(path: Path) -> int:
    """정션/심볼릭링크 제외, 고속 실제 점유 바이트 계산."""
    if not path.exists():
        return 0
    if path.is_file():
        try:
            return path.stat().st_size
        except OSError:
            return 0
    total = 0
    stack = [path]
    while stack:
        cur = stack.pop()
        try:
            with os.scandir(cur) as it:
                for entry in it:
                    try:
                        if entry.is_symlink():
                            continue
                        st = entry.stat(follow_symlinks=False)
                        if entry.is_dir(follow_symlinks=False):
                            if getattr(st, "st_file_attributes", 0) & 0x0400:
                                continue
                            stack.append(Path(entry.path))
                        else:
                            total += st.st_size
                    except OSError:
                        pass
        except OSError:
            pass
    return total


def scan_top_children(base: Path, min_gb: float = 0.5, skip_names: set[str] | None = None, limit: int = 10) -> list[tuple[str, float]]:
    skip = {s.lower() for s in (skip_names or set())}
    rows: list[tuple[str, float]] = []
    if not base.is_dir():
        return rows
    try:
        entries = list(os.scandir(base))
    except OSError:
        return rows
    for e in entries:
        if e.name.lower() in skip:
            continue
        try:
            if e.is_symlink():
                continue
            st = e.stat(follow_symlinks=False)
            if e.is_dir(follow_symlinks=False) and (getattr(st, "st_file_attributes", 0) & 0x0400):
                continue
            sz = fast_dir_bytes(Path(e.path)) if e.is_dir(follow_symlinks=False) else st.st_size
            val_gb = gb(sz)
            if val_gb >= min_gb:
                rows.append((e.name, val_gb))
        except OSError:
            pass
    rows.sort(key=lambda x: -x[1])
    return rows[:limit]


def load_thresholds() -> tuple[float, float, int]:
    if POLICY_PATH.is_file():
        try:
            pol = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
            return (
                float(pol.get("c_drive_target_free_gb", 500)),
                float(pol.get("c_drive_warning_free_gb", 300)),
                len(pol.get("pinned_local_always_keep", [])),
            )
        except Exception:
            pass
    return 500.0, 300.0, 0


def count_active_portals(home: Path) -> list[str]:
    portals: list[str] = []
    if not home.is_dir():
        return portals
    try:
        for e in os.scandir(home):
            try:
                st = e.stat(follow_symlinks=False)
                if e.is_dir(follow_symlinks=False) and (e.is_symlink() or (getattr(st, "st_file_attributes", 0) & 0x0400)):
                    portals.append(e.name)
            except OSError:
                pass
    except OSError:
        pass
    return sorted(portals, key=str.lower)


def detect_drives() -> list[tuple[str, str, float, float, float]]:
    out: list[tuple[str, str, float, float, float]] = []
    for letter in string.ascii_uppercase:
        root = Path(f"{letter}:\\")
        if not root.exists():
            continue
        try:
            u = shutil.disk_usage(root)
            kind = "20TB 구글드라이브" if ((root / "내 드라이브").is_dir() or (root / "My Drive").is_dir()) else "로컬 디스크"
            out.append((f"{letter}:", kind, gb(u.total), gb(u.used), gb(u.free)))
        except OSError:
            pass
    return out


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="/zz엑스레이 — C: 드라이브 공간여유·속성 초고속 진단")
    p.add_argument("--deep", action="store_true", help="C:\\ · Users\\note · AppData 용량 TOP 10 심층 X-레이 포함")
    p.add_argument("--no-cache-scan", action="store_true", help="DriveFS 캐시 계산 생략 (0.05초 초극속)")
    args = p.parse_args(argv)

    target_gb, warn_gb, pinned_cnt = load_thresholds()
    u = shutil.disk_usage("C:\\")
    c_total = gb(u.total)
    c_used = gb(u.used)
    c_free = gb(u.free)
    used_pct = (c_used / c_total * 100.0) if c_total > 0 else 0.0
    free_pct = 100.0 - used_pct

    if c_free >= target_gb:
        status_label = f"[GREEN 정상 · 쾌적] 목표 {target_gb:.0f} GB 이상 유지 중!"
    elif c_free > warn_gb:
        status_label = f"[YELLOW 주의] 경고선({warn_gb:.0f} GB) 안전 / 목표 {target_gb:.0f} GB까지 {target_gb - c_free:.1f} GB"
    else:
        status_label = f"[RED 긴급 경고] {warn_gb:.0f} GB 이하! 즉시 20TB 이주 권장!"

    dfs_path = Path(r"%USERPROFILE%\AppData\Local\Google\DriveFS")
    dfs_gb = 0.0 if args.no_cache_scan else gb(fast_dir_bytes(dfs_path))
    effective_free = c_free + dfs_gb
    portals = count_active_portals(Path(r"%USERPROFILE%"))
    drives = detect_drives()

    print("=" * 78)
    print(f"[/zz엑스레이] C: 드라이브 실시간 공간 관제 ({now_iso()})")
    print("=" * 78)
    print(f"  게이지      : {make_bar(used_pct)} (여유 {free_pct:4.1f}%)")
    print(f"  전체 용량   : {c_total:7.1f} GB")
    print(f"  사용 중     : {c_used:7.1f} GB")
    print(f"  즉시 여유   : {c_free:7.1f} GB")
    if not args.no_cache_scan:
        eff_mark = "[OK] 500GB+ 도달!" if effective_free >= target_gb else f"목표까지 {max(0.0, target_gb - effective_free):.1f} GB"
        print(f"  DriveFS 대기: {dfs_gb:7.1f} GB  (업로드 완료 시 자동 반환)")
        print(f"  실질 여유   : {effective_free:7.1f} GB  ({eff_mark})")
    print(f"  상태 판정   : {status_label}")
    print("-" * 78)
    print(f"  연결 드라이브:")
    for drv, kind, tot, used, free in drives:
        print(f"    - {drv:<4} [{kind:<12}]  전체 {tot:7.1f} GB | 사용 {used:7.1f} GB | 여유 {free:7.1f} GB")
    print(f"  도서관 현황 : 20TB 투명포털 {len(portals)}개 연결됨 | C: 영구보호 {pinned_cnt}종 잠금")
    print("=" * 78)

    if args.deep:
        print("\n[심층 X-레이] 주요 구간 용량 TOP 10 (정션 제외 실점유 용량, 0.5 GB 이상)")
        sections = [
            ("1) %USERPROFILE%", Path(r"%USERPROFILE%"), {"AppData"}),
            ("2) C:\\ 루트 (Users 제외)", Path("C:\\"), {"Users"}),
            ("3) AppData\\Local", Path(r"%USERPROFILE%\AppData\Local"), set()),
            ("4) AppData\\Roaming", Path(r"%USERPROFILE%\AppData\Roaming"), set()),
        ]
        for title, base, skips in sections:
            print(f"\n  ▶ {title}")
            rows = scan_top_children(base, min_gb=0.5, skip_names=skips, limit=10)
            if not rows:
                print("    (0.5 GB 이상 항목 없음)")
            for name, val in rows:
                print(f"    - {name:<36} {val:7.1f} GB")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
