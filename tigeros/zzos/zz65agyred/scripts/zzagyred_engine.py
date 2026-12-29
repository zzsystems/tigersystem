#!/usr/bin/env python3
"""
ZZ-OS [65] /zz65agyred (= /zzagyred · /zz안티레드 · /zz안티레드_적용기법)
Antigravity Ultra 5-Gate Red Team Guard & 2-Tier Quota Advisor (v1.0)
=====================================================================
- Pure Python 3 stdlib ($0.00 · Clean-Room PSF-2.0)
- Audits any project directory against the 5 structural blind spots of Antigravity CLI Ultra:
  AR-01: Google Labs Dependency & Clean-Room Internalization
  AR-02: 2-Tier Quota Discipline (Python Offload + Helium 80% / Neon·Carbon 20%)
  AR-03: SPOF & Blind Cross-Check Guard (Local /zzllm or Independent Critic)
  AR-04: Bit-Rot & R&D-vs-Production ToS Track Separation
  AR-05: Personal Account vs Enterprise Confidentiality Pre-Filter
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SCAN_EXTS = {".py", ".js", ".ts", ".html", ".md", ".ps1", ".bat", ".json"}
SKIP_DIRS = {"node_modules", ".git", ".next", "__pycache__", "_tmp_audio"}

LABS_LOCKIN_RE = re.compile(r"labs\.google|veo\d|flow\.google|stitch\.withgoogle", re.I)
BITROT_RISK_RE = re.compile(r"edge_tts|edge-tts|yt_dlp|yt-dlp|api-inference\.huggingface|cdn\.jsdelivr|unpkg\.com", re.I)
SECRET_LEAK_RE = re.compile(r"(?:AIza[0-9A-Za-z\-_]{30,}|sk-[A-Za-z0-9]{20,}|hf_[A-Za-z0-9]{20,})")


def audit_dir(target_dir: pathlib.Path) -> dict:
    files = []
    for p in target_dir.rglob("*"):
        if not p.is_file():
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.suffix.lower() in SCAN_EXTS and p.stat().st_size <= 2_000_000:
            files.append(p)

    py_cnt = sum(1 for f in files if f.suffix.lower() == ".py")
    has_sow_or_dod = any(re.search(r"_(?:sow|dod)_", f.name, re.I) for f in files)
    has_local_llm_or_offline = False
    labs_hits, bitrot_hits, secret_hits = [], [], []

    for f in files:
        txt = f.read_text(encoding="utf-8", errors="replace")
        rel = str(f.relative_to(target_dir))
        if re.search(r"127\.0\.0\.1:11434|ollama|zzllm|로컬|offline|오프라인", txt, re.I):
            has_local_llm_or_offline = True
        if LABS_LOCKIN_RE.search(txt) and f.suffix.lower() in {".py", ".js", ".ts"}:
            labs_hits.append(rel)
        if BITROT_RISK_RE.search(txt) and f.suffix.lower() in {".py", ".js", ".ts", ".html"}:
            bitrot_hits.append(rel)
        if SECRET_LEAK_RE.search(txt):
            secret_hits.append(rel)

    gates = []
    score = 0

    # AR-01 (20 pts): Zero hardcoded Labs API lock-in in executable code
    p1 = 20 if len(labs_hits) == 0 else 10
    score += p1
    gates.append({
        "id": "AR-01",
        "name": "Google Labs 종속 차단 & Clean-Room 내재화",
        "points": p1, "max": 20, "pass": p1 == 20,
        "detail": f"실행코드 내 Labs 강제종속 {len(labs_hits)}건" + (f" ({labs_hits[:3]})" if labs_hits else " (Clean-Room OK)"),
    })

    # AR-02 (20 pts): Deterministic script offload present (2-Tier Quota Discipline)
    p2 = 20 if py_cnt >= 1 else 12
    score += p2
    gates.append({
        "id": "AR-02",
        "name": "2-Tier 쿼터 배분 (결정론 스크립트 오프로드)",
        "points": p2, "max": 20, "pass": p2 == 20,
        "detail": f"로컬 Python 자동화 스크립트 {py_cnt}개 탐지 (Helium+스크립트 80% / Neon·Carbon 20% 권고)",
    })

    # AR-03 (20 pts): Independent verification / SOW-DoD blind check discipline
    p3 = 20 if (has_sow_or_dod or has_local_llm_or_offline) else 10
    score += p3
    gates.append({
        "id": "AR-03",
        "name": "SPOF 완화 & Blind 교차검증 게이트",
        "points": p3, "max": 20, "pass": p3 == 20,
        "detail": f"SOW/DoD 거버넌스={has_sow_or_dod}, 로컬 오프라인/Ollama 백업={has_local_llm_or_offline}",
    })

    # AR-04 (20 pts): Bit-Rot / Unofficial free endpoint awareness
    p4 = 20 if len(bitrot_hits) == 0 else 14
    score += p4
    gates.append({
        "id": "AR-04",
        "name": "Bit-Rot(부식) & R&D/납품 트랙 경계 점검",
        "points": p4, "max": 20, "pass": len(bitrot_hits) == 0,
        "detail": f"외부 무료 엔드포인트/CDN 의존 {len(bitrot_hits)}건" + (f" ({bitrot_hits[:3]} -> /zzverify·/zzforbiz 분리 권고)" if bitrot_hits else " (자립 OK)"),
    })

    # AR-05 (20 pts): Zero hardcoded secrets / Personal-vs-Enterprise data safety
    p5 = 20 if len(secret_hits) == 0 else 0
    score += p5
    gates.append({
        "id": "AR-05",
        "name": "개인계정 vs 기업보안 비밀키·기밀 유출 차단",
        "points": p5, "max": 20, "pass": len(secret_hits) == 0,
        "detail": f"하드코딩 비밀키/토큰 {len(secret_hits)}건" + (f" (위험: {secret_hits[:3]})" if secret_hits else " (0건 PASS)"),
    })

    grade = "S (안전)" if score >= 95 else ("A (양호)" if score >= 85 else ("B (주의)" if score >= 70 else "C (보완필수)"))
    return {
        "target": str(target_dir),
        "scanned_files": len(files),
        "score": score,
        "grade": grade,
        "gates": gates,
    }


def cmd_audit(args: argparse.Namespace) -> int:
    target = pathlib.Path(args.dir).resolve()
    if not target.exists():
        print(f"[ERROR] 경로가 존재하지 않습니다: {target}")
        return 1
    res = audit_dir(target)
    print("=" * 80)
    print("  [ZZ-OS 65] /zzagyred (= /zz안티레드) — Antigravity 5대 레드팀 방어막 감사")
    print("=" * 80)
    print(f"  대상 경로 : {res['target']} ({res['scanned_files']} files)")
    print(f"  종합 점수 : {res['score']} / 100  |  등급: {res['grade']}")
    print("-" * 80)
    for g in res["gates"]:
        mark = "PASS" if g["pass"] else "WARN"
        print(f"  [{mark}] {g['id']} {g['name']} ({g['points']}/{g['max']})")
        print(f"         └─ {g['detail']}")
    print("=" * 80)
    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


def cmd_quota(args: argparse.Namespace) -> int:
    par = max(1, int(args.parallel))
    print("=" * 78)
    print(f"  [ZZ-OS 65] 2-Tier 쿼터 배분 처방 — '{args.task}' (병렬 워커 {par}개)")
    print("=" * 78)
    print("  1. 결정론 오프로드 (0토큰 · 60%): Python stdlib/FFmpeg/Playwright 스크립트 우선")
    print("  2. 경량 실행 계층 (Helium · 25%): 병렬 파일 스캔·파싱·포맷 변환·단위 테스트")
    print("  3. 프론티어 설계 (Neon/Carbon · 15%): 아키텍처·난제 돌파·최종 아키텍처 승인")
    print("  4. 독립 레드팀 게이트: 중요 보고·납품 직전 로컬 /zzllm(A.X 7B) 또는 타사 1회 교차검증")
    if par >= 4:
        print("  [경고] 병렬 워커 4개 이상 동시 가동 시 Ultra 5x 5시간 쿼터 급감 주의 -> 워커는 반드시 Helium 지정!")
    print("=" * 78)
    return 0


def cmd_verify(_: argparse.Namespace) -> int:
    res = audit_dir(pathlib.Path(__file__).resolve().parent.parent)
    assert res["score"] >= 90, f"Unexpected low self-score: {res}"
    print(f"[ZZ-OS 65] zzagyred_engine.py SELF-VERIFY PASS ({res['score']}/100)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS [65] /zzagyred — 5-Gate Red Team Guard")
    sub = ap.add_subparsers(dest="cmd", required=True)
    pa = sub.add_parser("audit")
    pa.add_argument("--dir", required=True)
    pa.add_argument("--json", action="store_true")
    pq = sub.add_parser("quota")
    pq.add_argument("--task", required=True)
    pq.add_argument("--parallel", type=int, default=1)
    sub.add_parser("verify")
    args = ap.parse_args()
    if args.cmd == "audit":
        return cmd_audit(args)
    if args.cmd == "quota":
        return cmd_quota(args)
    return cmd_verify(args)


if __name__ == "__main__":
    raise SystemExit(main())
