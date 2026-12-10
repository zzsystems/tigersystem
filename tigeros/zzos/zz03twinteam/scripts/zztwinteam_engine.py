#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 03: /zz03twinteam (= /zztwinteam · /zz트윈팀)
===============================================================================
AX-TWIN 팀 — 작업 밀착 개입 · 관리감독 · 문제점 도출 · 직병렬 복합작업체계(/zzswarm) 사령부 (v2.0)

[성격 구분]
- /zz03twinteam (AX-TWIN 팀): 현재 진행 중인 모든 작업에 본부장님을 대신해 처음부터 끝까지
  철두철미하게 참여·개입하여 작업 자체를 관리·감독하고 문제점을 도출·해결하는 실전 수행·감독 조직.
- /zz04uriteam (우리팀): 현재 CLI 작업과 완전히 무관한 '미리 시켜놓은 고정업무'(아침일과,
  저녁결산, 외부 API 반복업무, 수시 돌발업무, 행사·연락·이벤트)를 독립 수행·브리핑하는 상시 비서팀.

1. 평상시 정규조직 (4단계) + 독립 레드팀 (2단계):
   - [정규 1계층] 최고사령관 (본부장님 · 유일한 인간)
   - [정규 2계층] 총괄팀장 (Chief Orchestrator / PM AI)
   - [정규 3계층] 대장장이 (공장장 / Factory Master AI)
   - [정규 4계층] 에이전트 (실무 실행 워커 AI)
   - [독립 레드팀] 감사팀장 + 감사팀원 (Zero-Trust 상호 견제 감사 조직)
2. 대량/반복작업 스웜 전환 (직병렬 복합작업체계 — tigersystem 상설화):
   - [직렬 분해] -> [병렬 팬아웃 실행] -> [직렬 통합] -> [병렬 레드팀 감사] -> [본부장 재가]

Zero external dependencies (Python 3 standard library only · 100% portable).
===============================================================================
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import sys
from collections import Counter
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

BASECAMP_4 = ("conversation", "prompt", "result", "upload")
NUM_PREFIX_RE = re.compile(r"^\[(\d{3})\]")
SKIP_FILES = {"desktop.ini", "thumbs.db", ".ds_store", ".gitkeep"}

REGULAR_TIERS = [
    (
        "제1계층",
        "최고사령관 (본부장님 · 유일한 인간)",
        "[0]_아이디어 단독 발의권 / 전 단계([0]~[7]) 최종의사결정권 / [6]_VERIFY 후 '개발완료' 단독 선포권",
    ),
    (
        "제2계층",
        "총괄팀장 (AX-TWIN Chief Orchestrator / PM AI)",
        "본부장님 대리 밀착 관리감독 · 작업 분해 · 정규↔스웜(/zzswarm) 전환 지휘 · 실무안·레드팀 감사 통합 상신",
    ),
    (
        "제3계층",
        "대장장이 (공장장 / Factory Master AI)",
        "생산라인·도구 주조 · 직병렬 공정·샤딩 편성 · [3]_MVP(아기호랑이) 양산 뼈대 · /zzopensource($0.00) 강제",
    ),
    (
        "제4계층",
        "에이전트 (실무 실행 워커 AI)",
        "대장장이 지휘 하에 설계·개발·문서·영상·데이터 단위 실행 (스웜 전환 시 N명 병렬 워커로 확장)",
    ),
]

REDTEAM_TIERS = [
    (
        "레드팀 지휘",
        "감사팀장 (Red Team Lead AI)",
        "Zero-Trust(결함 가정) 독립 감사 총괄 · 문제점 도출 및 반려권 행사 · 본부장님 직보 감사 리포트 발행",
    ),
    (
        "레드팀 실행",
        "감사팀원 (Red Team Auditors AI)",
        "누락·거짓완료·덮어쓰기·저작권/보안·수치/경로 오류 실측 검증 (스웜 전환 시 M명 병렬 감사관으로 확장)",
    ),
]

