#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 10: /zz10nightmode (= /zznightmode · /zz야간작업)
===============================================================================
야간·대용량 무중단 연속작업 통합 사령부 엔진 (v2.0)

[2대 축 통합 아키텍처]
1. PC 하드웨어 무중단 세팅 (`on` / `off` / `status` / `keep-awake`):
   - AC 절전 0분 · 최대절전 0분 · 디스크 절전 0분 · 모니터 10분 절약 · DC(배터리) 안전 보존
   - C: 및 작업 드라이브 여유공간 사전 실측 (권장 300GB+ / 최소 80GB+)
   - 커널 절전 차단 파수꾼 (Windows SetThreadExecutionState)
2. 3대 핵심 완주 명령어 일괄 통합 (`dag` / `plan`):
   - /zzdag   (Directed Acyclic Graph): Kahn 위상정렬로 순환(빙빙 도는 루프) 0건 수학적 증명 +
              앞단계에서 끝까지 한 방향으로 완주되는 Wave별 작업순서도 & Mermaid DAG 생성
   - /zzswarm (/zz05swarm 연동): 동일 Wave 내 독립 노드를 선택적 병렬 워커(N개)로 가속
   - /zzgoal  (/goal 연동): 중간 멈춤 없이 체크포인트 기반으로 최종 DoD·아침 보고서까지 연속 완주

Zero external dependencies (Python 3 standard library only · No admin required).
===============================================================================
"""
from __future__ import annotations

import argparse
import ctypes
import datetime
import json
import shutil
import subprocess
import sys
import time
from collections import defaultdict, deque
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

FIELD_TRAPS = [
    "① AC 전원 어댑터(충전기) 반드시 연결 확인 (배터리 DC 절전은 안전상 유지됨)",
    "② 노트북 덮개(Lid)는 닫지 말고 열어두기 (덮개 닫힘 시 절전 진입 방지)",
    "③ 터미널/PowerShell 창 내부 클릭(QuickEdit 일시정지) 금지",
    "④ Windows 업데이트 자동 재부팅 보류(활성 시간 연장) 확인",
]


def run_powercfg(args: list[str]) -> tuple[int, str]:
    try:
        proc = subprocess.run(
            ["powercfg"] + args,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
        )
        out = ((proc.stdout or "") + "\n" + (proc.stderr or "")).strip()
        return proc.returncode, out
    except Exception as exc:
        return 1, str(exc)


def check_disk(path: Path) -> dict:
    try:
        usage = shutil.disk_usage(str(path))
        free_gb = round(usage.free / (1024**3), 1)
        total_gb = round(usage.total / (1024**3), 1)
        pct_free = round((usage.free / usage.total) * 100, 1) if usage.total else 0.0
        grade = "OPTIMAL (300GB+)" if free_gb >= 300 else ("OK (80GB+)" if free_gb >= 80 else "WARNING (<80GB)")
        return {"drive": str(path.anchor or path), "free_gb": free_gb, "total_gb": total_gb, "pct_free": pct_free, "grade": grade}
    except Exception as exc:
        return {"drive": str(path), "free_gb": -1, "total_gb": -1, "pct_free": 0.0, "grade": f"ERROR({exc})"}


def parse_edges(edges_expr: str) -> tuple[list[str], list[tuple[str, str]]]:
    nodes_order: list[str] = []
    edges: list[tuple[str, str]] = []
    seen = set()

    def _add_node(n: str) -> None:
        if n and n not in seen:
            seen.add(n)
            nodes_order.append(n)

    for raw in [p.strip() for p in edges_expr.split(",") if p.strip()]:
        if "->" in raw:
            parts = [x.strip() for x in raw.split("->") if x.strip()]
            for p in parts:
                _add_node(p)
            for a, b in zip(parts, parts[1:]):
                edges.append((a, b))
        else:
            _add_node(raw)
    return nodes_order, edges


def analyze_dag(nodes: list[str], edges: list[tuple[str, str]]) -> dict:
    """Kahn's Topological Sort by Wave: verifies Directed Acyclic Graph (0 cycles)."""
    adj: dict[str, list[str]] = defaultdict(list)
    indeg: dict[str, int] = {n: 0 for n in nodes}
    for u, v in edges:
        if v not in adj[u]:
            adj[u].append(v)
            indeg[v] = indeg.get(v, 0) + 1
            indeg.setdefault(u, 0)

    order_idx = {n: i for i, n in enumerate(nodes)}
    ready = sorted([n for n, d in indeg.items() if d == 0], key=lambda x: order_idx.get(x, 9999))
    waves: list[list[str]] = []
    visited = 0

    while ready:
        waves.append(list(ready))
        visited += len(ready)
        next_ready: list[str] = []
        for u in ready:
            for v in adj[u]:
                indeg[v] -= 1
                if indeg[v] == 0:
                    next_ready.append(v)
        ready = sorted(next_ready, key=lambda x: order_idx.get(x, 9999))

    is_acyclic = visited == len(indeg)
    cycle_nodes = sorted([n for n, d in indeg.items() if d > 0], key=lambda x: order_idx.get(x, 9999))
    return {
        "is_acyclic": is_acyclic,
        "node_count": len(indeg),
        "edge_count": len(edges),
        "waves": waves,
        "cycle_nodes": cycle_nodes,
    }


