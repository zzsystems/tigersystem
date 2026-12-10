#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 13: /zz13xray (= /zzxray · /zz엑스레이)
===============================================================================
저장용량 초고속 X-레이 관제 · 300GB 시작 경고창 · 100GB 반복 위험경보 · /zz10nightmode 무중단 연동 엔진 (v2.0)

[절대 원칙]
1. 100% 읽기 전용 (Read-Only): 어떠한 사용자 파일도 임의로 삭제·이동·수정하지 않는다.
2. 4단계 경보 기준 (기본 C: 드라이브):
   - OPTIMAL  (> 500 GB)         : 최상 정상
   - NORMAL   (300 ~ 500 GB)     : 정상
   - WARN     (100 < 여유 <= 300): 시작 시 경고창(MessageBox) 1회 발령 + 정리 대상 안내
   - CRITICAL (여유 <= 100 GB)   : 위험경보 반복 발령 (`watch` 모드: 주기적 팝업 + 비프음 + 경보 로그)
3. /zz10nightmode (야간 무중단) 특별 연동:
   - 작업 시작 전(`preflight`): 300GB 이상 사전 확보 점검 + 부족 시 대용량 점유 폴더 TOP 진단
   - 일단 작업 시작 후(`watch --nightmode` / `scan --nightmode`):
     팝업/인터럽트로 작업을 절대 멈추지 않음(Zero-Blocking!) — 비차단 로그 파일에만 기록해 끝까지 완주 보장!

