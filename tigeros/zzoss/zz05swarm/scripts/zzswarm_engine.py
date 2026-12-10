#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 05: /zz05swarm (= /zzswarm · /zz병렬작업)
===============================================================================
선택적 병렬작업 가속 & 품질 동시 향상 엔진 (v1.0)

[모듈 독립성]
- /zz03twinteam(트윈팀: CLI 문답 지원·감독) 및 /zz04uriteam(우리팀: 상시 고정업무)과 완전히 별개인
  독립 '병렬작업 전문 가속 명령어'이다.
- 무분별한 전체 병렬화가 아니라, 작업 중 '꼭 필요한 독립 공정만 정밀 선별'하여 병렬로 병행하고
  동시에 품질 교차검증까지 병렬 배치함으로써 [작업 속도]와 [결과 품질]을 동시에 극대화한다.

[핵심 서브커맨드]
  1. analyze   : 워크스페이스/작업 공정 스캔 -> 직렬 필수(SERIAL) vs 병렬 선택(PARALLEL) 자동 분류 + 예상 가속비 산출
  2. plan      : 선택적 직병렬 실행 계획서 및 무충돌 연속 샤딩(Shard) 편성표 생성
  3. check     : 병렬 워커 간 동일 파일/경로 쓰기 충돌(Write-Overlap) 사전 차단 검증
  4. run-local : 로컬 CPU 독립 배치 명령 병렬 실행기 (기본 dry-run · --execute 시 실가동)

Zero external dependencies (Python 3 standard library only · 100% portable).
===============================================================================
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASECAMP_4 = ("conversation", "prompt", "result", "upload")
SERIAL_HINTS = ("확정", "승인", "재가", "초기화", "스키마", "인터페이스", "공통", "취합", "통합", "병합", "배포", "최종", "결산")
PARALLEL_HINTS = ("생성", "작성", "분석", "조사", "리서치", "번역", "변환", "렌더", "검증", "감사", "테스트", "구현", "추출", "편집", "배치")


def detect_targets(root: Path) -> list[str]:
    if not root.exists():
        return []
    basecamps: list[str] = []
    subdirs: list[str] = []
    for child in sorted(root.iterdir(), key=lambda p: p.name):
        if not child.is_dir() or child.name.startswith("."):
            continue
        if all((child / d).is_dir() for d in BASECAMP_4):
            basecamps.append(child.name)
        elif child.name not in BASECAMP_4:
            subdirs.append(child.name)
    return basecamps if basecamps else subdirs


def chunk_items(items: list[str], n: int) -> list[list[str]]:
    if not items:
        return []
    n = max(1, min(n, len(items)))
    base, rem = divmod(len(items), n)
    out: list[list[str]] = []
    start = 0
    for i in range(n):
        size = base + (1 if i < rem else 0)
        out.append(items[start : start + size])
        start += size
    return out


def recommend_runtime(unit_count: int) -> str:
    if unit_count <= 1:
        return "단일 직렬 실행 권장 (병렬 오버헤드 불필요)"
    if unit_count <= 6:
        return "Antigravity `invoke_subagent` 동시 병렬 호출 (2~6개 독립 작업 최적)"
    return "Antigravity `run_workflow` (parallel + pipeline) 또는 로컬 CPU `ThreadPoolExecutor` (7개+ 대량 배치 최적)"


def classify_steps(steps: list[str]) -> list[dict]:
    out = []
    for idx, raw in enumerate(steps, 1):
        s = raw.strip()
        if not s:
            continue
        has_serial = any(k in s for k in SERIAL_HINTS)
        has_parallel = any(k in s for k in PARALLEL_HINTS)
        if has_serial and not has_parallel:
            mode, reason = "SERIAL", "선후 의존성·공통 규격 확정 또는 최종 통합 공정"
        elif has_parallel and not has_serial:
            mode, reason = "PARALLEL", "독립 분할 가능 · 병렬 가속 및 다각도 품질 향상 적합"
        elif idx == 1 or idx == len(steps):
            mode, reason = "SERIAL", "시작 기준선 확정 또는 최종 취합/승인 게이트"
        else:
            mode, reason = "PARALLEL", "중간 실행 공정 · 입출력 분리 시 병렬 가속 가능"
        out.append({"index": idx, "step": s, "mode": mode, "reason": reason})
    return out


