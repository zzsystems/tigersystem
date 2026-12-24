#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 06: /zz06cmd (= /zzcmd · /zz커맨드)
===============================================================================
6대 지휘 기법(/graph · /grill-me · /plan · /goal · /loop · /dod) 적응형 안배 오케스트레이터 (v2.0)

[핵심 철학: 적절한 안배 (Adaptive Orchestration)]
- 모든 작업에 6대 기법을 기계적으로 과투입하지 않고, 작업의 규모(S/M/L)·모호성·위험도·반복성에 따라
  6대 기법을 [필수 ON / 조건부 COND / 생략 OFF]로 정밀 안배한다.
  1. /grill-me : 모호한 요구사항·아키텍처 갈림길·데이터 파괴 변곡점에서 사전 질문으로 오해 0% 해소
  2. /plan     : 실행 가능한 WBS 단계·책임·산출물·리스크 수립
  3. /graph    : 직렬·병렬·루프·게이트 의존성을 Mermaid DAG(flowchart TD)로 시각화
  4. /goal     : 중대형·장기 목표를 끝까지 완주하는 무정지 실행 모드
  5. /loop     : 결함/실패 시 [실행 -> 실측검증 -> 보완] 자율 반복 (조기 탈출 + 동일에러 3회 비상 브레이크)
  6. /dod      : 수치·파일·실측 증거 기반 완료 기준(Definition of Done) 최종 합격 게이트

[타 모듈과의 깔끔한 분리·연동]
- 병렬 가속이 필요한 독립 공정 -> /zz05swarm (/zzswarm · /zz병렬작업) 호출
- CLI 문답 방향이탈/시각확인 감시 -> /zz03twinteam (/zztwinteam · /zz트윈팀) 연동
- 폴더 구축·[001]~[999] 채번 -> /zz01basecamp (/zzbasecamp · /zz베이스) 연동

