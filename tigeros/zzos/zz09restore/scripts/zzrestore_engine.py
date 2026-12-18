#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 09: /zz09restore (= /zzrestore · /zz복원)
===============================================================================
/zz08diet로 축소·아카이브한 대화를 원래 화면 그대로 100% 복원하는 3중 복구 엔진 (v2.0)

[3중 복원 모드]
  1. 기본 브리핑      : 원본 대화 ID 및 `/resume <원본ID>` / `agy --resume <원본ID>` 원래 화면 100% 복귀 경로 + 파일 링크
  2. 브라우저 모두보기 : `--open` — 저장된 검색형 채팅 HTML(`conversation/[NNN]_diet_FULL_*.html`) 즉시 실행
  3. 터미널 원문 출력 : `--print` (또는 `--tail N`으로 마지막 N줄) — 현재 창을 떠나지 않고 전체/구간 원문 즉시 출력
  4. 외부 터미널 복귀 : `--resume-terminal` — 외부 터미널에서 즉시 `agy --resume <원본ID>` 실행
  5. 이력 조회        : `--list` — 그동안 `/zz08diet`로 저장된 모든 스냅샷 이력 표시 (`--index K`로 과거 시점 선택 복원)

Zero external dependencies (Python 3 standard library only · 100% portable).
===============================================================================
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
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

VAULT_DIR = Path.home() / ".gemini" / "zzos" / "diet_vault"
STATE_FILE = VAULT_DIR / "latest_diet_state.json"
HISTORY_FILE = VAULT_DIR / "diet_history.json"


def load_history(state_file: Path, history_file: Path) -> list[dict]:
    if history_file.is_file():
        try:
            data = json.loads(history_file.read_text(encoding="utf-8"))
            if isinstance(data, list) and data:
                return data
        except Exception:
            pass
    if state_file.is_file():
        try:
            item = json.loads(state_file.read_text(encoding="utf-8"))
            if isinstance(item, dict):
                return [item]
        except Exception:
            pass
    return []


