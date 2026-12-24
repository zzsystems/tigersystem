#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 02: /zz02start (= /zzstart)
===============================================================================
Sequential Antigravity CLI Startup Wizard & IDE Right-Sidebar Collapse Lock:
  Step 0: Enforce Antigravity IDE right Agent sidebar collapsed by default
          ("workbench.secondarySideBar.defaultVisibility": "hidden")
  Step 1: /usage   -> Run `agy usage` and display live quota remaining
  Step 2: /model   -> Run `agy models` and let user pick model (interactive) or list
  Step 3: /resume  -> Run `agy conversations list --sort age` (newest first) & pick
  Step 4: Launch `agy --model <chosen> [--resume <id>]` seamlessly!

Modes:
  - Terminal Launcher (default): Interactive 1 -> 2 -> 3 -> Launch `agy`
  - In-Session (`--in-session`): Non-interactive sequential readout inside active `agy`
  - Dry-Run (`--dry-run`)      : Non-interactive verification of all 4 steps
Zero third-party dependencies (Python 3 standard library only · 100% portable).
===============================================================================
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path


def run_agy(args: list[str], timeout: int = 20) -> tuple[int, str]:
    agy_exe = shutil.which("agy") or "agy"
    try:
        res = subprocess.run(
            [agy_exe] + args,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
        )
        out = (res.stdout or "") + (("\n" + res.stderr) if res.stderr else "")
        return res.returncode, out.strip()
    except FileNotFoundError:
        return 127, "[ERROR] 'agy' CLI not found on PATH."
    except Exception as exc:
        return 1, f"[ERROR] {exc}"


def ensure_right_sidebar_collapsed(dry_run: bool = False) -> list[dict]:
    """Ensure Antigravity IDE keeps the right Agent sidebar (secondarySideBar) collapsed."""
    appdata = os.environ.get("APPDATA", "")
    if not appdata:
        return []
    candidates = [
        Path(appdata) / "Antigravity IDE" / "User" / "settings.json",
        Path(appdata) / "Antigravity" / "User" / "settings.json",
    ]
    results = []
    for sp in candidates:
        if not sp.parent.exists():
            continue
        status = "UNCHANGED"
        if sp.is_file():
            raw = sp.read_text(encoding="utf-8", errors="replace")
            try:
                data = json.loads(raw)
            except Exception:
                results.append({"path": str(sp), "status": "SKIPPED_INVALID_JSON"})
                continue
            cur = data.get("workbench.secondarySideBar.defaultVisibility")
            if cur == "hidden":
                status = "ALREADY_LOCKED_HIDDEN"
            else:
                if not dry_run:
                    data["workbench.secondarySideBar.defaultVisibility"] = "hidden"
                    sp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
                    status = "UPDATED_TO_HIDDEN"
                else:
                    status = "WOULD_UPDATE_TO_HIDDEN"
        else:
            if not dry_run:
                sp.write_text(json.dumps({"workbench.secondarySideBar.defaultVisibility": "hidden"}, indent=2) + "\n", encoding="utf-8")
                status = "CREATED_HIDDEN"
            else:
                status = "WOULD_CREATE_HIDDEN"
        results.append({"path": str(sp), "status": status})
    return results


def parse_models(raw: str) -> list[tuple[str, str]]:
    models: list[tuple[str, str]] = []
    for line in raw.splitlines():
        s = line.strip()
        if not s or s.lower().startswith("fetching"):
            continue
        if "\t" in s:
            mid, label = s.split("\t", 1)
            models.append((mid.strip(), label.strip()))
        else:
            parts = re.split(r"\s{2,}", s, maxsplit=1)
            if len(parts) == 2:
                models.append((parts[0].strip(), parts[1].strip()))
    return models


def parse_recent_conversations(raw: str, top_n: int = 12) -> list[dict]:
    """Parse `agy conversations list --sort age --limit 0` and return newest-first top_n."""
    conv_re = re.compile(
        r"^([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})\s+"
        r"(\S+\s+\S+)\s+(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2})\s+(\S+)\s+(.*)$"
    )
    items = []
    for line in raw.splitlines():
        m = conv_re.match(line.strip())
        if m:
            items.append({
                "id": m.group(1),
                "size": m.group(2),
                "modified": m.group(3),
                "status": m.group(4),
                "title": m.group(5).strip() or "(untitled)",
            })
    # Sort strictly newest-first by modified timestamp
    items.sort(key=lambda x: x["modified"], reverse=True)
    return items[:top_n]


