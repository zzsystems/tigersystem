#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 12: /zz12dod (= /zzdod · /zz완료체크)
===============================================================================
Definition of Done (완료 기준 실측 체크 & 성적서 발행) 엔진 (v1.0)
짝꿍 과업 모듈: /zz11sow (= /zzsow · /zz과업지시서)

[핵심 역할]
1. `/zz11sow`로 발행된 `prompt/[NNN]_sow_*.md`의 정량 완료기준(C01..CM) 및 필수 산출물(D01..DK)을
   1:1 자동 로드하여 누락 없는 완료 체크리스트 생성 (`template`) 및 실측 채점 (`check`)
2. 가짜 완료 0% 원천 차단(Zero Fake Pass Guard):
   - 미평가 항목은 기본값 `PENDING (미검증=불합격)` 처리
   - `PASS`로 표기했으나 실측 증거가 비어 있으면 자동으로 `FAIL (증거 미제출 — 가짜 완료 차단)` 강등
3. 물리 파일 검증 (`--verify-paths`): 지정 산출물 파일의 실제 존재 여부 및 0바이트 여부 자동 실측
4. `--save` 시 현재 폴더 `result/[NNN]_dod_<slug>_완료성적서.md`에 덮어쓰기 없이 영구 발행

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


def safe_slug(text: str, default: str = "dod") -> str:
    s = re.sub(r"[^\w가-힣-]+", "_", text.strip()).strip("_")
    return s[:40] if s else default


def find_sow_meta(root: Path, explicit: str = "") -> dict | None:
    target: Path | None = None
    if explicit:
        p = Path(explicit)
        if not p.is_absolute():
            p = (root / explicit).resolve()
        target = p if p.is_file() else None
    else:
        prompt_dir = root / "prompt"
        if prompt_dir.is_dir():
            cands = sorted(prompt_dir.glob("*_sow_*.md"), key=lambda x: x.name, reverse=True)
            if cands:
                target = cands[0]
    if not target:
        return None
    text = target.read_text(encoding="utf-8", errors="replace")
    m = SOW_JSON_RE.search(text)
    if not m:
        return None
    try:
        data = json.loads(m.group(1))
        data["_file"] = str(target)
        return data
    except Exception:
        return None


def parse_results_expr(expr: str) -> dict[str, tuple[str, str]]:
    """Parse 'C01=PASS:증거1|C02=FAIL:사유2' into {'C01': ('PASS', '증거1'), ...}."""
    out: dict[str, tuple[str, str]] = {}
    if not expr.strip():
        return out
    for raw in [p.strip() for p in expr.split("|") if p.strip()]:
        if "=" not in raw:
            continue
        cid, rest = raw.split("=", 1)
        cid = cid.strip().upper()
        if ":" in rest:
            status, evidence = rest.split(":", 1)
        else:
            status, evidence = rest, ""
        out[cid] = (status.strip().upper(), evidence.strip())
    return out


def verify_physical_paths(root: Path, paths_expr: str) -> list[dict]:
    out: list[dict] = []
    if not paths_expr.strip():
        return out
    sep = "|" if "|" in paths_expr else ","
    for raw in [x.strip() for x in paths_expr.split(sep) if x.strip()]:
        p = Path(raw)
        if not p.is_absolute():
            p = (root / raw).resolve()
        if p.is_file():
            sz = p.stat().st_size
            ok = sz > 0
            out.append({"path": str(p), "ok": ok, "detail": f"FILE_OK ({sz:,} bytes)" if ok else "FAIL (0 bytes empty file)"})
        elif p.is_dir():
            cnt = sum(1 for _ in p.iterdir())
            out.append({"path": str(p), "ok": True, "detail": f"DIR_OK ({cnt} entries)"})
        else:
            out.append({"path": str(p), "ok": False, "detail": "MISSING (파일/폴더 없음)"})
    return out