STAGES = {
    0: {
        "code": "[0]_아이디어 (IDEA)",
        "zone": "밀가루 반죽 탐색 구역",
        "owner": "본부장님 단독 발의 (AI 임의 발의 절대 금지)",
        "criteria": [
            "본부장님의 직접 지시·키워드·프롬프트로 발의됨",
            "원본 발의 내용을 prompt/[001]~[999]에 원문 보존",
            "AX-TWIN 총괄팀장이 범위·성공 기준·정규/스웜 모드를 초안 정리",
        ],
    },
    1: {
        "code": "[1]_PoC (개념증명)",
        "zone": "밀가루 반죽 탐색 구역",
        "owner": "대장장이 + 에이전트 실행 / 감사팀장 핵심 가설 실측 검증",
        "criteria": [
            "핵심 알고리즘·기술 타당성 5~10초 또는 최소 단위 실측 완료",
            "유료 API $0.00 / SOTA 오픈소스 대안 검증 완료",
            "본부장님 PoC 통과 승인 획득",
        ],
    },
    2: {
        "code": "[2]_ProtoType (초기시제품)",
        "zone": "밀가루 반죽 탐색 구역",
        "owner": "대장장이 + 에이전트 결합 / 레드팀 인터페이스 점검",
        "criteria": [
            "핵심 모듈 간 최초 결합 및 입출력 인터페이스 골격 완성",
            "실제 샘플 데이터로 엔드투엔드 구동 확인",
            "아기호랑이([3]_MVP) 진입 전 아키텍처 확정 및 본부장님 승인",
        ],
    },
    3: {
        "code": "[3]_MVP (최소기능제품 — ★ 아기호랑이 임계점)",
        "zone": "호랑이 양산 제조 구역",
        "owner": "대장장이 양산 골격 주조 + 에이전트 정밀 구현 + 레드팀 전수 감사",
        "criteria": [
            "장난감/임시 땜질 금지 — 최종 양산(MASS)으로 직결되는 불변 아키텍처 탑재",
            "핵심 작동 원리 100% 0-Error 구현 및 실측 테스트 통과",
            "레드팀(감사팀장·감사팀원) 결함 0건 서명 후 본부장님 MVP 재가",
        ],
    },
    4: {
        "code": "[4]_PILOT (시험생산 · 부하검증)",
        "zone": "호랑이 양산 제조 구역",
        "owner": "스웜(/zzswarm) 직병렬 시험 가동 + 레드팀 스트레스 감사",
        "criteria": [
            "연속 가동/다중 배치(예: 10~30분 구간 또는 다중 샘플) 부하·싱크·누적오차 검증",
            "병목·예외·중단 복구(체크포인트) 동작 확인",
            "레드팀 시험생산 통과 판정 및 본부장님 승인",
        ],
    },
    5: {
        "code": "[5]_MASS (대량양산)",
        "zone": "호랑이 양산 제조 구역",
        "owner": "스웜(/zzswarm) 직병렬 복합작업체계 상설 가동",
        "criteria": [
            "대장장이 샤딩 편성에 따른 N개 에이전트 병렬 대량 생산 완주",
            "전 산출물 [001]~[999] 누락·중첩·덮어쓰기 0% 무결성 유지",
            "산출물 전수 취합(Fan-in) 및 일관성 검증 완료",
        ],
    },
    6: {
        "code": "[6]_VERIFY (실측 전수 감사 · 개발완료 게이트)",
        "zone": "호랑이 양산 제조 구역",
        "owner": "레드팀 전수 감사 ➔ 본부장님 '개발완료' 단독 선포",
        "criteria": [
            "감사팀장·감사팀원 Zero-Trust 전수 실측 감사 통과 (거짓 완료 0%)",
            "저작권·초상권·보안·유료 API $0.00 준수 최종 확인",
            "★ 본부장님의 '개발완료' 최종 선포 (선포 전 임의 종결 절대 금지)",
        ],
    },
    7: {
        "code": "[7]_자산화 (TigerERP 3중 영구 저장)",
        "zone": "호랑이 왕국 안착",
        "owner": "본부장님 개발완료 선포 후 총괄팀장·대장장이 영구 아카이빙",
        "criteria": [
            "제1저장소: 로컬 SSD (result/[001]~[999] & conversation/ 무손실 보존)",
            "제2저장소: TigerDB (Supabase RDBMS 메타데이터 등록 준비/반영)",
            "제3저장소: 구글드라이브 20TB 영구 백업 및 3벌식 자산 색인 갱신",
        ],
    },
}