Zero external dependencies (Python 3 standard library only · 100% portable).
===============================================================================
"""
from __future__ import annotations

import argparse
import ctypes
import datetime
import json
import os
import shutil
import string
import subprocess
import sys
import time
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
if hasattr(sys.stderr, "reconfigure"):
    try:
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

WARN_GB_DEFAULT = 300.0
CRIT_GB_DEFAULT = 100.0
NIGHT_LOG_FILE = Path.home() / ".gemini" / "zzos" / "xray_night_alerts.log"


def now_iso() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def list_drives() -> list[dict]:
    drives: list[dict] = []
    for letter in string.ascii_uppercase:
        root = f"{letter}:\\"
        if os.path.exists(root):
            try:
                u = shutil.disk_usage(root)
                total_gb = round(u.total / (1024**3), 1)
                used_gb = round(u.used / (1024**3), 1)
                free_gb = round(u.free / (1024**3), 1)
                pct_used = round((u.used / u.total) * 100, 1) if u.total else 0.0
                drives.append({
                    "drive": f"{letter}:",
                    "total_gb": total_gb,
                    "used_gb": used_gb,
                    "free_gb": free_gb,
                    "pct_used": pct_used,
                })
            except OSError:
                pass
    return drives


def scan_drivefs_cache_gb() -> float:
    local_app = os.environ.get("LOCALAPPDATA", "")
    if not local_app:
        return 0.0
    cache_root = Path(local_app) / "Google" / "DriveFS"
    if not cache_root.is_dir():
        return 0.0
    total_bytes = 0
    for dirpath, _, filenames in os.walk(cache_root):
        for fn in filenames:
            try:
                total_bytes += (Path(dirpath) / fn).stat().st_size
            except OSError:
                pass
    return round(total_bytes / (1024**3), 2)


def folder_size_gb(path: Path, max_files: int = 80000) -> float:
    if not path.exists():
        return 0.0
    total = 0
    count = 0
    for dirpath, _, filenames in os.walk(path):
        for fn in filenames:
            count += 1
            if count > max_files:
                return round(total / (1024**3), 2)
            try:
                total += (Path(dirpath) / fn).stat().st_size
            except OSError:
                pass
    return round(total / (1024**3), 2)


def top_cleanup_candidates() -> list[dict]:
    home = Path.home()
    local_app = Path(os.environ.get("LOCALAPPDATA", str(home / "AppData" / "Local")))
    targets = [
        ("Downloads (다운로드)", home / "Downloads"),
        ("Google DriveFS 캐시", local_app / "Google" / "DriveFS"),
        ("Windows Temp 임시폴더", local_app / "Temp"),
        ("tigersystem 작업폴더", home / "tigersystem"),
        ("Videos (동영상)", home / "Videos"),
        ("Desktop (바탕화면)", home / "Desktop"),
        ("Documents (문서)", home / "Documents"),
    ]
    rows: list[dict] = []
    for label, p in targets:
        if p.exists():
            rows.append({"label": label, "path": str(p), "size_gb": folder_size_gb(p)})
    rows.sort(key=lambda x: -x["size_gb"])
    return rows


def classify_free_gb(free_gb: float, warn_gb: float, crit_gb: float) -> tuple[str, str]:
    if free_gb <= crit_gb:
        return "CRITICAL", f"위험경보! 여유 공간 {free_gb:.1f} GB <= {crit_gb:.0f} GB (즉시 확보 필요 · 반복 경보 대상)"
    if free_gb <= warn_gb:
        return "WARN", f"시작 경고! 여유 공간 {free_gb:.1f} GB <= {warn_gb:.0f} GB (작업 전 공간 확보 권장)"
    if free_gb >= 500.0:
        return "OPTIMAL", f"최상 정상 ({free_gb:.1f} GB >= 500 GB)"
    return "NORMAL", f"정상 ({free_gb:.1f} GB > {warn_gb:.0f} GB)"


def show_windows_popup_async(title: str, message: str, critical: bool = False) -> bool:
    """Launch a non-blocking Windows MessageBox in a detached child process so CLI never hangs."""
    flags = (0x00000010 if critical else 0x00000030) | 0x00040000  # MB_ICONERROR / MB_ICONWARNING | MB_TOPMOST
    py_code = (
        "import ctypes, sys; "
        f"ctypes.windll.user32.MessageBoxW(0, {message!r}, {title!r}, {flags})"
    )
    try:
        subprocess.Popen(
            [sys.executable, "-c", py_code],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NO_WINDOW", 0),
        )
        return True
    except Exception:
        return False


def play_warning_beep(critical: bool = False) -> None:
    try:
        import winsound  # type: ignore
        if critical:
            for freq in (1200, 900, 1200):
                winsound.Beep(freq, 180)
        else:
            winsound.Beep(880, 200)
    except Exception:
        pass


def append_night_log(level: str, drive: str, free_gb: float, message: str) -> None:
    NIGHT_LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    line = f"[{now_iso()}] [{level}] {drive} free={free_gb:.1f}GB | {message}\n"
    with NIGHT_LOG_FILE.open("a", encoding="utf-8") as fp:
        fp.write(line)


def get_target_drive_info(drive_letter: str, simulate_free_gb: float | None) -> dict:
    target = drive_letter.rstrip(":\\/").upper() + ":"
    u = shutil.disk_usage(target + "\\")
    total_gb = round(u.total / (1024**3), 1)
    free_gb = round(simulate_free_gb, 1) if simulate_free_gb is not None else round(u.free / (1024**3), 1)
    used_gb = round(max(0.0, total_gb - free_gb), 1)
    pct_used = round((used_gb / total_gb) * 100, 1) if total_gb else 0.0
    return {
        "drive": target,
        "total_gb": total_gb,
        "used_gb": used_gb,
        "free_gb": free_gb,
        "pct_used": pct_used,
        "simulated": simulate_free_gb is not None,
    }


def cmd_scan(args: argparse.Namespace) -> int:
    t0 = time.perf_counter()
    info = get_target_drive_info(args.drive, args.simulate_free_gb)
    cache_gb = scan_drivefs_cache_gb() if args.cache_scan else None
    effective_free_gb = round(info["free_gb"] + cache_gb, 1) if cache_gb is not None else info["free_gb"]
    level, msg = classify_free_gb(info["free_gb"], args.warn_gb, args.crit_gb)
    all_drives = list_drives()
    elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)

    popup_fired = False
    if args.nightmode:
        # Nightmode active: NEVER block with popups; log silently only if WARN/CRITICAL
        if level in ("WARN", "CRITICAL"):
            append_night_log(level, info["drive"], info["free_gb"], f"(NIGHTMODE 무중단 계속) {msg}")
    else:
        if level in ("WARN", "CRITICAL") and args.popup:
            title = (
                f"[ZZ-OS 13 위험경보] {info['drive']} 용량 {info['free_gb']:.1f}GB 이하!"
                if level == "CRITICAL"
                else f"[ZZ-OS 13 시작 경고] {info['drive']} 여유 용량 {info['free_gb']:.1f}GB"
            )
            body = (
                f"{msg}\n\n"
                f"- 대상 드라이브: {info['drive']} (전체 {info['total_gb']} GB 중 여유 {info['free_gb']} GB)\n"
                + (f"- DriveFS 대기 캐시: {cache_gb} GB\n" if cache_gb is not None else "")
                + f"- 조치 권장: `/zz13xray deep`으로 대용량 폴더 확인 후 공간 확보"
            )
            popup_fired = show_windows_popup_async(title, body, critical=(level == "CRITICAL"))
            if level == "CRITICAL" and not args.no_beep:
                play_warning_beep(critical=True)

    payload = {
        "module": "zz13xray",
        "checked_at": now_iso(),
        "elapsed_ms": elapsed_ms,
        "nightmode_nonblocking": args.nightmode,
        "target": info,
        "drivefs_cache_gb": cache_gb,
        "effective_free_gb": effective_free_gb,
        "level": level,
        "message": msg,
        "popup_fired": popup_fired,
        "warn_threshold_gb": args.warn_gb,
        "crit_threshold_gb": args.crit_gb,
        "all_drives": all_drives,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0 if level in ("OPTIMAL", "NORMAL") else (3 if level == "CRITICAL" else 2)

    print("=" * 78)
    print(f"  [ZZ-OS 13] /zz13xray (= /zzxray · /zz엑스레이) — 저장용량 초고속 관제 ({elapsed_ms} ms)")
    print("=" * 78)
    sim_tag = " [SIMULATED TEST]" if info["simulated"] else ""
    print(f"  판정 등급   : [{level}]{sim_tag} {msg}")
    print(f"  대상 드라이브: {info['drive']} 전체 {info['total_gb']} GB | 사용 {info['used_gb']} GB ({info['pct_used']}%) | 즉시 여유 {info['free_gb']} GB")
    if cache_gb is not None:
        print(f"  DriveFS 캐시: {cache_gb} GB (캐시 환원 시 실질 여유 약 {effective_free_gb} GB)")
    else:
        print("  DriveFS 캐시: 초고속 모드 생략 (정밀 확인: `--cache-scan` 또는 `deep`)")
    print(f"  경보 기준   : 시작 경고창 <= {args.warn_gb:.0f} GB | 반복 위험경보 <= {args.crit_gb:.0f} GB")
    if args.nightmode:
        print(f"  야간 모드   : ACTIVE (팝업 차단 0% · 무중단 계속 진행 · 로그: {NIGHT_LOG_FILE})")
    elif popup_fired:
        print("  경고창 알림 : Windows 경고 팝업창 발령 완료 (비차단)")
    print("-" * 78)
    print("  [연결된 전체 드라이브]")
    for d in all_drives:
        print(f"    • {d['drive']:<3} 전체 {d['total_gb']:>7.1f} GB | 사용 {d['used_gb']:>7.1f} GB ({d['pct_used']:>5.1f}%) | 여유 {d['free_gb']:>7.1f} GB")
    print("=" * 78)
    if args.nightmode:
        return 0
    return 0 if level in ("OPTIMAL", "NORMAL") else (3 if level == "CRITICAL" else 2)


def cmd_preflight(args: argparse.Namespace) -> int:
    """Pre-flight storage gate BEFORE starting /zz10nightmode."""
    info = get_target_drive_info(args.drive, args.simulate_free_gb)
    needed_gb = round(max(0.0, args.min_gb - info["free_gb"]), 1)
    ok = info["free_gb"] >= args.min_gb
    cache_gb = scan_drivefs_cache_gb() if (not ok or args.cache_scan) else None

    print("=" * 78)
    print("  [ZZ-OS 13 PREFLIGHT] /zz10nightmode 착수 전 저장공간 사전 확보 점검")
    print("=" * 78)
    print(f"  대상 드라이브 : {info['drive']} 현재 여유 {info['free_gb']} GB / 목표 최소 확보 {args.min_gb:.0f} GB")
    if cache_gb is not None:
        print(f"  DriveFS 캐시  : {cache_gb} GB")
    if ok:
        print(f"  [PASS] 야간 대용량 작업 착수 공간 충분! ({info['free_gb']} GB >= {args.min_gb:.0f} GB)")
        print("  -> 야간작업 시작 후에는 `--nightmode` 비차단 감시로 1초도 쉬지 않고 끝까지 완주합니다.")
        print("=" * 78)
        return 0

    print(f"  [HOLD — 사전 공간 확보 필요] 목표 대비 {needed_gb} GB 부족합니다!")
    print("  -> 야간작업이 시작되면 중단 없이 달려야 하므로, 착수 전 아래 대용량 폴더에서 먼저 공간을 확보하세요:")
    print("-" * 78)
    for row in top_cleanup_candidates()[:7]:
        print(f"    • {row['size_gb']:>7.2f} GB | {row['label']:<22} | {row['path']}")
    print("-" * 78)
    if args.popup:
        show_windows_popup_async(
            "[ZZ-OS 13 야간작업 사전 경고] 저장공간 사전 확보 필요",
            f"야간작업 착수 전 {info['drive']} 여유 공간이 {info['free_gb']} GB입니다.\n"
            f"최소 {args.min_gb:.0f} GB 이상 확보 후 /zz10nightmode를 시작하세요 ({needed_gb} GB 부족).",
            critical=(info["free_gb"] <= args.crit_gb),
        )
    print("  [원칙] /zz13xray는 100% 읽기 전용입니다. 파일 삭제·이동은 본부장님 확인 후 진행하세요.")
    print("=" * 78)
    return 2


def cmd_watch(args: argparse.Namespace) -> int:
    print("=" * 78)
    mode_txt = "NIGHTMODE 무중단 로그 전용 (팝업/중단 0%)" if args.nightmode else "일반 감시 (<=100GB 위험경보 반복 발령)"
    print(f"  [ZZ-OS 13 WATCH] /zz13xray 실시간 저장용량 파수꾼 — {mode_txt}")
    print("=" * 78)
    print(f"  대상: {args.drive} | 주기: {args.interval}s | 경고 <= {args.warn_gb:.0f}GB | 위험반복 <= {args.crit_gb:.0f}GB")
    if args.nightmode:
        print(f"  야간 로그: {NIGHT_LOG_FILE} (작업 중단 절대 금지)")

    warn_shown = False
    tick = 0
    try:
        while True:
            tick += 1
            info = get_target_drive_info(args.drive, args.simulate_free_gb)
            level, msg = classify_free_gb(info["free_gb"], args.warn_gb, args.crit_gb)
            print(f"  [{now_iso()}][tick {tick}] {info['drive']} free={info['free_gb']:.1f}GB -> {level}")

            if args.nightmode:
                if level in ("WARN", "CRITICAL"):
                    append_night_log(level, info["drive"], info["free_gb"], f"tick={tick} | 무중단 계속")
            else:
                if level == "CRITICAL":
                    # Repeat alarm on EVERY tick while <= 100GB!
                    print(f"    🚨 [반복 위험경보 #{tick}] {msg}")
                    if args.popup:
                        show_windows_popup_async(
                            f"[ZZ-OS 13 반복 위험경보 #{tick}] {info['drive']} {info['free_gb']:.1f}GB!",
                            f"{msg}\n\n저장공간이 {args.crit_gb:.0f}GB 이하로 떨어졌습니다. 즉시 공간을 확보해 주세요!",
                            critical=True,
                        )
                    if not args.no_beep:
                        play_warning_beep(critical=True)
                elif level == "WARN" and not warn_shown:
                    warn_shown = True
                    print(f"    ⚠️ [시작 경고 1회] {msg}")
                    if args.popup:
                        show_windows_popup_async(
                            f"[ZZ-OS 13 시작 경고] {info['drive']} {info['free_gb']:.1f}GB",
                            f"{msg}\n\n작업 전 공간 확보를 권장합니다.",
                            critical=False,
                        )

            if args.max_ticks > 0 and tick >= args.max_ticks:
                break
            time.sleep(max(1, args.interval))
    except KeyboardInterrupt:
        print("  [STOPPED] 사용자 중지(Ctrl+C)로 감시를 종료했습니다.")
    print("=" * 78)
    return 0


def cmd_deep(args: argparse.Namespace) -> int:
    info = get_target_drive_info(args.drive, args.simulate_free_gb)
    print("=" * 78)
    print(f"  [ZZ-OS 13 DEEP X-RAY] {info['drive']} 주요 폴더별 용량 정밀 진단 (읽기 전용)")
    print("=" * 78)
    print(f"  현재 여유: {info['free_gb']} GB / 전체 {info['total_gb']} GB")
    print("-" * 78)
    for idx, row in enumerate(top_cleanup_candidates(), 1):
        print(f"    {idx:02d}. {row['size_gb']:>7.2f} GB | {row['label']:<22} | {row['path']}")
    print("=" * 78)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zzxray_engine.py",
        description="ZZ-OS [13] /zz13xray (= /zzxray · /zz엑스레이) 저장용량 경보·관제 엔진",
    )
    sub = parser.add_subparsers(dest="command")

    def add_common(p: argparse.ArgumentParser) -> None:
        p.add_argument("--drive", default="C:", help="점검 드라이브 (기본 C:)")
        p.add_argument("--warn-gb", type=float, default=WARN_GB_DEFAULT, help="시작 경고 기준 GB (기본 300)")
        p.add_argument("--crit-gb", type=float, default=CRIT_GB_DEFAULT, help="반복 위험경보 기준 GB (기본 100)")
        p.add_argument("--simulate-free-gb", type=float, default=None, help="테스트용 가상 여유 용량(GB)")

    p_sc = sub.add_parser("scan", help="초고속 용량 진단 + 300GB 시작경고 / 100GB 위험경보 (기본)")
    add_common(p_sc)
    p_sc.add_argument("--cache-scan", action="store_true", help="Google DriveFS 대기 캐시 용량 정밀 합산 포함")
    p_sc.add_argument("--no-popup", dest="popup", action="store_false", default=True, help="Windows 팝업창 비활성화")
    p_sc.add_argument("--no-beep", action="store_true", help="비프음 비활성화")
    p_sc.add_argument("--nightmode", action="store_true", help="/zz10nightmode 실행 중 비차단 모드(팝업 0%%)")
    p_sc.add_argument("--json", action="store_true")

    p_pf = sub.add_parser("preflight", help="/zz10nightmode 착수 전 저장공간 사전 확보 검증")
    add_common(p_pf)
    p_pf.add_argument("--min-gb", type=float, default=WARN_GB_DEFAULT, help="야간작업 착수 전 최소 확보 기준 GB (기본 300)")
    p_pf.add_argument("--cache-scan", action="store_true", help="PASS 시에도 DriveFS 캐시 정밀 합산 포함")
    p_pf.add_argument("--no-popup", dest="popup", action="store_false", default=True)

    p_wt = sub.add_parser("watch", help="실시간 감시 (<=100GB 반복 위험경보 / --nightmode 시 비차단 로그)")
    add_common(p_wt)
    p_wt.add_argument("--interval", type=int, default=60, help="점검 주기(초, 기본 60)")
    p_wt.add_argument("--max-ticks", type=int, default=0, help="최대 반복 횟수 (0=무한)")
    p_wt.add_argument("--no-popup", dest="popup", action="store_false", default=True)
    p_wt.add_argument("--no-beep", action="store_true")
    p_wt.add_argument("--nightmode", action="store_true", help="야간작업 중 팝업·중단 없이 로그만 기록")

    p_dp = sub.add_parser("deep", help="주요 폴더별 용량 X-레이 정밀 분석")
    add_common(p_dp)

    args = parser.parse_args(argv)
    if args.command is None:
        return cmd_scan(
            argparse.Namespace(
                drive="C:",
                warn_gb=WARN_GB_DEFAULT,
                crit_gb=CRIT_GB_DEFAULT,
                simulate_free_gb=None,
                cache_scan=False,
                popup=True,
                no_beep=False,
                nightmode=False,
                json=False,
            )
        )
    if args.command == "scan":
        return cmd_scan(args)
    if args.command == "preflight":
        return cmd_preflight(args)
    if args.command == "watch":
        return cmd_watch(args)
    if args.command == "deep":
        return cmd_deep(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
