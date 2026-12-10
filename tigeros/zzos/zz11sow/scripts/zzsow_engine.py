#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 11: /zz11sow (= /zzsow · /zz과업지시서)
===============================================================================
Statement of Work (과업지시서) 발행 · 기준선 고정 엔진 (v1.0)
짝꿍 검증 모듈: /zz12dod (= /zzdod · /zz완료체크)

[핵심 역할]
1. 작업 착수 전 본부장님의 과업(목표 · 범위 · 제외사항 · 필수 산출물 D01..DK · 정량 합격기준 C01..CM)을
   표준 과업지시서(SOW)로 구조화하여 현재 폴더 `prompt/[NNN]_sow_<slug>.md`에 덮어쓰기 없이 저장
2. 마크다운 내부에 기계판독용 `SOW_JSON` 블록을 함께 내장하여 외부 DB 의존 0건으로 100% 자립·이식 가능
3. `/zz12dod` 호출 시 본 SOW의 `D01..DK` 및 `C01..CM` 항목을 1:1 자동 로드하여 누락·거짓완료 0% 검증 수행

Zero external dependencies (Python 3 standard library only · 100% portable).
===============================================================================
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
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

NUM_PREFIX_RE = re.compile(r"^\[(\d{3})\]")
SOW_JSON_RE = re.compile(r"<!--\s*SOW_JSON_START\s*\n(.*?)\nSOW_JSON_END\s*-->", re.DOTALL)
SKIP_FILES = {"desktop.ini", "thumbs.db", ".ds_store", ".gitkeep"}

STAGE_NAMES = {
    0: "[0]_아이디어 (IDEA)",
    1: "[1]_PoC (개념증명)",
    2: "[2]_ProtoType (초기시제품)",
    3: "[3]_MVP (아기호랑이 임계점)",
    4: "[4]_PILOT (시험생산)",
    5: "[5]_MASS (대량양산)",
    6: "[6]_VERIFY (실측 전수 감사)",
    7: "[7]_자산화 (TigerERP 3중 저장)",
}


def now_iso() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def next_number(folder: Path) -> int:
    if not folder.exists():
        return 1
    max_n = 0
    for f in folder.iterdir():
        if f.is_file() and f.name.lower() not in SKIP_FILES:
            m = NUM_PREFIX_RE.match(f.name)
            if m:
                max_n = max(max_n, int(m.group(1)))
    return max_n + 1


def safe_slug(text: str, default: str = "task") -> str:
    s = re.sub(r"[^\w가-힣-]+", "_", text.strip()).strip("_")
    return s[:42] if s else default


def split_items(raw: str) -> list[str]:
    if not raw.strip():
        return []
    sep = "|" if "|" in raw else ","
    return [x.strip() for x in raw.split(sep) if x.strip()]


def parse_sow_file(path: Path) -> dict | None:
    if not path.is_file():
        return None
    text = path.read_text(encoding="utf-8", errors="replace")
    m = SOW_JSON_RE.search(text)
    if not m:
        return None
    try:
        data = json.loads(m.group(1))
        data["_file"] = str(path)
        return data
    except Exception:
        return None


def find_latest_sow(root: Path, explicit: str = "") -> Path | None:
    if explicit:
        p = Path(explicit)
        if not p.is_absolute():
            p = (root / explicit).resolve()
        return p if p.is_file() else None
    prompt_dir = root / "prompt"
    if not prompt_dir.is_dir():
        return None
    cands = sorted(prompt_dir.glob("*_sow_*.md"), key=lambda p: p.name, reverse=True)
    return cands[0] if cands else None