REDTEAM_GATES = [
    ("RT-01 주권·범위 준수", "본부장님 발의/지시 범위 이탈·임의 완료 선언·독단 변경이 없는가?"),
    ("RT-02 실측 검증 (No Fake Pass)", "모든 주장·완료 보고가 실제 명령 실행/파일 확인/출력 증거로 뒷받침되는가?"),
    ("RT-03 채번·무덮어쓰기 ([001]~[999])", "4대 폴더(conversation/prompt/result/upload) 누락·중첩·덮어쓰기가 0건인가?"),
    ("RT-04 대화 무손실 아카이빙", "중요 의사결정·지시·감사 이력이 요약 누락 없이 원문 보존되는가?"),
    ("RT-05 아기호랑이 MVP 품질", "[3]_MVP 이상 작업이 양산(MASS) 직결 0-Error 정밀 공학 기준을 충족하는가?"),
    ("RT-06 오픈소스($0.00)·보안·저작권", "불필요한 유료 API 호출, 비밀키 노출, 저작권/라이선스 침해 요소가 0건인가?"),
]


def inspect_numbering(folder: Path) -> dict:
    if not folder.exists():
        return {"exists": False, "count": 0, "next_num": 1, "next_tag": "[001]", "duplicates": [], "gaps": [], "unnumbered": [], "ok": True}
    files = sorted([f for f in folder.iterdir() if f.is_file() and f.name.lower() not in SKIP_FILES], key=lambda p: p.name)
    nums: list[int] = []
    unnumbered: list[str] = []
    for f in files:
        m = NUM_PREFIX_RE.match(f.name)
        if m:
            nums.append(int(m.group(1)))
        else:
            unnumbered.append(f.name)
    counts = Counter(nums)
    duplicates = sorted([f"[{n:03d}]x{c}" for n, c in counts.items() if c > 1])
    unique_nums = sorted(counts.keys())
    gaps: list[str] = []
    if unique_nums:
        missing = sorted(set(range(1, max(unique_nums) + 1)) - set(unique_nums))
        gaps = [f"[{n:03d}]" for n in missing]
        next_num = max(unique_nums) + 1
    else:
        next_num = 1
    return {
        "exists": True,
        "count": len(files),
        "next_num": next_num,
        "next_tag": f"[{next_num:03d}]",
        "duplicates": duplicates,
        "gaps": gaps,
        "unnumbered": unnumbered,
        "ok": (not duplicates and not gaps and not unnumbered),
    }


def detect_workspace(root: Path) -> dict:
    is_single_basecamp = all((root / d).is_dir() for d in BASECAMP_4)
    child_basecamps: list[Path] = []
    if root.exists():
        for child in sorted(root.iterdir(), key=lambda p: p.name):
            if child.is_dir() and all((child / d).is_dir() for d in BASECAMP_4):
                child_basecamps.append(child)

    if len(child_basecamps) >= 2:
        recommended_mode = "SWARM (직병렬 복합작업체계)"
        workspace_type = f"MULTI_BASECAMP ({len(child_basecamps)}개 서브 베이스캠프)"
    elif is_single_basecamp:
        recommended_mode = "REGULAR (정규 4단계 + 레드팀)"
        workspace_type = "SINGLE_BASECAMP (단일 베이스캠프)"
    else:
        recommended_mode = "REGULAR (정규 4단계 + 레드팀 · /zz베이스 선행 권장)"
        workspace_type = "GENERAL_FOLDER (베이스캠프 미구축)"

    targets = child_basecamps if child_basecamps else ([root] if is_single_basecamp else [])
    total_files = 0
    issues = 0
    for t in targets:
        for d in BASECAMP_4:
            info = inspect_numbering(t / d)
            total_files += info["count"]
            if not info["ok"]:
                issues += 1

    conv_info = inspect_numbering(root / "conversation")
    res_info = inspect_numbering(root / "result")

    return {
        "root": str(root),
        "workspace_type": workspace_type,
        "recommended_mode": recommended_mode,
        "is_single_basecamp": is_single_basecamp,
        "child_basecamps": [p.name for p in child_basecamps],
        "basecamp_count": len(targets),
        "total_files": total_files,
        "numbering_issue_folders": issues,
        "next_conversation_tag": conv_info["next_tag"],
        "next_result_tag": res_info["next_tag"],
    }