def cmd_template(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    sow = find_sow_meta(root, args.sow)
    if not sow:
        print(f"[INFO] {root / 'prompt'}에서 과업지시서(SOW)를 찾지 못했습니다. 먼저 `/zz11sow`로 과업을 설정하세요.")
        return 1

    print("=" * 78)
    print(f"  [ZZ-OS 12 /zz12dod TEMPLATE] 1:1 완료체크 기준 로드 — {sow['sow_id']}")
    print("=" * 78)
    print(f"  과업명 : {sow['title']}")
    print(f"  원본   : {sow['_file']}")
    print("-" * 78)
    for c in sow["criteria"]:
        print(f"    [ ] {c['id']} : {c['item']}")
    print("-" * 78)
    sample = "|".join([f"{c['id']}=PASS:<실측증거>" for c in sow["criteria"]])
    print("  [실측 채점 명령 예시]")
    print(f'    python zzdod_engine.py check --dir "{root}" --results "{sample}" --save')
    print("=" * 78)
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    sow = find_sow_meta(root, args.sow)

    if sow:
        title = sow["title"]
        sow_id = sow["sow_id"]
        sow_file = sow["_file"]
        criteria = sow["criteria"]
        deliverables = sow["deliverables"]
    else:
        title = args.title.strip() or "단독 완료체크 (SOW 미연동)"
        sow_id = "STANDALONE"
        sow_file = "(없음 — /zz11sow 선행 권장)"
        sep = "|" if "|" in args.criteria else ","
        raw_c = [x.strip() for x in args.criteria.split(sep) if x.strip()] if args.criteria else [
            "요구된 모든 산출물이 지정 경로에 0-Error로 생성됨",
            "실제 실행 또는 테스트 출력으로 동작을 실측 증명함",
            "기존 파일 및 [001]~[999] 채번 덮어쓰기 0건 준수",
        ]
        criteria = [{"id": f"C{i:02d}", "item": c} for i, c in enumerate(raw_c, 1)]
        deliverables = []

    res_map = parse_results_expr(args.results)
    path_checks = verify_physical_paths(root, args.verify_paths)

    evaluated: list[dict] = []
    fake_pass_blocked = 0
    for c in criteria:
        cid = c["id"].upper()
        if cid in res_map:
            st, ev = res_map[cid]
            if st == "PASS" and not ev:
                st = "FAIL"
                ev = "증거 미제출 — Zero Fake Pass Guard에 의해 자동 반려"
                fake_pass_blocked += 1
            elif st not in ("PASS", "FAIL", "NA"):
                st = "FAIL"
                ev = f"알 수 없는 판정값({st}): {ev}"
        else:
            st = "PENDING"
            ev = "미검증 (실측 증거 제출 필요)"
        evaluated.append({"id": cid, "item": c["item"], "status": st, "evidence": ev})

    total_c = len(evaluated)
    passed_c = sum(1 for e in evaluated if e["status"] in ("PASS", "NA"))
    failed_paths = [p for p in path_checks if not p["ok"]]

    all_passed = (total_c > 0 and passed_c == total_c and len(failed_paths) == 0)
    pct = round((passed_c / total_c) * 100, 1) if total_c else 0.0
    verdict = "PASS (100% 충족 — 본부장님 개발완료 선포 상신 가능)" if all_passed else "FAIL / INCOMPLETE (미달 항목 보완 필요)"

    saved_file = ""
    if args.save:
        res_dir = root / "result"
        res_dir.mkdir(parents=True, exist_ok=True)
        n = next_number(res_dir)
        tag = f"[{n:03d}]"
        slug = safe_slug(title, "dod_report")
        out_md = res_dir / f"{tag}_dod_{slug}_완료성적서.md"
        if out_md.exists():
            print(f"[ERROR] File already exists (overwrite forbidden): {out_md}", file=sys.stderr)
            return 1

        md_lines = [
            f"# {tag} /zz12dod 완료체크 성적서 — {title}",
            "",
            f"- **연동 SOW ID**: `{sow_id}` (`{sow_file}`)",
            f"- **검증 시각**: {now_iso()}",
            f"- **통과율**: **{passed_c} / {total_c} ({pct}%)**",
            f"- **최종 판정**: **`{verdict}`**",
            "",
            "---",
            "",
            "## 1. 과업 완료 기준 1:1 실측 검증표 (C01~CN)",
            "| 코드 | 완료 기준 (SOW) | 판정 | 실측 증거 |",
            "| :---: | :--- | :---: | :--- |",
        ]
        for e in evaluated:
            md_lines.append(f"| `{e['id']}` | {e['item']} | **{e['status']}** | {e['evidence']} |")

        if path_checks:
            md_lines.extend([
                "",
                "## 2. 물리 산출물 존재·용량 자동 실측",
                "| 경로 | 판정 | 상세 |",
                "| :--- | :---: | :--- |",
            ])
            for p in path_checks:
                md_lines.append(f"| `{p['path']}` | **{'PASS' if p['ok'] else 'FAIL'}** | {p['detail']} |")

        if deliverables:
            md_lines.extend(["", "## 3. SOW 필수 산출물 목록 (참고)"])
            for d in deliverables:
                md_lines.append(f"- `{d['id']}`: {d['item']}")

        md_lines.extend([
            "",
            "---",
            "",
            "## 4. 최종 승인 게이트",
            f"- [{'x' if all_passed else ' '}] **자동 실측 DoD 검증**: `{passed_c}/{total_c} ({pct}%)` · 물리 파일 실패 `{len(failed_paths)}건` · 가짜 완료 차단 `{fake_pass_blocked}건`",
            "- [ ] **최고사령관 (본부장님) 최종 검수 및 '개발완료' 단독 선포**",
            "",
        ])
        out_md.write_text("\n".join(md_lines), encoding="utf-8")
        saved_file = str(out_md)

    payload = {
        "module": "zz12dod",
        "sow_id": sow_id,
        "title": title,
        "passed": passed_c,
        "total": total_c,
        "score_pct": pct,
        "all_passed": all_passed,
        "verdict": verdict,
        "fake_pass_blocked": fake_pass_blocked,
        "criteria_results": evaluated,
        "path_checks": path_checks,
        "saved_report": saved_file,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0 if all_passed else 2

    print("=" * 78)
    print("  [ZZ-OS 12] /zz12dod (= /zzdod · /zz완료체크) — 1:1 완료체크 성적서")
    print("=" * 78)
    print(f"  연동 SOW  : {sow_id} — {title}")
    print(f"  통과율    : {passed_c} / {total_c} ({pct}%)  |  물리파일 실패: {len(failed_paths)}건  |  가짜완료 차단: {fake_pass_blocked}건")
    print(f"  최종 판정 : {verdict}")
    if saved_file:
        print(f"  성적서    : {saved_file}")
    print("-" * 78)
    for e in evaluated:
        print(f"    [{e['status']:<7}] {e['id']} : {e['item']}")
        print(f"              └─ 증거: {e['evidence']}")
    if path_checks:
        print("-" * 78)
        print("  [물리 파일 자동 실측]")
        for p in path_checks:
            print(f"    [{'PASS' if p['ok'] else 'FAIL':<7}] {p['path']} -> {p['detail']}")
    print("=" * 78)
    return 0 if all_passed else 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zzdod_engine.py",
        description="ZZ-OS [12] /zz12dod (= /zzdod · /zz완료체크) SOW 1:1 완료체크 엔진",
    )
    sub = parser.add_subparsers(dest="command")

    p_tp = sub.add_parser("template", help="활성 SOW에서 1:1 완료체크 항목 로드")
    p_tp.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_tp.add_argument("--sow", default="", help="특정 SOW 파일 경로")

    p_ck = sub.add_parser("check", help="SOW 완료기준 1:1 실측 채점 및 성적서 발행")
    p_ck.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_ck.add_argument("--sow", default="", help="특정 SOW 파일 경로 (생략 시 최신 prompt/*_sow_*.md)")
    p_ck.add_argument("--title", default="", help="SOW 없이 단독 실행 시 과업 제목")
    p_ck.add_argument("--criteria", default="", help="SOW 없이 단독 실행 시 기준 (| 또는 , 구분)")
    p_ck.add_argument("--results", default="", help="항목별 실측 결과 (예: 'C01=PASS:증거1|C02=PASS:증거2')")
    p_ck.add_argument("--verify-paths", default="", help="물리 존재·용량 검증 경로 (| 또는 , 구분)")
    p_ck.add_argument("--save", action="store_true", help="result/[NNN]_dod_*_완료성적서.md 영구 저장")
    p_ck.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)
    if args.command == "template":
        return cmd_template(args)
    if args.command == "check":
        return cmd_check(args)
    return cmd_template(argparse.Namespace(dir=".", sow=""))


if __name__ == "__main__":
    raise SystemExit(main())
