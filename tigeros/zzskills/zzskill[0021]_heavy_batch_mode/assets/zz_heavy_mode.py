#!/usr/bin/env python3
"""
/zz대용량연속작업 (zz_heavy_mode.py) — 대용량 밤샘 무중단 팩토리 모드 엔진
- 2시간 동영상 3편 동시 복제, 대규모 AI 학습·추론, 20TB 대량 동기화 등 장시간 무인 작업용 PC 7대 최적화
- 관리자 권한 불필요 · 외부 패키지 0개(Python 표준 라이브러리 전용) · 어느 Windows PC에서나 즉시 공유·실행 가능
- 모드:
    on (기본)  : 대용량 밤샘 무중단 세팅 적용 (AC 절전/최대절전/디스크절전 0분 + C: 용량 사전 점검 + 체크리스트)
    status     : 현재 전원·디스크·무중단 준비 상태 진단
    off        : 일상 절전 모드 원상복구 (AC 절전 30분)
    keep-awake : 현재 창이 열려 있는 동안 Windows API(SetThreadExecutionState)로 절전 원천 차단
"""
from __future__ import annotations

import argparse
import ctypes
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

KST = timezone(timedelta(hours=9))


def now_iso() -> str:
    return datetime.now(KST).strftime("%Y-%m-%d %H:%M:%S KST")


def run_powercfg(args: list[str]) -> tuple[int, str]:
    res = subprocess.run(
        ["powercfg", *args],
        capture_output=True,
        text=True,
        encoding="mbcs",
        errors="replace",
    )
    out = (res.stdout or "") + (res.stderr or "")
    return res.returncode, out.strip()


def query_active_scheme() -> str:
    rc, out = run_powercfg(["/getactivescheme"])
    if rc == 0 and out:
        return out.splitlines()[0].strip()
    return "(조회 불가)"


def query_ac_timeouts() -> dict[str, str]:
    """현재 활성 전원 관리 옵션의 AC(전원 연결) 절전/최대절전/디스크/모니터 타임아웃 조회."""
    aliases = {
        "절전(Standby)": ("SUB_SLEEP", "STANDBYIDLE"),
        "최대절전(Hibernate)": ("SUB_SLEEP", "HIBERNATEIDLE"),
        "디스크 끄기(Disk)": ("SUB_DISK", "DISKIDLE"),
        "모니터 끄기(Monitor)": ("SUB_VIDEO", "VIDEOIDLE"),
    }
    results: dict[str, str] = {}
    for label, (sub, setting) in aliases.items():
        rc, out = run_powercfg(["/q", "SCHEME_CURRENT", sub, setting])
        if rc != 0:
            results[label] = "확인불가"
            continue
        # AC 값(16진수 초 단위) 추출
        m = re.search(r"AC[^:\n]*:\s*0x([0-9a-fA-F]+)", out)
        if not m:
            # 한글 Windows: '현재 AC 전원 설정 인덱스: 0x00000000'
            m = re.search(r"AC.*0x([0-9a-fA-F]+)", out)
        if m:
            secs = int(m.group(1), 16)
            results[label] = "0분 (무중단 ON)" if secs == 0 else f"{secs // 60}분"
        else:
            results[label] = "확인불가"
    return results


def check_c_drive() -> tuple[float, float, str]:
    u = shutil.disk_usage("C:\\")
    total_gb = u.total / (1024 ** 3)
    free_gb = u.free / (1024 ** 3)
    if free_gb >= 300:
        verdict = "[PASS] 300 GB 이상 — 2시간 동영상 다중 동시 복제 충분!"
    elif free_gb >= 80:
        verdict = "[OK] 80~300 GB — 일반 대용량 작업 가능 (대형 3편 동시 진행 시 여유 확인 권장)"
    else:
        verdict = "[WARN] 80 GB 미만 — 대용량 작업 중 디스크 풀 위험! 먼저 /zz엑스레이 점검 권장"
    return total_gb, free_gb, verdict