def render_dag_mermaid(nodes: list[str], edges: list[tuple[str, str]], waves: list[list[str]]) -> str:
    id_map = {n: f"N{i+1}" for i, n in enumerate(nodes)}
    par_nodes = {n for w in waves if len(w) > 1 for n in w}
    lines = ["```mermaid", "flowchart LR"]
    for n in nodes:
        nid = id_map[n]
        safe = n.replace('"', "'")
        label = f"[병렬] {safe}" if n in par_nodes else safe
        lines.append(f'    {nid}["{label}"]')
    for u, v in edges:
        lines.append(f"    {id_map[u]} --> {id_map[v]}")
    lines.append("```")
    return "\n".join(lines)


def cmd_on(args: argparse.Namespace) -> int:
    changes = [
        (["/change", "standby-timeout-ac", "0"], "AC 절전(Standby) = 0분 (무중단)"),
        (["/change", "hibernate-timeout-ac", "0"], "AC 최대절전(Hibernate) = 0분 (무중단)"),
        (["/change", "disk-timeout-ac", "0"], "AC 디스크 절전 = 0분 (무중단)"),
        (["/change", "monitor-timeout-ac", "10"], "AC 모니터 절전 = 10분 (화면 발열·전기 절약)"),
    ]
    results = []
    ok_all = True
    for cfg_args, desc in changes:
        rc, out = run_powercfg(cfg_args)
        results.append((rc == 0, desc, out))
        if rc != 0:
            ok_all = False

    disk = check_disk(Path(args.dir).resolve())
    print("=" * 78)
    print("  [ZZ-OS 10] /zz10nightmode (= /zznightmode · /zz야간작업) — 야간 무중단 모드 ON")
    print("=" * 78)
    print("  [1. PC 하드웨어 무중단 세팅]")
    for ok, desc, out in results:
        tag = "OK" if ok else f"WARN({out})"
        print(f"    [{tag}] {desc}")
    print(f"    [INFO] 배터리(DC) 절전 정책은 안전상 그대로 보존됨")
    print(f"    [DISK] {disk['drive']} 여유: {disk['free_gb']} GB / {disk['total_gb']} GB ({disk['pct_free']}%) -> {disk['grade']}")
    print("-" * 78)
    print("  [2. 야간 대용량 완주 3대 통합 명령어 + /zz13xray 무중단 연동]")
    print("    • /zz13xray: 착수 전(preflight) 300GB+ 사전 확보 -> 본작업 중(--nightmode) 팝업 차단 0% 무중단")
    print("    • /zzdag   : 빙빙 도는 순환(Cycle) 0건 검증 + 앞단계→끝단계 한 방향 Wave 순서도")
    print("    • /zzswarm : 동일 Wave 내 독립 공정만 선택적 병렬작업(/zz05swarm) 가속")
    print("    • /zzgoal  : 체크포인트 기반 중간 멈춤 없는 최종 DoD·아침 결산까지 연속 완주")
    print("-" * 78)
    print("  [3. 현장 4대 함정 체크리스트]")
    for trap in FIELD_TRAPS:
        print(f"    {trap}")
    print("=" * 78)
    return 0 if ok_all else 1