def fallback_scan_workspace(root: Path) -> dict | None:
    conv_dir = root / "conversation"
    if not conv_dir.is_dir():
        return None
    full_mds = sorted(conv_dir.glob("*_diet_FULL_*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not full_mds:
        return None
    full_md = full_mds[0]
    stamp_part = full_md.stem.split("_diet_FULL_", 1)[-1]
    htmls = list(conv_dir.glob(f"*_diet_FULL_{stamp_part}.html"))
    handoffs = list(conv_dir.glob(f"*_diet_HANDOFF_{stamp_part}.md"))
    return {
        "conv_id": "(로컬 conversation 폴더 복구본)",
        "workspace": str(root),
        "saved_at": "",
        "total_turns": 0,
        "archived_top_turns": 0,
        "kept_recent_turns": 0,
        "full_md": str(full_md),
        "full_html": str(htmls[0]) if htmls else "",
        "handoff_md": str(handoffs[0]) if handoffs else "",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zzrestore_engine.py",
        description="ZZ-OS [09] /zz09restore (= /zzrestore · /zz복원) 대화 100% 원복 엔진",
    )
    parser.add_argument("--dir", default=".", help="현재 작업 폴더 (글로벌 기록 없을 때 로컬 conversation/ 탐색용)")
    parser.add_argument("--index", type=int, default=0, help="복원할 백업 이력 인덱스 (0=가장 최신)")
    parser.add_argument("--list", action="store_true", help="복원 가능한 /zz08diet 백업 목록 조회")
    parser.add_argument("--open", action="store_true", help="브라우저로 검색형 전체 대화 HTML 열기")
    parser.add_argument("--print", dest="print_all", action="store_true", help="터미널에 전체 대화 원문 출력")
    parser.add_argument("--tail", type=int, default=0, help="원문 MD의 마지막 N줄만 출력")
    parser.add_argument("--resume-terminal", action="store_true", help="외부 터미널에서 `agy --resume <원본ID>` 즉시 실행")
    parser.add_argument("--state-file", default=str(STATE_FILE), help="상태 파일 경로 (테스트용 오버라이드)")
    parser.add_argument("--history-file", default=str(HISTORY_FILE), help="이력 파일 경로 (테스트용 오버라이드)")
    parser.add_argument("--json", action="store_true", help="JSON 결과 출력")
    args = parser.parse_args(argv)

    history = load_history(Path(args.state_file), Path(args.history_file))

    if args.list:
        print("=" * 78)
        print("  [ZZ-OS 09] /zz09restore (= /zzrestore · /zz복원) — 복원 가능 백업 목록")
        print("=" * 78)
        if not history:
            print("  저장된 /zz08diet 백업이 없습니다. 먼저 /zz08diet (/zzdiet · /zz다이어트)를 실행해 주세요.")
            print("=" * 78)
            return 0
        for i, h in enumerate(history):
            print(
                f"  [{i}] {h.get('saved_at', '-')} | ID={str(h.get('conv_id', '-'))[:8]} "
                f"| 전체 {h.get('total_turns', 0)}턴 | {h.get('full_md', '')}"
            )
        print("=" * 78)
        return 0

    meta: dict | None = None
    if history and 0 <= args.index < len(history):
        meta = history[args.index]
    else:
        meta = fallback_scan_workspace(Path(args.dir).resolve())

    if not meta:
        print("[INFO] 아직 /zz08diet로 저장된 대화 백업이 없습니다. 먼저 `/zz08diet`를 실행해 주세요.")
        return 1

    full_md = Path(meta.get("full_md", "")) if meta.get("full_md") else None
    full_html = Path(meta.get("full_html", "")) if meta.get("full_html") else None
    conv_id = str(meta.get("conv_id", ""))

    if args.json:
        print(json.dumps(meta, ensure_ascii=False, indent=2))
        return 0

    if args.print_all or args.tail > 0:
        if not full_md or not full_md.is_file():
            print(f"[ERROR] 원문 백업 파일이 존재하지 않습니다: {full_md}", file=sys.stderr)
            return 1
        text = full_md.read_text(encoding="utf-8", errors="replace")
        if args.tail > 0:
            lines = text.splitlines()
            print("\n".join(lines[-args.tail:]))
        else:
            print(text)
        return 0

    print("=" * 78)
    print("  [ZZ-OS 09] /zz09restore (= /zzrestore · /zz복원) — 원래 화면 100% 복원")
    print("=" * 78)
    print(f"  원본 대화 ID   : {conv_id}")
    print(f"  백업 시각      : {meta.get('saved_at', '-')}")
    print(
        f"  전체 대화 턴   : {meta.get('total_turns', 0):,}턴 "
        f"(아카이브 {meta.get('archived_top_turns', 0):,}턴 + 유지 {meta.get('kept_recent_turns', 0):,}턴)"
    )
    print(f"  전체 원문 MD   : {meta.get('full_md', '-')}")
    print(f"  검색형 HTML    : {meta.get('full_html', '-')}")
    print(f"  리듬 승계 MD   : {meta.get('handoff_md', '-')}")
    print("-" * 78)
    print("  [3중 복원 방법]")
    if conv_id and not conv_id.startswith("("):
        print(f"    1) 원래 대화창 100% 그대로 복귀 : /resume {conv_id}")
        print(f"       (외부 터미널 직통 복귀)       : agy --resume {conv_id}")
    print("    2) 브라우저 전체 채팅 뷰어 열기 : zzrestore_engine.py --open")
    print("    3) 현재 창에 원문 바로 출력     : zzrestore_engine.py --print  (또는 --tail 80)")
    print("=" * 78)

    if args.open:
        if full_html and full_html.is_file():
            os.startfile(str(full_html))
            print("  -> [OPENED] 기본 브라우저에서 검색형 전체 대화 뷰어를 열었습니다!")
        else:
            print(f"  -> [WARN] HTML 파일을 찾을 수 없습니다: {full_html}", file=sys.stderr)

    if args.resume_terminal and conv_id and not conv_id.startswith("("):
        agy_exe = shutil.which("agy")
        if agy_exe:
            return subprocess.call([agy_exe, "--resume", conv_id], cwd=str(meta.get("workspace") or "."))
        print("[WARN] 'agy' CLI를 PATH에서 찾지 못했습니다.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