def cmd_create(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    prompt_dir = root / "prompt"
    prompt_dir.mkdir(parents=True, exist_ok=True)

    n = next_number(prompt_dir)
    tag = f"[{n:03d}]"
    slug = safe_slug(args.title, "statement_of_work")
    out_md = prompt_dir / f"{tag}_sow_{slug}.md"
    if out_md.exists():
        print(f"[ERROR] File already exists (overwrite forbidden): {out_md}", file=sys.stderr)
        return 1

    sow_id = f"SOW-{datetime.datetime.now().strftime('%Y%m%d')}-{n:03d}"
    deliverables = split_items(args.deliverables) or ["지정 경로 최종 산출물"]
    criteria = split_items(args.criteria) or [
        "과업지시서(SOW)에 명시된 모든 필수 산출물이 지정 경로에 0-Error로 생성됨",
        "실제 명령 실행 또는 테스트 출력으로 동작을 실측 증명함 (가짜 완료 0%)",
        "기존 파일 및 [001]~[999] 채번 덮어쓰기 0건 준수",
    ]
    constraints = split_items(args.constraints) or [
        "유료 API $0.00 / SOTA 오픈소스(/zzopensource) 최우선",
        "기존 파일 및 [001]~[999] 순차 채번 덮어쓰기 절대 금지",
        "본부장님 최종 재가 전 임의 '개발완료' 선언 금지",
    ]
    in_scope = split_items(args.scope) or [args.goal.strip()]
    out_scope = split_items(args.out_of_scope) or ["과업지시서에 명시되지 않은 임의 기능 확장 및 범위 이탈"]

    sow_meta = {
        "sow_id": sow_id,
        "tag": tag,
        "title": args.title.strip(),
        "goal": args.goal.strip(),
        "stage": args.stage,
        "stage_label": STAGE_NAMES[args.stage],
        "workspace": str(root),
        "created_at": now_iso(),
        "in_scope": in_scope,
        "out_of_scope": out_scope,
        "constraints": constraints,
        "deliverables": [{"id": f"D{i:02d}", "item": d} for i, d in enumerate(deliverables, 1)],
        "criteria": [{"id": f"C{i:02d}", "item": c} for i, c in enumerate(criteria, 1)],
    }

    lines = [
        f"# {tag} 과업지시서 (SOW) — {sow_meta['title']}",
        "",
        f"- **SOW ID**: `{sow_id}`",
        f"- **발행 시각**: {sow_meta['created_at']}",
        f"- **제조 단계**: {sow_meta['stage_label']}",
        f"- **작업 폴더**: `{root}`",
        f"- **짝꿍 완료검증**: `/zz12dod` (`= /zzdod` · `/zz완료체크`)",
        "",
        "---",
        "",
        "## 1. 과업 목표 (Objective)",
        sow_meta["goal"],
        "",
        "## 2. 과업 범위 (Scope)",
        "### 포함 범위 (In-Scope)",
    ]
    lines.extend([f"- {x}" for x in in_scope])
    lines.append("")
    lines.append("### 제외 범위 (Out-of-Scope)")
    lines.extend([f"- {x}" for x in out_scope])
    lines.extend([
        "",
        "## 3. 필수 산출물 (Deliverables)",
        "| 코드 | 필수 산출물 / 대상 경로 |",
        "| :---: | :--- |",
    ])
    for d in sow_meta["deliverables"]:
        lines.append(f"| `{d['id']}` | {d['item']} |")

    lines.extend([
        "",
        "## 4. 정량 완료 기준 (`/zz12dod` 1:1 검증 항목)",
        "| 코드 | 완료 합격 기준 (Definition of Done Criteria) |",
        "| :---: | :--- |",
    ])
    for c in sow_meta["criteria"]:
        lines.append(f"| `{c['id']}` | {c['item']} |")

    lines.extend([
        "",
        "## 5. 절대 제약 조건 (Constraints)",
    ])
    lines.extend([f"- {x}" for x in constraints])

    lines.extend([
        "",
        "---",
        "",
        "<!-- SOW_JSON_START",
        json.dumps(sow_meta, ensure_ascii=False, indent=2),
        "SOW_JSON_END -->",
        "",
    ])

    out_md.write_text("\n".join(lines), encoding="utf-8")

    if args.json:
        sow_meta["file"] = str(out_md)
        print(json.dumps(sow_meta, ensure_ascii=False, indent=2))
        return 0

    print("=" * 78)
    print("  [ZZ-OS 11] /zz11sow (= /zzsow · /zz과업지시서) — 과업지시서(SOW) 발행 완료")
    print("=" * 78)
    print(f"  SOW ID     : {sow_id}  |  단계: {sow_meta['stage_label']}")
    print(f"  과업명     : {sow_meta['title']}")
    print(f"  저장 파일  : {out_md}")
    print(f"  산출물 수  : {len(sow_meta['deliverables'])}건 (D01~D{len(sow_meta['deliverables']):02d})")
    print(f"  합격 기준  : {len(sow_meta['criteria'])}건 (C01~C{len(sow_meta['criteria']):02d})")
    print("-" * 78)
    for c in sow_meta["criteria"]:
        print(f"    [ ] {c['id']} : {c['item']}")
    print("-" * 78)
    print("  [다음 단계] 과업 수행 완료 후 `/zz12dod` (=/zzdod · /zz완료체크)로 1:1 실측 완료검증 실행")
    print("=" * 78)
    return 0


def cmd_show(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    p = find_latest_sow(root, args.sow)
    if not p:
        print(f"[INFO] {root / 'prompt'} 폴더에 등록된 과업지시서(SOW)가 없습니다. 먼저 `/zz11sow`로 발행하세요.")
        return 1
    meta = parse_sow_file(p)
    if not meta:
        print(f"[ERROR] SOW 메타데이터를 파싱할 수 없습니다: {p}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps(meta, ensure_ascii=False, indent=2))
        return 0

    print("=" * 78)
    print(f"  [ZZ-OS 11 SOW] {meta['sow_id']} — {meta['title']}")
    print("=" * 78)
    print(f"  파일 : {p}")
    print(f"  단계 : {meta['stage_label']}  |  발행: {meta['created_at']}")
    print(f"  목표 : {meta['goal']}")
    print("-" * 78)
    print("  [필수 산출물]")
    for d in meta["deliverables"]:
        print(f"    • {d['id']} : {d['item']}")
    print("  [1:1 완료 기준 (/zz12dod 연동)]")
    for c in meta["criteria"]:
        print(f"    [ ] {c['id']} : {c['item']}")
    print("=" * 78)
    return 0


def cmd_list(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    prompt_dir = root / "prompt"
    files = sorted(prompt_dir.glob("*_sow_*.md"), key=lambda p: p.name) if prompt_dir.is_dir() else []
    print("=" * 78)
    print(f"  [ZZ-OS 11 SOW LIST] {root}")
    print("=" * 78)
    if not files:
        print("  등록된 과업지시서(SOW)가 없습니다.")
    else:
        for f in files:
            meta = parse_sow_file(f)
            if meta:
                print(f"  • {f.name} | {meta['sow_id']} | 기준 {len(meta['criteria'])}건 | {meta['title']}")
            else:
                print(f"  • {f.name}")
    print("=" * 78)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zzsow_engine.py",
        description="ZZ-OS [11] /zz11sow (= /zzsow · /zz과업지시서) 과업지시서(SOW) 발행 엔진",
    )
    sub = parser.add_subparsers(dest="command")

    p_cr = sub.add_parser("create", help="신규 과업지시서(SOW) 발행 -> prompt/[NNN]_sow_*.md")
    p_cr.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_cr.add_argument("--title", required=True, help="과업 제목")
    p_cr.add_argument("--goal", required=True, help="과업 핵심 목표")
    p_cr.add_argument("--deliverables", default="", help="필수 산출물 목록 (| 또는 , 구분)")
    p_cr.add_argument("--criteria", default="", help="정량 완료 기준 C01..CM (| 또는 , 구분)")
    p_cr.add_argument("--scope", default="", help="포함 범위 (| 또는 , 구분)")
    p_cr.add_argument("--out-of-scope", default="", help="제외 범위 (| 또는 , 구분)")
    p_cr.add_argument("--constraints", default="", help="제약 조건 (| 또는 , 구분)")
    p_cr.add_argument("--stage", type=int, choices=range(0, 8), default=3, help="제조 단계 (0~7, 기본 3=MVP)")
    p_cr.add_argument("--json", action="store_true")

    p_sh = sub.add_parser("show", help="최신(또는 지정) 과업지시서 조회")
    p_sh.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_sh.add_argument("--sow", default="", help="특정 SOW 파일 경로")
    p_sh.add_argument("--json", action="store_true")

    p_ls = sub.add_parser("list", help="폴더 내 전체 과업지시서 목록 조회")
    p_ls.add_argument("--dir", default=".", help="대상 작업 폴더")

    args = parser.parse_args(argv)
    if args.command == "create":
        return cmd_create(args)
    if args.command == "show":
        return cmd_show(args)
    if args.command == "list":
        return cmd_list(args)
    return cmd_list(argparse.Namespace(dir="."))


if __name__ == "__main__":
    raise SystemExit(main())