def cmd_off(args: argparse.Namespace) -> int:
    changes = [
        (["/change", "standby-timeout-ac", "30"], "AC 절전(Standby) = 30분 (일상 복구)"),
        (["/change", "hibernate-timeout-ac", "180"], "AC 최대절전(Hibernate) = 180분 (일상 복구)"),
        (["/change", "disk-timeout-ac", "20"], "AC 디스크 절전 = 20분 (일상 복구)"),
        (["/change", "monitor-timeout-ac", "15"], "AC 모니터 절전 = 15분 (일상 복구)"),
    ]
    print("=" * 78)
    print("  [ZZ-OS 10] /zz10nightmode — 일상 절전 모드 원상복구 (OFF)")
    print("=" * 78)
    ok_all = True
    for cfg_args, desc in changes:
        rc, out = run_powercfg(cfg_args)
        print(f"    [{'OK' if rc == 0 else 'WARN'}] {desc}")
        if rc != 0:
            ok_all = False
    print("=" * 78)
    return 0 if ok_all else 1


def cmd_status(args: argparse.Namespace) -> int:
    work_path = Path(args.dir).resolve()
    disk_work = check_disk(work_path)
    disk_c = check_disk(Path("C:\\"))
    rc_scheme, out_scheme = run_powercfg(["/getactivescheme"])

    payload = {
        "module": "zz10nightmode",
        "checked_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "active_power_scheme": out_scheme if rc_scheme == 0 else "UNKNOWN",
        "disk_c": disk_c,
        "disk_workspace": disk_work,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print("=" * 78)
    print("  [ZZ-OS 10] /zz10nightmode (= /zznightmode · /zz야간작업) — 야간 준비 상태 점검")
    print("=" * 78)
    print(f"  활성 전원 구성표 : {payload['active_power_scheme']}")
    print(f"  C: 드라이브 여유 : {disk_c['free_gb']} GB / {disk_c['total_gb']} GB ({disk_c['pct_free']}%) -> {disk_c['grade']}")
    if disk_work["drive"] != disk_c["drive"]:
        print(f"  작업 드라이브    : {disk_work['drive']} 여유 {disk_work['free_gb']} GB -> {disk_work['grade']}")
    print("-" * 78)
    print("  [현장 4대 점검]")
    for trap in FIELD_TRAPS:
        print(f"    {trap}")
    print("=" * 78)
    return 0


def cmd_dag(args: argparse.Namespace) -> int:
    nodes, edges = parse_edges(args.edges)
    res = analyze_dag(nodes, edges)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
        return 0 if res["is_acyclic"] else 2

    print("=" * 78)
    print("  [ZZ-OS 10 /zzdag] Directed Acyclic Graph (무순환 한 방향 완주 순서도) 검증")
    print("=" * 78)
    print(f"  노드 수: {res['node_count']}개 | 간선(의존성) 수: {res['edge_count']}개")
    if not res["is_acyclic"]:
        print("  [FAIL — 순환(Cycle) 감지!] 빙빙 도는 무한루프 위험이 있어 실행을 차단합니다:")
        print(f"    -> 순환 연루 노드: {', '.join(res['cycle_nodes'])}")
        print("=" * 78)
        return 2

    print(f"  [PASS — DAG 무순환 증명 완료] 총 {len(res['waves'])}단계(Wave) 한 방향 완주 보장!")
    print("-" * 78)
    for idx, wave in enumerate(res["waves"], 1):
        mode = f"병렬(/zzswarm · {len(wave)}개 동시)" if len(wave) > 1 else "직렬(순차 게이트)"
        print(f"    Wave {idx:02d} [{mode:<22}] : {'  |  '.join(wave)}")
    print("-" * 78)
    print(render_dag_mermaid(nodes, edges, res["waves"]))
    print("=" * 78)
    return 0


def cmd_plan(args: argparse.Namespace) -> int:
    work_path = Path(args.dir).resolve()
    disk = check_disk(work_path)
    edges_expr = args.edges or (
        "S1_환경및규격확정->P1_병렬배치A,S1_환경및규격확정->P2_병렬배치B,"
        "S1_환경및규격확정->P3_병렬배치C,P1_병렬배치A->S2_취합및정합성,"
        "P2_병렬배치B->S2_취합및정합성,P3_병렬배치C->S2_취합및정합성,"
        "S2_취합및정합성->S3_DoD전수검증,S3_DoD전수검증->S4_아침최종보고서"
    )
    nodes, edges = parse_edges(edges_expr)
    dag = analyze_dag(nodes, edges)
    if not dag["is_acyclic"]:
        print(f"[ERROR] DAG 순환 감지 — 빙빙 도는 루프 제거 후 재실행 필요: {dag['cycle_nodes']}", file=sys.stderr)
        return 2

    print("=" * 78)
    print("  [ZZ-OS 10 NIGHT PLAN] /zz10nightmode = /zzdag + /zzswarm + /zzgoal 통합 계획")
    print("=" * 78)
    print(f"  야간 목표   : {args.goal}")
    print(f"  작업 폴더   : {work_path} (여유 {disk['free_gb']} GB -> {disk['grade']})")
    print(f"  병렬 워커   : 최대 {args.workers}개 (/zz05swarm 선택 병렬 가속)")
    print(f"  DAG 검증    : PASS (순환 0건 · {len(dag['waves'])} Wave 한 방향 완주)")
    print(f"  연속 완주   : /zzgoal 무정지 모드 (동일에러 3회 시 격리 티켓 발행 후 잔여 Wave 계속 진행)")
    print("-" * 78)
    for idx, wave in enumerate(dag["waves"], 1):
        mode = f"/zzswarm 병렬 ({len(wave)}노드)" if len(wave) > 1 else "직렬 게이트"
        print(f"    Wave {idx:02d} [{mode:<20}] : {'  |  '.join(wave)}")
    print("-" * 78)
    print(render_dag_mermaid(nodes, edges, dag["waves"]))
    print("=" * 78)
    return 0


def cmd_keep_awake(args: argparse.Namespace) -> int:
    ES_CONTINUOUS = 0x80000000
    ES_SYSTEM_REQUIRED = 0x00000001
    print("=" * 78)
    print("  [ZZ-OS 10 KEEP-AWAKE] Windows 커널 절전 차단 파수꾼 가동")
    print("=" * 78)
    if args.minutes > 0:
        print(f"  유지 시간: {args.minutes}분 (종료하려면 Ctrl+C)")
    else:
        print("  유지 시간: 무기한 (종료하려면 Ctrl+C)")
    end_ts = time.time() + args.minutes * 60 if args.minutes > 0 else None
    try:
        while True:
            ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS | ES_SYSTEM_REQUIRED)
            if end_ts and time.time() >= end_ts:
                break
            time.sleep(30)
    except KeyboardInterrupt:
        pass
    finally:
        ctypes.windll.kernel32.SetThreadExecutionState(ES_CONTINUOUS)
        print("  [RELEASED] 커널 절전 차단을 정상 해제했습니다.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zznightmode_engine.py",
        description="ZZ-OS [10] /zz10nightmode (= /zznightmode · /zz야간작업) 야간 대용량 연속완주 엔진",
    )
    sub = parser.add_subparsers(dest="command")

    p_on = sub.add_parser("on", help="야간 무중단 PC 전원 세팅 적용 + 3대 통합 명령어 브리핑")
    p_on.add_argument("--dir", default=".", help="작업 드라이브 확인용 경로")

    sub.add_parser("off", help="일상 절전 모드(30분)로 원상복구")

    p_st = sub.add_parser("status", help="현재 PC 야간 대용량 준비 상태 점검 (비변경)")
    p_st.add_argument("--dir", default=".", help="작업 드라이브 확인용 경로")
    p_st.add_argument("--json", action="store_true")

    p_dag = sub.add_parser("dag", help="/zzdag 비순환 방향 그래프(Cycle 0건) 검증 및 Wave/Mermaid 생성")
    p_dag.add_argument("--edges", required=True, help="예: 'A->B,B->C,B->D,C->E,D->E'")
    p_dag.add_argument("--json", action="store_true")

    p_pl = sub.add_parser("plan", help="/zzdag + /zzswarm + /zzgoal 야간 대용량 통합 실행 계획 생성")
    p_pl.add_argument("--dir", default=".", help="작업 폴더")
    p_pl.add_argument("--goal", required=True, help="야간 완주 목표")
    p_pl.add_argument("--edges", default="", help="DAG 간선 정의 (생략 시 표준 직병렬 완주 템플릿 사용)")
    p_pl.add_argument("--workers", type=int, default=4, help="최대 병렬 워커 수")

    p_ka = sub.add_parser("keep-awake", help="Windows 커널 절전 차단 파수꾼 가동")
    p_ka.add_argument("--minutes", type=int, default=0, help="유지 시간(분, 0=무기한)")

    args = parser.parse_args(argv)
    if args.command is None:
        return cmd_status(argparse.Namespace(dir=".", json=False))
    if args.command == "on":
        return cmd_on(args)
    if args.command == "off":
        return cmd_off(args)
    if args.command == "status":
        return cmd_status(args)
    if args.command == "dag":
        return cmd_dag(args)
    if args.command == "plan":
        return cmd_plan(args)
    if args.command == "keep-awake":
        return cmd_keep_awake(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
