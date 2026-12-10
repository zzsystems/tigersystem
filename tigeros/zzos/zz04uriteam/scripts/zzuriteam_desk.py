#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 04: /zz04uriteam (= /zzuriteam · /zz우리팀)
===============================================================================
우리팀 — 현재 CLI 작업과 완전히 독립된 '상시 고정업무 · 비서/관제 브리핑' 전담 엔진 (v1.0)

[AX-TWIN 팀(/zz03twinteam)과의 완전한 역할 분리]
- /zz03twinteam (트윈팀): 현재 작업에 본부장님 대신 처음부터 끝까지 참여·개입해 관리감독·문제점 도출
- /zz04uriteam  (우리팀): 현재 CLI 작업과 무관하게 '미리 시켜놓은 고정업무' 5대 영역을 상시 수행·브리핑

[5대 전담 고정업무 영역]
  (1) morning  : 아침에 하루 일과 알려주기 (아침 브리핑)
  (2) evening  : 저녁에 오늘 진행된 일 정리해서 알려주기 (저녁 마감 결산)
  (3) api      : 외부 API와 연동된 고정적 반복업무의 실행결과 알려주기
  (4) incident : 수시로 일어난 돌발업무의 처리결과 정리해주기
  (5) event    : 기타 각종 행사, 연락, 이벤트 등등 알려주기