def chunk_units(items: list[str], n: int) -> list[list[str]]:
    base, rem = divmod(len(items), n)
    out: list[list[str]] = []
    start = 0
    for i in range(n):
        size = base + (1 if i < rem else 0)
        out.append(items[start : start + size])
        start += size
    return out


def cmd_brief(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    ws = detect_workspace(root)
    mode_label = ws["recommended_mode"] if args.mode == "auto" else (
        "SWARM (직병렬 복합작업체계 강제 활성화)" if args.mode == "swarm" else "REGULAR (정규 4단계 + 레드팀)"
    )

    if args.json:
        print(json.dumps({"team": "AX-TWIN", "mode": mode_label, "workspace": ws}, ensure_ascii=False, indent=2))
        return 0

    print("=" * 76)
    print("  [ZZ-OS 03] /zz03twinteam (= /zztwinteam · /zz트윈팀) — 디지털트윈(AX-TWIN) 팀")
    print("  현재 CLI 문답 업무 지원 · 방향이탈 방지 · 시각확인 미비 보완 (정규 4단계 + 레드팀)")
    print("=" * 76)
    print(f"  Workspace : {ws['root']}")
    print(f"  Structure : {ws['workspace_type']}")
    print(f"  ActiveMode: {mode_label}")
    if ws["child_basecamps"]:
        preview = f"{ws['child_basecamps'][0]} ~ {ws['child_basecamps'][-1]} ({len(ws['child_basecamps'])}개)"
        print(f"  BatchUnits: {preview}")
    print(f"  Integrity : Files={ws['total_files']} | NumberingIssues={ws['numbering_issue_folders']} | NextConv={ws['next_conversation_tag']} | NextRes={ws['next_result_tag']}")
    print("-" * 76)
    print("  [정규조직 4단계 — 본부장 대리 작업 밀착 관리감독선]")
    for tier, role, desc in REGULAR_TIERS:
        print(f"    • {tier} | {role}")
        print(f"      └─ {desc}")
    print("-" * 76)
    print("  [독립 레드팀 2단계 — Zero-Trust 문제점 도출 · 상호 견제 감사]")
    for tier, role, desc in REDTEAM_TIERS:
        print(f"    • {tier} | {role}")
        print(f"      └─ {desc}")
    print("-" * 76)
    print("  [승인 흐름] [실무(총괄·대장장이·에이전트)] -> [레드팀(감사팀장·팀원)] -> [보완] -> [본부장님 최종 재가]")
    print("  [핵심 임무] (1)방향이탈 방지 (2)난해한 내용 명확화 (3)CLI 시각확인 미비·누락 선제 적발")
    print("  [모듈 분리] 트윈팀(03:/zz트윈팀) | 고정업무 우리팀(04:/zz우리팀) | 선택 병렬가속(05:/zz병렬작업)")
    print("=" * 76)
    return 0


def cmd_plan(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    ws = detect_workspace(root)
    units = ws["child_basecamps"] if ws["child_basecamps"] else [f"unit_{i:02d}" for i in range(1, max(args.workers, 1) + 1)]
    mode = args.mode
    if mode == "auto":
        mode = "swarm" if len(ws["child_basecamps"]) >= 2 else "regular"

    workers = max(1, min(args.workers, len(units))) if mode == "swarm" else 1
    auditors = max(1, min(args.auditors, workers)) if mode == "swarm" else 1

    shards = chunk_units(units, workers)
    audit_shards = chunk_units(units, auditors)

    plan_data = {
        "team": "AX-TWIN",
        "mode": mode,
        "task": args.task,
        "root": str(root),
        "total_units": len(units),
        "workers": workers,
        "auditors": auditors,
        "worker_shards": {f"agent-worker-{i+1}": s for i, s in enumerate(shards)},
        "auditor_shards": {f"redteam-auditor-{i+1}": s for i, s in enumerate(audit_shards)},
    }
    if args.json:
        print(json.dumps(plan_data, ensure_ascii=False, indent=2))
        return 0

    print("=" * 76)
    print(f"  [ZZ-OS 03 AX-TWIN PLAN] 모드: {'직병렬 복합작업체계 (/zzswarm)' if mode == 'swarm' else '정규 4단계 + 레드팀'}")
    print("=" * 76)
    print(f"  목표(Task) : {args.task}")
    print(f"  작업 단위  : {len(units)}개 | 에이전트 워커: {workers}명 | 레드팀 감사팀원: {auditors}명")
    print("-" * 76)
    print("  [AX-TWIN 직병렬 복합 파이프라인 (Hybrid Serial-Parallel DAG)]")
    print("    [S1 직렬] 제1계층 본부장님 [0]_아이디어 발의 & 목표 승인")
    print("       ↓")
    print("    [S2 직렬] 제2계층 총괄팀장 작업 분해 & 제3계층 대장장이(공장장) 공정/샤딩 주조")
    print("       ↓")
    if mode == "swarm":
        print(f"    [P1 병렬] 제4계층 에이전트 {workers}명 동시 팬아웃 실행 (각 샤드 독립 처리):")
        for i, s in enumerate(shards, 1):
            label = f"{s[0]}~{s[-1]} ({len(s)}개)" if len(s) > 2 else ", ".join(s)
            print(f"              ├─ agent-worker-{i:02d}  => {label}")
    else:
        print("    [S3 직렬] 제4계층 에이전트 단일 집중 실행")
    print("       ↓")
    print("    [S3 직렬] 대장장이(공장장) 산출물 취합(Fan-in) & 1차 통합 정합성 점검" if mode == "swarm" else "    [S4 직렬] 대장장이(공장장) 1차 정합성 점검")
    print("       ↓")
    if mode == "swarm":
        print(f"    [P2 병렬] 독립 레드팀 감사팀장 총괄 + 감사팀원 {auditors}명 교차 Zero-Trust 감사:")
        for i, s in enumerate(audit_shards, 1):
            label = f"{s[0]}~{s[-1]} ({len(s)}개)" if len(s) > 2 else ", ".join(s)
            print(f"              ├─ redteam-auditor-{i:02d} => {label}")
    else:
        print("    [S5 직렬] 독립 레드팀(감사팀장 + 감사팀원) Zero-Trust 감사 및 문제점 도출/반려")
    print("       ↓")
    print("    [S4 직렬] 결함 보완(필요 시) -> 총괄팀장 종합 상신 -> 본부장님 최종 재가 / 개발완료 선포" if mode == "swarm" else "    [S6 직렬] 결함 보완(필요 시) -> 총괄팀장 종합 상신 -> 본부장님 최종 재가 / 개발완료 선포")
    print("=" * 76)
    return 0


def cmd_redteam(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    ws = detect_workspace(root)
    print("=" * 76)
    print("  [ZZ-OS 03 AX-TWIN RED TEAM] 감사팀장 + 감사팀원 Zero-Trust 문제점 도출")
    print("=" * 76)
    print(f"  감사 대상 : {args.target}")
    print(f"  대상 경로 : {ws['root']} ({ws['workspace_type']})")
    print(f"  자동 점검 : 채번 이상 폴더 {ws['numbering_issue_folders']}건 (0건이어야 PASS)")
    print("-" * 76)
    print("  [6대 필수 감사 게이트 — 기본값: FAIL(반려), 실측 증거 확인 시에만 PASS]")
    for code, desc in REDTEAM_GATES:
        print(f"    [ ] {code} : {desc}")
    print("-" * 76)
    print("  판정 규격 : 6/6 PASS -> 감사팀장 서명 후 본부장님 최종 재가 상신")
    print("             1건 이상 FAIL -> 즉시 반려(결함 티켓 발행) -> 대장장이/에이전트 보완 재심")
    print("=" * 76)
    return 0 if ws["numbering_issue_folders"] == 0 else 2


def cmd_gate(args: argparse.Namespace) -> int:
    st = STAGES[args.stage]
    print("=" * 76)
    print(f"  [ZZ-OS 03 AX-TWIN STAGE-GATE] {st['code']}")
    print("=" * 76)
    print(f"  제조 구역 : {st['zone']}")
    print(f"  책임 주체 : {st['owner']}")
    print("-" * 76)
    print("  [통과 필수 조건]")
    for i, item in enumerate(st["criteria"], 1):
        print(f"    {i}. [ ] {item}")
    print("=" * 76)
    return 0


def cmd_archive(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    conv_dir = root / "conversation"
    conv_dir.mkdir(parents=True, exist_ok=True)
    info = inspect_numbering(conv_dir)
    next_tag = info["next_tag"]

    safe_slug = re.sub(r"[^\w가-힣-]+", "_", args.title.strip()).strip("_") or "conversation_log"
    out_file = conv_dir / f"{next_tag}_{safe_slug}.md"
    if out_file.exists():
        print(f"[ERROR] File already exists (overwrite forbidden): {out_file}", file=sys.stderr)
        return 1

    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    body = args.content.strip() if args.content else "(여기에 본부장님 지시·대화 원문을 요약 없이 100% 무손실 기록)"
    md = (
        f"# {next_tag} {args.title.strip()}\n\n"
        f"- **기록 시각**: {now_str}\n"
        f"- **지휘 체계**: `/zz03twinteam` (AX-TWIN 정규 4단계 + 독립 레드팀 / 직병렬 스웜)\n"
        f"- **보존 원칙**: 원문 100% 무손실 아카이빙 (임의 요약·축약·덮어쓰기 절대 금지)\n\n"
        f"---\n\n"
        f"## 1. 원문 기록 (Lossless Log)\n\n"
        f"{body}\n\n"
        f"---\n\n"
        f"## 2. AX-TWIN 상호 견제 및 최종 재가 서명\n"
        f"- [ ] **총괄팀장 / 대장장이**: 실행안 및 산출물 정합성 확인\n"
        f"- [ ] **레드팀 (감사팀장 · 감사팀원)**: Zero-Trust 감사 통과\n"
        f"- [ ] **최고사령관 (본부장님)**: 최종 의사결정 / 개발완료 선포\n"
    )
    out_file.write_text(md, encoding="utf-8")
    print(f"[ARCHIVE_OK] {out_file}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zztwinteam_engine.py",
        description="ZZ-OS [03] /zz03twinteam AX-TWIN 작업 개입·관리감독·직병렬 스웜 엔진",
    )
    sub = parser.add_subparsers(dest="command")

    p_brief = sub.add_parser("brief", help="AX-TWIN 조직 현황·모드 브리핑 (기본 실행)")
    p_brief.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_brief.add_argument("--mode", choices=["auto", "regular", "swarm"], default="auto")
    p_brief.add_argument("--json", action="store_true")

    p_plan = sub.add_parser("plan", help="AX-TWIN 직병렬 복합작업체계(/zzswarm) 편성표 산출")
    p_plan.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_plan.add_argument("--mode", choices=["auto", "regular", "swarm"], default="auto")
    p_plan.add_argument("--workers", type=int, default=4, help="병렬 에이전트 워커 수")
    p_plan.add_argument("--auditors", type=int, default=2, help="병렬 레드팀 감사팀원 수")
    p_plan.add_argument("--task", default="tigersystem 직병렬 복합작업 수행", help="작업 목표")
    p_plan.add_argument("--json", action="store_true")

    p_rt = sub.add_parser("redteam", help="독립 레드팀 Zero-Trust 문제점 도출·감사 게이트 가동")
    p_rt.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_rt.add_argument("--target", default="현재 작업 산출물 일체", help="감사 대상")

    p_gate = sub.add_parser("gate", help="[0]~[7] 스테이지-게이트 통과 기준 조회")
    p_gate.add_argument("--stage", type=int, choices=range(0, 8), required=True)

    p_arc = sub.add_parser("archive", help="conversation/[NNN] 무손실 아카이빙 생성")
    p_arc.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_arc.add_argument("--title", default="지휘대화_원문기록", help="기록 제목")
    p_arc.add_argument("--content", default="", help="원문 내용")

    args = parser.parse_args(argv)
    if args.command is None:
        return cmd_brief(argparse.Namespace(dir=".", mode="auto", json=False))
    if args.command == "brief":
        return cmd_brief(args)
    if args.command == "plan":
        return cmd_plan(args)
    if args.command == "redteam":
        return cmd_redteam(args)
    if args.command == "gate":
        return cmd_gate(args)
    if args.command == "archive":
        return cmd_archive(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