def print_status_banner(title: str) -> None:
    scheme = query_active_scheme()
    timeouts = query_ac_timeouts()
    c_total, c_free, c_verdict = check_c_drive()

    print("=" * 78)
    print(f"[/zz야간대용량] {title} ({now_iso()})")
    print("=" * 78)
    print(f"  활성 전원 구성  : {scheme}")
    print("  [전원(AC) 연결 시 타임아웃 실측]")
    for k, v in timeouts.items():
        print(f"    - {k:<22}: {v}")
    print("-" * 78)
    print(f"  C: 드라이브 여유: {c_free:.1f} GB / {c_total:.1f} GB")
    print(f"  저장공간 판정   : {c_verdict}")
    print("-" * 78)
    print("  [밤샘 대용량 연속작업 4대 현장 체크리스트]")
    print("    1) 충전기(AC 전원 어댑터)가 콘센트에 꽂혀 있는지 확인")
    print("    2) 노트북 덮개를 닫지 말고 열어두기 (화면만 꺼져도 작업은 100% 계속됨)")
    print("    3) PowerShell 창 안을 마우스로 클릭해 선택(드래그)하지 말기 (클릭 시 일시정지 함정)")
    print("    4) 작업 전 Windows 업데이트 재부팅 보류(사용 시간 설정) 확인")
    print("=" * 78)


def cmd_on(args: argparse.Namespace) -> int:
    # 1) AC 절전(Standby) 0분
    run_powercfg(["/change", "standby-timeout-ac", "0"])
    # 2) AC 최대절전(Hibernate) 0분 (3시간 뒤 자동 최대절전 함정 차단!)
    run_powercfg(["/change", "hibernate-timeout-ac", "0"])
    # 3) AC 디스크 끄기 0분 (대용량 I/O 끊김 차단!)
    run_powercfg(["/change", "disk-timeout-ac", "0"])
    # 4) 모니터 화면만 10분 뒤 끄기 (전기·발열 절약, 내부 작업은 100% 유지; --keep-screen 시 0)
    mon_min = "0" if args.keep_screen else str(args.monitor_min)
    run_powercfg(["/change", "monitor-timeout-ac", mon_min])

    print_status_banner("밤샘 무중단 대용량 팩토리 모드 [ON] 적용 완료!")
    print("  -> 일상 절전 모드(30분)로 되돌리려면: .\\zzheavy.ps1 off")
    return 0


def cmd_off(_args: argparse.Namespace) -> int:
    run_powercfg(["/change", "standby-timeout-ac", "30"])
    run_powercfg(["/change", "hibernate-timeout-ac", "180"])
    run_powercfg(["/change", "disk-timeout-ac", "20"])
    run_powercfg(["/change", "monitor-timeout-ac", "10"])
    print_status_banner("일상 절전 모드 [OFF / 원상복구] 적용 완료!")
    return 0


def cmd_status(_args: argparse.Namespace) -> int:
    print_status_banner("현재 대용량 연속작업 준비 상태 진단")
    return 0


def cmd_keep_awake(_args: argparse.Namespace) -> int:
    """Windows 커널 SetThreadExecutionState로 현재 프로세스 실행 중 절전 원천 차단."""
    ES_CONTINUOUS = 0x80000000
    ES_SYSTEM_REQUIRED = 0x00000001
    print("=" * 78)
    print(f"[/zz야간대용량 keep-awake] Windows 커널 절전 방지 심장박동 시작 ({now_iso()})")
    print("  - 이 창이 열려 있는 동안 PC가 절대 절전 모드에 들어가지 않습니다.")
    print("  - 종료하려면 Ctrl + C 를 누르세요.")
    print("=" * 78)
    try:
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
        while True:
            time.sleep(60)
            ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
    except KeyboardInterrupt:
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
        print("\n[keep-awake 종료] 정상 해제되었습니다.")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="/zz야간대용량 — 밤샘 무중단 대용량 작업 PC 최적화 엔진")
    sub = p.add_subparsers(dest="mode")

    p_on = sub.add_parser("on", help="대용량 밤샘 무중단 모드 ON (AC 절전/최대절전/디스크 0분)")
    p_on.add_argument("--monitor-min", type=int, default=10, help="화면만 끄는 시간(분, 기본 10분)")
    p_on.add_argument("--keep-screen", action="store_true", help="화면도 끄지 않음(0분)")

    sub.add_parser("status", help="현재 전원·디스크 무중단 준비 상태 진단")
    sub.add_parser("off", help="일상 절전 모드(30분)로 원상복구")
    sub.add_parser("keep-awake", help="창이 열려있는 동안 커널 절전 차단 유지")

    args = p.parse_args(argv)
    mode = args.mode or "on"
    if mode == "on":
        if not hasattr(args, "keep_screen"):
            args.keep_screen = False
            args.monitor_min = 10
        return cmd_on(args)
    if mode == "off":
        return cmd_off(args)
    if mode == "status":
        return cmd_status(args)
    if mode == "keep-awake":
        return cmd_keep_awake(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