def cmd_analyze(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    targets = detect_targets(root)
    steps = [s.strip() for s in args.steps.split(",") if s.strip()] if args.steps else [
        "1. 요구사항·공통 규격 확정",
        "2. 대상별 핵심 산출물 생성/구현",
        "3. 품질·정합성·오류 교차 검증",
        "4. 결과 취합(Fan-in) 및 최종 확정",
    ]
    classified = classify_steps(steps)
    p_count = sum(1 for c in classified if c["mode"] == "PARALLEL")
    workers_rec = min(max(2, len(targets) // 4 if len(targets) >= 8 else len(targets)), 8) if len(targets) >= 2 else max(2, p_count)
    runtime_rec = recommend_runtime(len(targets) if targets else p_count)

    payload = {
        "module": "zz05swarm",
        "root": str(root),
        "detected_targets": len(targets),
        "target_preview": f"{targets[0]}~{targets[-1]}" if len(targets) >= 2 else (", ".join(targets) or "없음"),
        "recommended_workers": workers_rec,
        "recommended_runtime": runtime_rec,
        "steps": classified,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print("=" * 76)
    print("  [ZZ-OS 05] /zz05swarm (= /zzswarm · /zz병렬작업) — 선택적 병렬공정 분석")
    print("  ※ 꼭 필요한 독립 공정만 선별 병렬화하여 [속도]와 [품질]을 동시에 극대화")
    print("=" * 76)
    print(f"  작업 경로 : {root}")
    print(f"  감지 대상 : {len(targets)}개 ({payload['target_preview']})")
    print(f"  권장 워커 : {workers_rec}개  |  실행 엔진: {runtime_rec}")
    print("-" * 76)
    print("  [공정별 직렬(SERIAL) vs 병렬 선택(PARALLEL) 분류]")
    for c in classified:
        tag = "[병렬 선택]" if c["mode"] == "PARALLEL" else "[직렬 유지]"
        print(f"    {tag} {c['step']}")
        print(f"             └─ 근거: {c['reason']}")
    print("-" * 76)
    print("  [품질 동시 향상 원칙] 병렬 실행(속도) 직후 독립 워커 교차검증(품질)을 1세트로 결합")
    print("=" * 76)
    return 0


def cmd_plan(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    if args.tasks:
        units = [t.strip() for t in args.tasks.split(",") if t.strip()]
    else:
        units = detect_targets(root)
        if not units:
            units = [f"task_{i:02d}" for i in range(1, max(args.workers, 2) + 1)]

    workers = max(1, min(args.workers, len(units)))
    shards = chunk_items(units, workers)
    verifiers = max(1, min(args.verifiers, workers)) if args.quality_parallel else 0
    verify_shards = chunk_items(units, verifiers) if verifiers > 0 else []

    # Collision check (must be 0 overlapping unit assignments)
    flat = [u for s in shards for u in s]
    overlaps = [k for k, v in Counter(flat).items() if v > 1]

    plan_data = {
        "module": "zz05swarm",
        "goal": args.goal,
        "root": str(root),
        "total_units": len(units),
        "workers": workers,
        "verifiers": verifiers,
        "write_overlap_count": len(overlaps),
        "runtime": recommend_runtime(len(units)),
        "execution_shards": {f"worker-{i:02d}": s for i, s in enumerate(shards, 1)},
        "quality_shards": {f"verifier-{i:02d}": s for i, s in enumerate(verify_shards, 1)},
    }
    if args.json:
        print(json.dumps(plan_data, ensure_ascii=False, indent=2))
        return 0

    speedup = round(len(units) / max(1, max(len(s) for s in shards)), 2)
    print("=" * 76)
    print("  [ZZ-OS 05 SWARM PLAN] /zz05swarm (= /zzswarm · /zz병렬작업) 실행 편성표")
    print("=" * 76)
    print(f"  작업 목표   : {args.goal}")
    print(f"  병렬 대상   : {len(units)}개  |  실행 워커: {workers}개  |  품질 검증 워커: {verifiers}개")
    print(f"  예상 가속비 : 최대 {speedup}x  |  쓰기 충돌 위험: {len(overlaps)}건 (PASS)")
    print(f"  권장 런타임 : {plan_data['runtime']}")
    print("-" * 76)
    print(f"  [Phase 1 · 직렬 준비] {args.serial_pre}")
    print("     ↓")
    print(f"  [Phase 2 · 선택적 병렬 실행 (속도 가속)] — {workers}개 독립 워커 동시 가동:")
    for i, s in enumerate(shards, 1):
        label = f"{s[0]}~{s[-1]} ({len(s)}개)" if len(s) > 2 else ", ".join(s)
        print(f"     ├─ worker-{i:02d}   => {label}")
    print("     ↓")
    if verifiers > 0:
        print(f"  [Phase 3 · 병렬 교차 검증 (품질 향상)] — {verifiers}개 독립 검증관 동시 점검:")
        for i, s in enumerate(verify_shards, 1):
            label = f"{s[0]}~{s[-1]} ({len(s)}개)" if len(s) > 2 else ", ".join(s)
            print(f"     ├─ verifier-{i:02d} => {label}")
        print("     ↓")
    print(f"  [Phase 4 · 직렬 취합/확정] {args.serial_post}")
    print("=" * 76)
    return 0 if len(overlaps) == 0 else 2


def cmd_check(args: argparse.Namespace) -> int:
    # Input format: "worker1:a,b;worker2:c,d"
    groups: dict[str, list[str]] = {}
    for part in [p.strip() for p in args.assignments.split(";") if p.strip()]:
        if ":" not in part:
            continue
        w, items_str = part.split(":", 1)
        groups[w.strip()] = [x.strip() for x in items_str.split(",") if x.strip()]

    owner_map: dict[str, list[str]] = {}
    for w, items in groups.items():
        for it in items:
            owner_map.setdefault(it, []).append(w)

    conflicts = {it: ws for it, ws in owner_map.items() if len(ws) > 1}
    print("=" * 76)
    print("  [ZZ-OS 05 CONFLICT GUARD] 병렬 워커 쓰기 충돌 사전 검증")
    print("=" * 76)
    print(f"  워커 수: {len(groups)}개 | 총 배정 항목: {sum(len(v) for v in groups.values())}건 | 충돌: {len(conflicts)}건")
    if conflicts:
        print("  [FAIL] 동일 파일/폴더 중복 배정 적발 (병렬 실행 금지 -> 직렬 전환 또는 재샤딩 필요):")
        for it, ws in conflicts.items():
            print(f"    • '{it}' -> 중복 배정: {', '.join(ws)}")
        print("=" * 76)
        return 2
    print("  [PASS] 워커 간 쓰기 충돌 0건 — 안전하게 병렬 실행 가능")
    print("=" * 76)
    return 0


def cmd_run_local(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    targets = [t.strip() for t in args.targets.split(",") if t.strip()] if args.targets else detect_targets(root)
    if not targets:
        print("[ERROR] No targets found for local parallel run.", file=sys.stderr)
        return 1

    print("=" * 76)
    print(f"  [ZZ-OS 05 RUN-LOCAL] {'실제 병렬 실행' if args.execute else 'DRY-RUN 미리보기 (실행하려면 --execute 추가)'}")
    print("=" * 76)
    print(f"  Root: {root} | Targets: {len(targets)}개 | Workers: {args.workers}")
    cmds = []
    for name in targets:
        tpath = str(root / name)
        cmd_str = args.cmd.replace("{name}", name).replace("{target}", tpath)
        cmds.append((name, cmd_str))

    if not args.execute:
        for name, cmd_str in cmds[:10]:
            print(f"    [DRY] {name} => {cmd_str}")
        if len(cmds) > 10:
            print(f"    ... 외 {len(cmds) - 10}개 대상")
        print("=" * 76)
        return 0

    t0 = time.perf_counter()
    results = []

    def _run_one(item: tuple[str, str]) -> dict:
        name, cmd_str = item
        s0 = time.perf_counter()
        proc = subprocess.run(cmd_str, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
        return {
            "name": name,
            "code": proc.returncode,
            "sec": round(time.perf_counter() - s0, 3),
            "stdout_head": (proc.stdout or "").strip().splitlines()[:1],
            "stderr_head": (proc.stderr or "").strip().splitlines()[:1],
        }

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as ex:
        for res in ex.map(_run_one, cmds):
            results.append(res)

    ok_cnt = sum(1 for r in results if r["code"] == 0)
    fail_cnt = len(results) - ok_cnt
    total_sec = round(time.perf_counter() - t0, 3)
    for r in results:
        tag = "OK" if r["code"] == 0 else f"FAIL({r['code']})"
        print(f"    [{tag}] {r['name']} ({r['sec']}s)")
    print("-" * 76)
    print(f"  완료: 성공 {ok_cnt} / 실패 {fail_cnt} / 총 소요 {total_sec}s (Workers={args.workers})")
    print("=" * 76)
    return 0 if fail_cnt == 0 else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zzswarm_engine.py",
        description="ZZ-OS [05] /zz05swarm (= /zzswarm · /zz병렬작업) 선택적 병렬작업 가속 엔진",
    )
    sub = parser.add_subparsers(dest="command")

    p_an = sub.add_parser("analyze", help="공정별 직렬/병렬 선택 분석 (기본 실행)")
    p_an.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_an.add_argument("--steps", default="", help="쉼표(,)로 구분된 공정 목록")
    p_an.add_argument("--json", action="store_true")

    p_pl = sub.add_parser("plan", help="선택적 직병렬 실행·검증 편성표 산출")
    p_pl.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_pl.add_argument("--goal", default="선택적 병렬작업 속도·품질 동시 향상", help="작업 목표")
    p_pl.add_argument("--tasks", default="", help="쉼표(,)로 구분된 병렬 작업 단위 (생략 시 폴더 자동 감지)")
    p_pl.add_argument("--workers", type=int, default=4, help="병렬 실행 워커 수")
    p_pl.add_argument("--verifiers", type=int, default=2, help="병렬 품질 검증 워커 수")
    p_pl.add_argument("--no-quality-parallel", dest="quality_parallel", action="store_false", default=True)
    p_pl.add_argument("--serial-pre", default="공통 규격·입출력 인터페이스·파일 경계 확정", help="선행 직렬 공정")
    p_pl.add_argument("--serial-post", default="산출물 취합(Fan-in) · [001]~[999] 무결성 확인 · 최종 보고", help="후행 직렬 공정")
    p_pl.add_argument("--json", action="store_true")

    p_ck = sub.add_parser("check", help="병렬 워커 간 쓰기 충돌 사전 검증")
    p_ck.add_argument("--assignments", required=True, help="예: 'w1:a,b;w2:c,d'")

    p_rl = sub.add_parser("run-local", help="로컬 CPU 배치 명령 병렬 실행 (기본 dry-run)")
    p_rl.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_rl.add_argument("--targets", default="", help="쉼표(,) 구분 대상 (생략 시 자동 감지)")
    p_rl.add_argument("--cmd", required=True, help="실행 명령 템플릿 ({name}, {target} 치환)")
    p_rl.add_argument("--workers", type=int, default=4, help="동시 실행 스레드 수")
    p_rl.add_argument("--execute", action="store_true", help="실제 실행 스위치 (미지정 시 dry-run)")

    args = parser.parse_args(argv)
    if args.command is None:
        return cmd_analyze(argparse.Namespace(dir=".", steps="", json=False))
    if args.command == "analyze":
        return cmd_analyze(args)
    if args.command == "plan":
        return cmd_plan(args)
    if args.command == "check":
        return cmd_check(args)
    if args.command == "run-local":
        return cmd_run_local(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