def print_header(title: str) -> None:
    print("\n" + "=" * 72)
    print(f"  {title}")
    print("=" * 72)


def print_uriteam_light_brief() -> None:
    """STEP 0.7: /zz04uriteam 경량 브리핑 훅 (~0.03s · 로컬 JSON 직접 조회 · 부담 0%)."""
    desk_path = Path.home() / ".gemini" / "zzos" / "uriteam_desk.json"
    print("\n[STEP 0.7] /zz04uriteam (/zz우리팀) 고정업무 경량 브리핑")
    if not desk_path.is_file():
        print("  - 등록된 고정업무 0건 (아침일과·유튜브·특강 등록: /zzuriteam add)")
        return
    try:
        data = json.loads(desk_path.read_text(encoding="utf-8"))
        items = data.get("items", []) if isinstance(data, dict) else []
        active = [x for x in items if str(x.get("status", "active")).lower() not in ("archived", "done")]
        if not active:
            print(f"  - 활성 고정업무 0건 (누적 보관 {len(items)}건) — 오늘 대기 알림 없음")
            return
        cat_labels = {"morning": "아침", "evening": "결산", "api": "API", "incident": "돌발", "event": "행사"}
        print(f"  - 활성 고정업무 {len(active)}건 (최대 5건 요약):")
        for it in active[:5]:
            c = cat_labels.get(str(it.get("category", "")).lower(), str(it.get("category", "기타")))
            title = str(it.get("title", "(제목없음)"))[:42]
            sched = str(it.get("schedule", "")).strip()
            print(f"    • [{c}] {title}" + (f" ({sched})" if sched else ""))
        if len(active) > 5:
            print(f"    ... 외 {len(active) - 5}건 전체 보기: /zzuriteam brief")
    except Exception as exc:
        print(f"  - 우리팀 장부 읽기 생략 ({exc})")


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS /zz02start (= /zzstart) — Sequential usage -> model -> resume -> agy")
    ap.add_argument("--in-session", action="store_true", help="Non-interactive sequential report for active agy chat")
    ap.add_argument("--dry-run", action="store_true", help="Test all steps without launching agy")
    ap.add_argument("--no-uriteam", action="store_true", help="Skip STEP 0.7 /zz04uriteam light briefing")
    ap.add_argument("--limit", type=int, default=10, help="Number of recent conversations to show (default: 10)")
    args = ap.parse_args()

    print("=" * 72)
    print("  [ZZ-OS /zz02start (= /zzstart)] SEQUENTIAL STARTUP SEQUENCE")
    print("=" * 72)

    # STEP 0: Collapse right Agent sidebar permanently in Antigravity IDE settings
    sb_res = ensure_right_sidebar_collapsed(dry_run=args.dry_run)
    print("\n[STEP 0] 오른쪽 Agent 패널(Secondary Side Bar) 접힘 유지 점검")
    if sb_res:
        for item in sb_res:
            print(f"  - {item['status']} : {item['path']}")
    else:
        print("  - Antigravity IDE settings.json 경로 없음 (CLI 전용 환경)")
    print("  - 참고: 이미 열려 있는 창의 오른쪽 패널 즉시 접기 단축키 -> Ctrl + Alt + B")

    # STEP 0.5: /zz17wthangeul (한글 뭉침 방지 자동 점검·적용)
    _hg = Path(__file__).resolve().parents[2] / "zz17wthangeul" / "scripts" / "zzwthangeul_engine.py"
    if _hg.is_file():
        print("\n[STEP 0.5] /zz17wthangeul (/zz반뭉한글) CLI 한글 뭉침 방지 점검")
        _hg_cmd = [sys.executable, str(_hg), "apply", "--quiet"] + (["--dry-run"] if args.dry_run else [])
        try:
            _p = subprocess.run(_hg_cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=8)
            print(_p.stdout.strip() if _p.stdout.strip() else "  - 한글 뭉침 방지 점검 완료")
        except Exception:
            pass

    # STEP 0.6: conversation/ 100% 토씨 무손실 원문 기록 절대 헌법 고정 안내
    print("\n[STEP 0.6] [절대 헌법] conversation/ 100% 토씨 무손실 원문 기록 원칙")
    print("  - 요약·축약·생략 0% 절대 금지 — transcript_full.jsonl 기반 전 턴·도구호출·실행결과 100% 원문 보존 (/zz08diet)")

    # STEP 0.7: /zz04uriteam 경량 브리핑 훅 (로컬 JSON 직접 조회 · ~0.03s)
    if not args.no_uriteam:
        print_uriteam_light_brief()

    # STEP 1: /usage
    print_header("[STEP 1/3] /usage — 실시간 계정 쿼터 잔여량")
    rc_u, out_u = run_agy(["usage"])
    print(out_u if out_u else f"(exit={rc_u})")

    # STEP 2: /model
    print_header("[STEP 2/3] /model — 사용 가능 모델 목록")
    rc_m, out_m = run_agy(["models"])
    models = parse_models(out_m)
    chosen_model = ""
    if models:
        for idx, (mid, label) in enumerate(models, 1):
            print(f"  {idx:2d}. {label:32s} ({mid})")
    else:
        print(out_m or "(모델 목록 조회 실패)")

    if not args.in_session and not args.dry_run and models:
        try:
            ans = input("\n👉 사용할 모델 번호 입력 (그냥 Enter = 현재 기본 모델 유지): ").strip()
            if ans.isdigit():
                i = int(ans)
                if 1 <= i <= len(models):
                    chosen_model = models[i - 1][0]
                    print(f"   ✅ 선택된 모델: {models[i - 1][1]} ({chosen_model})")
        except (EOFError, KeyboardInterrupt):
            return 0

    # STEP 3: /resume
    print_header(f"[STEP 3/3] /resume — 최근 대화 TOP {args.limit} (최신순)")
    rc_c, out_c = run_agy(["conversations", "list", "--sort", "age", "--limit", "0"], timeout=30)
    convs = parse_recent_conversations(out_c, top_n=args.limit)
    chosen_conv = ""
    if convs:
        print("   0. [새 대화 시작 (New Session)]")
        for idx, cv in enumerate(convs, 1):
            short_title = cv["title"][:42]
            print(f"  {idx:2d}. [{cv['modified']}] ({cv['size']:>8s}) {short_title}  [{cv['id'][:8]}]")
    else:
        print("  (저장된 최근 대화 없음)")

    if args.in_session or args.dry_run:
        print("\n" + "-" * 72)
        print("  [안내] 현재 agy 대화 안에서 전환하려면 아래 슬래시 명령을 바로 입력하세요:")
        print("    • 쿼터 상세: /usage   • 모델 변경: /model   • 이전 대화 이어하기: /resume")
        print("  [터미널 직통 실행] 새 터미널에서 `zzstart` 입력 시 1->2->3 선택 후 agy 자동 진입!")
        print("-" * 72)
        return 0

    # Interactive pick for /resume
    if convs:
        try:
            ans = input("\n👉 이어할 대화 번호 입력 (0 또는 Enter = 새 대화 시작): ").strip()
            if ans.isdigit():
                i = int(ans)
                if 1 <= i <= len(convs):
                    chosen_conv = convs[i - 1]["id"]
                    print(f"   ✅ 이어할 대화: {convs[i - 1]['title']} ({chosen_conv[:8]})")
        except (EOFError, KeyboardInterrupt):
            return 0

    # STEP 4: Launch agy with chosen model & resume ID!
    agy_exe = shutil.which("agy") or "agy"
    launch_cmd = [agy_exe]
    if chosen_model:
        launch_cmd += ["--model", chosen_model]
    if chosen_conv:
        launch_cmd += ["--resume", chosen_conv]

    print(f"\n🚀 Antigravity CLI 진입: {' '.join(launch_cmd)}\n")
    return subprocess.call(launch_cmd)


if __name__ == "__main__":
    raise SystemExit(main())