Zero external dependencies (Python 3 standard library only · 100% portable).
===============================================================================
"""
from __future__ import annotations

import argparse
import datetime
import json
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

AMBIGUOUS_HINTS = ("설계", "기획", "아키텍처", "재편", "추천", "선택", "전략", "방향", "정비", "신규")
RISK_HINTS = ("삭제", "배포", "운영", "DB", "마이그레이션", "결제", "보안", "양산", "전수", "덮어쓰기")
LONG_HINTS = ("전체", "풀버전", "2시간", "대량", "자동화", "파이프라인", "엔진", "구축", "완주", "양산", "시스템")


def infer_profile(task: str, size: str, ambiguous: bool, risky: bool, batch: int) -> dict:
    t = task.strip()
    is_ambiguous = ambiguous or any(k in t for k in AMBIGUOUS_HINTS)
    is_risky = risky or any(k in t for k in RISK_HINTS)
    is_long = batch >= 5 or any(k in t for k in LONG_HINTS)

    if size == "auto":
        if batch >= 10 or (is_long and is_risky):
            tier = "L"
        elif is_long or is_ambiguous or is_risky or batch >= 2:
            tier = "M"
        else:
            tier = "S"
    else:
        tier = size

    if tier == "S":
        mix = [
            ("/grill-me", "OFF" if not (is_ambiguous or is_risky) else "COND", "명확한 단발 작업은 질문 생략(위험·모호 시에만 1~2문항 확인)"),
            ("/plan", "ON (경량)", "2~4줄 핵심 실행 절차 및 대상 파일 확인"),
            ("/graph", "OFF", "선형 단순 작업 — 다이어그램 생략으로 속도 우선"),
            ("/goal", "OFF", "단기 즉시 완료 작업 — 장기 완주 모드 불필요"),
            ("/loop", "COND (최대 2회)", "실행 에러 발생 시에만 즉시 수정·재검증"),
            ("/dod", "ON (필수)", "실제 실행/파일 확인 증거로 0-Error 완료 증명"),
        ]
        sequence = ["/plan(경량)", "실행", "/loop(오류 시)", "/dod(실측 확인)"]
        companion = "단독 실행 (필요 시 /zz03twinteam 점검)"
    elif tier == "M":
        mix = [
            ("/grill-me", "ON" if (is_ambiguous or is_risky) else "COND", "설계 갈림길·요구사항 모호점 1~3개 사전 확정"),
            ("/plan", "ON (표준)", "3~7단계 WBS, 파일 경로, 책임·검증 기준 수립"),
            ("/graph", "ON", "단계 간 의존성·병렬 구간·게이트를 Mermaid DAG로 시각화"),
            ("/goal", "COND", "다단계 작업 완주 필요 시 자율 연속 진행"),
            ("/loop", "ON (최대 5회 · 조기탈출)", "DoD 미달 항목만 표적 보완 (동일 에러 3회 시 비상 브레이크)"),
            ("/dod", "ON (필수)", "정량 체크리스트(3~7항목) 전수 실측 증거 합격 판정"),
        ]
        sequence = ["/grill-me(변곡점 확인)", "/plan + /graph(WBS·DAG)", "실행" + (" + /zz05swarm" if batch >= 2 else ""), "/loop(표적 보완)", "/dod(합격 성적서)"]
        companion = "/zz05swarm(선택 병렬가속)" if batch >= 2 else "/zz03twinteam(CLI 문답 감시)"
    else:  # L
        mix = [
            ("/grill-me", "ON (필수)", "착수 전 아키텍처·범위·위험 변곡점 인터뷰로 방향 이탈 원천 차단"),
            ("/plan", "ON (상세 WBS)", "마일스톤·스테이지 게이트([0]~[7])·롤백 기준 포함 상세 계획"),
            ("/graph", "ON (필수)", "직렬 게이트 + 병렬 팬아웃(/zz05swarm) + 루프백 포함 전체 DAG 시각화"),
            ("/goal", "ON (필수)", "최종 DoD 달성까지 중간 멈춤 없는 장기·자율 완주 모드 가동"),
            ("/loop", "ON (최대 10회 · 조기탈출)", "Worker-Verifier 루프 자가치유 (동일 에러 3회 시 비상 브레이크 -> /grill-me)"),
            ("/dod", "ON (전수 감사)", "정량 DoD 전수 실측 성적서 + /zz03twinteam 레드팀 감사 + 본부장 최종 재가"),
        ]
        sequence = ["/grill-me(사전 정렬)", "/plan + /graph(전체 DAG)", "/goal × (/zz05swarm 병렬 + /loop 자가치유)", "/dod(전수 성적서)", "본부장 최종 재가"]
        companion = "/zz03twinteam(트윈팀·레드팀) + /zz05swarm(선택 병렬가속) 동시 연동 권장"

    twinteam_map = {
        "S": {"mode": "OFF", "reason": "소형·단순 작업 — /zz03twinteam OFF (초고속 단독 처리 · 부담 0%)"},
        "M": {"mode": "LIGHT_REDTEAM_GATE", "reason": "표준·설계 작업 — 완료 직전 /zz03twinteam 레드팀 경량 1회 점검 ON"},
        "L": {"mode": "FULL_TWINTEAM_AND_REDTEAM", "reason": "대형·고위험 작업 — /zz03twinteam 밀착 감독 + 독립 레드팀 풀 가동 ON"},
    }

    return {
        "task": t,
        "tier": tier,
        "tier_label": {"S": "S (경량·명확)", "M": "M (표준·설계 포함)", "L": "L (대형·장기·고위험/대량)"}[tier],
        "signals": {"ambiguous": is_ambiguous, "risky": is_risky, "long_or_complex": is_long, "batch": batch},
        "mix": [{"tool": k, "mode": m, "reason": r} for k, m, r in mix],
        "sequence": sequence,
        "companion": companion,
        "twinteam_hook": twinteam_map[tier],
    }


def run_twinteam_hook(prof: dict, target_dir: str) -> None:
    """규모별(S:OFF / M:경량 레드팀 / L:풀 감독+레드팀) /zz03twinteam 조건부 자동 실행."""
    hook = prof["twinteam_hook"]
    mode = hook["mode"]
    if mode == "OFF":
        print(f"  [TWINTEAM HOOK] OFF — {hook['reason']}")
        return
    tt_script = Path(__file__).resolve().parents[2] / "zz03twinteam" / "scripts" / "zztwinteam_engine.py"
    if not tt_script.is_file():
        print(f"  [TWINTEAM HOOK] {mode} (엔진 미발견: {tt_script})")
        return
    work_dir = target_dir or str(Path.cwd())
    if mode == "FULL_TWINTEAM_AND_REDTEAM":
        subprocess.run([sys.executable, str(tt_script), "brief", "--dir", work_dir], check=False)
    subprocess.run([sys.executable, str(tt_script), "redteam", "--dir", work_dir, "--target", prof["task"]], check=False)


def cmd_route(args: argparse.Namespace) -> int:
    prof = infer_profile(args.task, args.size, args.ambiguous, args.risky, args.batch)
    if args.json:
        print(json.dumps(prof, ensure_ascii=False, indent=2))
        return 0

    print("=" * 78)
    print("  [ZZ-OS 06] /zz06cmd (= /zzcmd · /zz커맨드) — 6대 기법 적응형 안배표")
    print("=" * 78)
    print(f"  작업 목표 : {prof['task']}")
    print(f"  판정 등급 : {prof['tier_label']}  |  배치 수량: {prof['signals']['batch']}")
    print(f"  연동 권고 : {prof['companion']}")
    print(f"  트윈팀 훅 : [{prof['twinteam_hook']['mode']}] {prof['twinteam_hook']['reason']}")
    print("-" * 78)
    print("  [6대 기법 안배 (/grill-me · /plan · /graph · /goal · /loop · /dod)]")
    for row in prof["mix"]:
        print(f"    • {row['tool']:<10} [{row['mode']:<22}] {row['reason']}")
    print("-" * 78)
    print(f"  [권장 실행 순서] {'  ➔  '.join(prof['sequence'])}")
    print("=" * 78)
    if getattr(args, "run_twinteam", False):
        run_twinteam_hook(prof, getattr(args, "dir", ""))
    return 0


def cmd_graph(args: argparse.Namespace) -> int:
    steps = [s.strip() for s in args.steps.split(",") if s.strip()]
    if not steps:
        steps = ["요구사항 정렬 (/grill-me)", "계획 수립 (/plan)", "핵심 실행", "실측 검증 (/dod)"]
    par_set = {s.strip() for s in args.parallel.split(",") if s.strip()} if args.parallel else set()

    lines = ["```mermaid", "flowchart TD"]
    lines.append(f'    START(["{args.title}"])')
    prev_nodes = ["START"]
    node_idx = 0

    i = 0
    while i < len(steps):
        if steps[i] in par_set:
            batch_steps = []
            while i < len(steps) and steps[i] in par_set:
                batch_steps.append(steps[i])
                i += 1
            par_nodes = []
            for st in batch_steps:
                node_idx += 1
                nid = f"P{node_idx}"
                safe = st.replace('"', "'")
                lines.append(f'    {nid}["[병렬] {safe}"]')
                for p in prev_nodes:
                    lines.append(f"    {p} --> {nid}")
                par_nodes.append(nid)
            prev_nodes = par_nodes
        else:
            node_idx += 1
            nid = f"S{node_idx}"
            safe = steps[i].replace('"', "'")
            lines.append(f'    {nid}["{safe}"]')
            for p in prev_nodes:
                lines.append(f"    {p} --> {nid}")
            prev_nodes = [nid]
            i += 1

    lines.append('    DOD{"/dod 완료 기준 충족?"}')
    for p in prev_nodes:
        lines.append(f"    {p} --> DOD")
    lines.append('    LOOP["/loop 결함 보완 (최대 N회 · 동일에러 3회 시 /grill-me)"]')
    lines.append('    DONE(["완료 보고 및 본부장님 최종 재가"])')
    lines.append('    DOD -- "미달 (FAIL)" --> LOOP')
    lines.append(f"    LOOP --> S1" if "S1" in "\n".join(lines) else "    LOOP --> DOD")
    lines.append('    DOD -- "합격 (PASS)" --> DONE')
    lines.append("```")
    print("\n".join(lines))
    return 0


def cmd_dod(args: argparse.Namespace) -> int:
    checks = [c.strip() for c in args.checks.split(",") if c.strip()] if args.checks else [
        "요구된 모든 산출물/파일이 지정 경로에 0-Error로 생성·수정됨",
        "실제 명령 실행 또는 테스트로 동작을 실측 증명함 (가짜 완료 0%)",
        "기존 파일·[001]~[999] 채번 덮어쓰기 및 데이터 파괴가 0건임",
        "유료 API $0.00 / 보안·비밀정보 노출 0건 준수",
    ]
    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        f"# /dod 완료 기준(Definition of Done) 검증 성적서",
        "",
        f"- **작업 목표**: {args.goal}",
        f"- **생성 시각**: {now_str}",
        f"- **판정 원칙**: 전 항목 실측 증거(명령 출력·파일 경로·테스트 결과) 확인 시에만 `PASS`",
        "",
        "| 번호 | 검증 항목 (DoD Gate) | 실측 증거 | 판정 |",
        "| :---: | :--- | :--- | :---: |",
    ]
    for idx, c in enumerate(checks, 1):
        lines.append(f"| `D{idx:02d}` | {c} | *(실측 출력/경로 기록)* | `[ ]` |")
    lines.extend([
        "",
        "## 최종 게이트",
        "- [ ] **자동/실측 검증 완료** (`/loop` 결함 0건)",
        "- [ ] **본부장님 최종 확인 / 개발완료 선포**",
    ])
    text = "\n".join(lines) + "\n"
    if args.out:
        out_path = Path(args.out).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
        print(f"[DOD_WRITTEN] {out_path}")
    else:
        print(text)
    return 0


def cmd_loop_check(args: argparse.Namespace) -> int:
    if args.passed >= args.total and args.total > 0:
        decision = "EARLY_EXIT_PASS"
        action = "DoD 전 항목 통과 — 즉시 조기 탈출 후 최종 보고로 이동"
        code = 0
    elif args.same_error_streak >= 3:
        decision = "EMERGENCY_BRAKE_GRILL_ME"
        action = "동일 에러 3회 연속 발생 — 헛바퀴 방지 비상 브레이크 발동! 즉시 /grill-me로 본부장님께 원인·대안 상신"
        code = 3
    elif args.iter >= args.max_iter:
        decision = "LIMIT_STOP_ESCALATE"
        action = f"최대 반복 한계({args.max_iter}회) 도달 — 현재까지 확보된 성과와 미해결 원인을 정리해 본부장님께 보고"
        code = 2
    else:
        decision = "CONTINUE_LOOP"
        action = f"다음 보완 회차({args.iter + 1}/{args.max_iter}) 진행 — 미달 {args.total - args.passed}건 표적 수정 후 재검증"
        code = 0

    result = {
        "decision": decision,
        "iteration": args.iter,
        "max_iter": args.max_iter,
        "passed": args.passed,
        "total": args.total,
        "same_error_streak": args.same_error_streak,
        "action": action,
    }
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f"[LOOP_DECISION] {decision} (iter {args.iter}/{args.max_iter} | DoD {args.passed}/{args.total} | streak={args.same_error_streak})")
        print(f"  -> {action}")
    return code


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zzcmd_orchestrator.py",
        description="ZZ-OS [06] /zz06cmd (= /zzcmd · /zz커맨드) 6대 기법 적응형 오케스트레이터",
    )
    sub = parser.add_subparsers(dest="command")

    p_rt = sub.add_parser("route", help="작업 규모·성격별 6대 기법 최적 안배표 산출 (기본 실행)")
    p_rt.add_argument("--task", required=True, help="작업 내용/목표 설명")
    p_rt.add_argument("--size", choices=["auto", "S", "M", "L"], default="auto", help="작업 규모 강제 지정")
    p_rt.add_argument("--ambiguous", action="store_true", help="요구사항 모호/설계 갈림길 존재")
    p_rt.add_argument("--risky", action="store_true", help="데이터 변경·배포·고위험 작업")
    p_rt.add_argument("--batch", type=int, default=1, help="반복/병렬 대상 수량")
    p_rt.add_argument("--run-twinteam", action="store_true", help="규모별(S:OFF / M:레드팀 / L:풀) /zz03twinteam 훅 자동 실행")
    p_rt.add_argument("--dir", default="", help="트윈팀 연동 대상 작업 폴더")
    p_rt.add_argument("--json", action="store_true")

    p_gr = sub.add_parser("graph", help="/graph Mermaid DAG 공정도 생성")
    p_gr.add_argument("--title", default="/zz06cmd 실행 공정 DAG", help="다이어그램 제목")
    p_gr.add_argument("--steps", required=True, help="쉼표(,)로 구분된 공정 목록")
    p_gr.add_argument("--parallel", default="", help="병렬 처리할 공정명 (쉼표 구분)")

    p_dod = sub.add_parser("dod", help="/dod 정량 완료 기준 체크리스트 생성")
    p_dod.add_argument("--goal", required=True, help="작업 목표")
    p_dod.add_argument("--checks", default="", help="쉼표(,) 구분 검증 항목")
    p_dod.add_argument("--out", default="", help="마크다운 저장 경로 (생략 시 stdout)")

    p_lp = sub.add_parser("loop-check", help="/loop 스마트 루프 지속/조기탈출/비상브레이크 판정")
    p_lp.add_argument("--iter", type=int, required=True)
    p_lp.add_argument("--max-iter", type=int, default=5)
    p_lp.add_argument("--passed", type=int, required=True)
    p_lp.add_argument("--total", type=int, required=True)
    p_lp.add_argument("--same-error-streak", type=int, default=0)
    p_lp.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)
    if args.command == "route":
        return cmd_route(args)
    if args.command == "graph":
        return cmd_graph(args)
    if args.command == "dod":
        return cmd_dod(args)
    if args.command == "loop-check":
        return cmd_loop_check(args)
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