Zero external dependencies (Python 3 standard library only · 100% portable).
Default independent store: C:\\Users\\note\\.gemini\\zzos\\uriteam_desk.json
===============================================================================
"""
from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

DEFAULT_STORE = Path.home() / ".gemini" / "zzos" / "uriteam_desk.json"

CATEGORIES = {
    "morning": {
        "no": "(1)",
        "prefix": "M",
        "title": "아침 일과 브리핑",
        "desc": "아침에 오늘 하루 일과·일정·우선순위 알려주기",
    },
    "evening": {
        "no": "(2)",
        "prefix": "E",
        "title": "저녁 일일 결산",
        "desc": "저녁에 오늘 진행된 일·완료/이월 사항 정리해서 알려주기",
    },
    "api": {
        "no": "(3)",
        "prefix": "A",
        "title": "외부 API 고정 반복업무",
        "desc": "외부 API·자동화와 연동된 고정 반복업무 실행결과 보고",
    },
    "incident": {
        "no": "(4)",
        "prefix": "I",
        "title": "수시 돌발업무 처리결과",
        "desc": "수시로 발생한 돌발업무의 접수·처리경과·최종결과 정리",
    },
    "event": {
        "no": "(5)",
        "prefix": "V",
        "title": "각종 행사·연락·이벤트",
        "desc": "각종 행사, 미팅, 연락 팔로업, 기념일 및 중요 이벤트 알림",
    },
}


def now_str() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def today_str() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d")


def load_store(store_path: Path) -> dict:
    if store_path.exists():
        try:
            data = json.loads(store_path.read_text(encoding="utf-8"))
            if isinstance(data, dict) and isinstance(data.get("items"), list):
                return data
        except Exception:
            pass
    return {
        "version": "1.0",
        "module": "zz04uriteam",
        "updated_at": now_str(),
        "items": [],
    }


def save_store(store_path: Path, data: dict) -> None:
    store_path.parent.mkdir(parents=True, exist_ok=True)
    data["updated_at"] = now_str()
    store_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


def next_id(items: list[dict], cat: str) -> str:
    prefix = CATEGORIES[cat]["prefix"]
    max_n = 0
    for it in items:
        cid = str(it.get("id", ""))
        if cid.startswith(prefix) and cid[1:].isdigit():
            max_n = max(max_n, int(cid[1:]))
    return f"{prefix}{max_n + 1:03d}"


def active_items(data: dict, cat: str | None = None) -> list[dict]:
    out = [it for it in data.get("items", []) if it.get("status") != "ARCHIVED"]
    if cat:
        out = [it for it in out if it.get("category") == cat]
    return out


def format_item_line(it: dict) -> str:
    cid = it.get("id", "???")
    status = it.get("status", "OPEN")
    title = it.get("title", "")
    sched = it.get("schedule", "")
    src = it.get("source", "")
    last_res = it.get("last_result", "")
    meta_parts = []
    if sched:
        meta_parts.append(f"일정:{sched}")
    if src:
        meta_parts.append(f"연동/대상:{src}")
    meta = f" ({' | '.join(meta_parts)})" if meta_parts else ""
    line = f"    • [{cid}][{status}] {title}{meta}"
    if last_res:
        line += f"\n      └─ 최근결과({it.get('last_run_at', '-')}): {last_res}"
    elif it.get("note"):
        line += f"\n      └─ 메모: {it['note']}"
    return line


def cmd_brief(args: argparse.Namespace) -> int:
    store_path = Path(args.store).resolve()
    data = load_store(store_path)
    if not store_path.exists():
        save_store(store_path, data)

    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return 0

    print("=" * 76)
    print("  [ZZ-OS 04] /zz04uriteam (= /zzuriteam · /zz우리팀) — 규칙 기반 복수 고정업무 팀")
    print("  ※ 현재 CLI 문답(/zz03twinteam)과 무관하게 '미리 정한 복수 업무를 정해진 규칙대로 수행'")
    print("=" * 76)
    print(f"  기준 시각 : {now_str()}  |  독립 장부 : {store_path}")
    print("-" * 76)
    for cat_key, meta in CATEGORIES.items():
        items = active_items(data, cat_key)
        print(f"  {meta['no']} {meta['title']} [{cat_key}] — {len(items)}건")
        if not items:
            print(f"      (미등록 — `add --cat {cat_key} --title \"...\"`로 고정업무 등록 가능)")
        else:
            for it in items:
                print(format_item_line(it))
    print("-" * 76)
    print("  [자동화 연동] 아침/저녁/주기 브리핑은 Antigravity CLI `/schedule` cron 데몬과 결합 가능")
    print("  [역할 구분]   현재 CLI 문답 돕는 팀 = /zz트윈팀(03) | 미리 정한 복수 고정업무 = /zz우리팀(04)")
    print("=" * 76)
    return 0


def cmd_category(args: argparse.Namespace, cat_key: str) -> int:
    store_path = Path(args.store).resolve()
    data = load_store(store_path)
    if not store_path.exists():
        save_store(store_path, data)

    meta = CATEGORIES[cat_key]
    items = active_items(data, cat_key)

    print("=" * 76)
    print(f"  [ZZ-OS 04 우리팀] {meta['no']} {meta['title']} ({today_str()})")
    print(f"  역할: {meta['desc']}")
    print("=" * 76)
    if not items:
        print(f"  등록된 항목이 없습니다. (`add --cat {cat_key} --title \"...\"`로 등록하세요)")
    else:
        for it in items:
            print(format_item_line(it))

    if cat_key == "morning":
        events = active_items(data, "event")
        if events:
            print("-" * 76)
            print(f"  [연계 참고] (5) 행사·연락·이벤트 ({len(events)}건)")
            for it in events:
                print(format_item_line(it))
    elif cat_key == "evening":
        incidents = active_items(data, "incident")
        apis = active_items(data, "api")
        if apis or incidents:
            print("-" * 76)
            print(f"  [오늘 결산 연계] (3) 외부 API {len(apis)}건 · (4) 수시 돌발업무 {len(incidents)}건")
            for it in apis + incidents:
                print(format_item_line(it))
    print("=" * 76)
    return 0


def cmd_add(args: argparse.Namespace) -> int:
    store_path = Path(args.store).resolve()
    data = load_store(store_path)
    cid = next_id(data["items"], args.cat)
    item = {
        "id": cid,
        "category": args.cat,
        "title": args.title.strip(),
        "schedule": args.schedule.strip(),
        "source": args.source.strip(),
        "note": args.note.strip(),
        "status": args.status,
        "created_at": now_str(),
        "last_run_at": "",
        "last_result": "",
        "history": [],
    }
    data["items"].append(item)
    save_store(store_path, data)
    meta = CATEGORIES[args.cat]
    print(f"[ADDED] [{cid}] {meta['no']} {meta['title']} :: {item['title']}")
    return 0


def cmd_log(args: argparse.Namespace) -> int:
    store_path = Path(args.store).resolve()
    data = load_store(store_path)
    target = None
    for it in data["items"]:
        if str(it.get("id", "")).upper() == args.id.strip().upper():
            target = it
            break
    if target is None:
        print(f"[ERROR] Item ID not found: {args.id}", file=sys.stderr)
        return 1

    ts = now_str()
    target["status"] = args.status
    target["last_run_at"] = ts
    target["last_result"] = args.result.strip()
    target.setdefault("history", []).append(
        {"at": ts, "status": args.status, "result": args.result.strip()}
    )
    save_store(store_path, data)
    print(f"[LOGGED] [{target['id']}][{args.status}] {target['title']} -> {target['last_result']}")
    return 0


def cmd_archive(args: argparse.Namespace) -> int:
    store_path = Path(args.store).resolve()
    data = load_store(store_path)
    for it in data["items"]:
        if str(it.get("id", "")).upper() == args.id.strip().upper():
            it["status"] = "ARCHIVED"
            it["archived_at"] = now_str()
            save_store(store_path, data)
            print(f"[ARCHIVED] [{it['id']}] {it['title']} (물리 삭제 금지 · 이력 보존)")
            return 0
    print(f"[ERROR] Item ID not found: {args.id}", file=sys.stderr)
    return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zzuriteam_desk.py",
        description="ZZ-OS [04] /zz04uriteam 상시 고정업무 · 비서/관제 브리핑 엔진",
    )
    parser.add_argument("--store", default=str(DEFAULT_STORE), help="독립 장부 JSON 경로")
    sub = parser.add_subparsers(dest="command")

    p_brief = sub.add_parser("brief", help="5대 고정업무 통합 브리핑 (기본 실행)")
    p_brief.add_argument("--json", action="store_true")

    sub.add_parser("morning", help="(1) 아침 하루일과 브리핑")
    sub.add_parser("evening", help="(2) 저녁 오늘 진행 업무 결산")
    sub.add_parser("api", help="(3) 외부 API 연동 고정 반복업무 실행결과")
    sub.add_parser("incident", help="(4) 수시 돌발업무 처리결과")
    sub.add_parser("event", help="(5) 각종 행사·연락·이벤트 알림")

    p_add = sub.add_parser("add", help="신규 고정업무·돌발업무·이벤트 등록")
    p_add.add_argument("--cat", choices=list(CATEGORIES.keys()), required=True)
    p_add.add_argument("--title", required=True, help="업무/이벤트 제목")
    p_add.add_argument("--schedule", default="", help="주기 또는 시각 (예: 매일 08:30, 매시간)")
    p_add.add_argument("--source", default="", help="연동 외부 API / 담당자 / 장소")
    p_add.add_argument("--note", default="", help="상세 메모")
    p_add.add_argument("--status", choices=["OPEN", "ACTIVE", "OK", "WARN", "FAIL", "DONE"], default="ACTIVE")

    p_log = sub.add_parser("log", help="실행결과 또는 처리결과 기록")
    p_log.add_argument("--id", required=True, help="항목 ID (예: A001, I001)")
    p_log.add_argument("--status", choices=["OPEN", "ACTIVE", "OK", "WARN", "FAIL", "DONE"], default="OK")
    p_log.add_argument("--result", required=True, help="실행/처리 결과 요약")

    p_arc = sub.add_parser("archive", help="항목 보관 처리 (물리 삭제 금지)")
    p_arc.add_argument("--id", required=True, help="항목 ID")

    args = parser.parse_args(argv)
    if args.command is None:
        args.json = False
        return cmd_brief(args)
    if args.command == "brief":
        return cmd_brief(args)
    if args.command in CATEGORIES:
        return cmd_category(args, args.command)
    if args.command == "add":
        return cmd_add(args)
    if args.command == "log":
        return cmd_log(args)
    if args.command == "archive":
        return cmd_archive(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
