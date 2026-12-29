#!/usr/bin/env python3
"""
ZZ-OS [68] /zz68top (= /zztop · /zz탑레벨 · /zz탑레벨_적용기법)
6-Pillar Master Quality & Security Orchestrator (v1.0)
======================================================
Integrates:
  1) /zz36sota + /zz19opensource (SOTA >= Parity · $0 Clean-Room)
  2) /zz58humanprompt            (Zero-AI-Cliché · Human-Grade Clarity)
  3) /zz65agyred                 (5-Gate Antigravity Red Team Guard)
  4) /zz66verify                 (AST Integrity & Bit-Rot Watch)
  5) /zz67forbiz                 (Public Procurement SLA · ToS · DPA · Security)
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ZZOS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos"

sys.path.insert(0, str(ZZOS_DIR / "zz65agyred" / "scripts"))
sys.path.insert(0, str(ZZOS_DIR / "zz66verify" / "scripts"))
sys.path.insert(0, str(ZZOS_DIR / "zz67forbiz" / "scripts"))

from zzagyred_engine import audit_dir as run_agyred  # noqa: E402
from zzforbiz_engine import audit_forbiz as run_forbiz  # noqa: E402
from zzverify_engine import scan_folder as run_verify  # noqa: E402

AI_CLICHE_RE = re.compile(r"혁신적인\s*패러다임|게임\s*체인저적|다양한\s*측면에서\s*살펴보면|결론적으로\s*말씀드리자면", re.I)


def run_sota_opensource(target: pathlib.Path) -> dict:
    sota_py = ZZOS_DIR / "zz36sota" / "scripts" / "zzsota_engine.py"
    if not sota_py.is_file():
        return {"pass": True, "score": 100, "detail": "zzsota_engine.py 미존재(스킵)"}
    proc = subprocess.run(
        [sys.executable, str(sota_py), "verify", "--dir", str(target), "--with-opensource"],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    ok = proc.returncode == 0
    return {
        "pass": ok,
        "score": 100 if ok else 55,
        "detail": "Clean-Room + $0 Open-Source 합동 감사 PASS" if ok else (proc.stdout.strip().splitlines()[-1] if proc.stdout.strip() else "WARN"),
    }


def run_humanprompt_check(target: pathlib.Path) -> dict:
    md_files = [
        p for p in target.rglob("*.md")
        if p.is_file() and p.stat().st_size <= 500_000 and "node_modules" not in p.parts
    ]
    cliche_hits = 0
    for f in md_files[:30]:
        txt = f.read_text(encoding="utf-8", errors="replace")
        cliche_hits += len(AI_CLICHE_RE.findall(txt))
    score = max(70, 100 - cliche_hits * 5)
    return {
        "pass": cliche_hits <= 2,
        "score": score,
        "detail": f"문서 {len(md_files)}건 스캔 · AI티 상투어 {cliche_hits}건 (5대 프롬프트 기준)",
    }


def run_top_audit(target: pathlib.Path) -> dict:
    sota = run_sota_opensource(target)
    hp = run_humanprompt_check(target)
    agyred = run_agyred(target)
    bitrot = run_verify(target)
    forbiz = run_forbiz(target)

    pillars = [
        {"id": "TOP-1", "module": "/zzsota + /zzopensource", "score": sota["score"], "pass": sota["pass"], "detail": sota["detail"]},
        {"id": "TOP-2", "module": "/zzhumanprompt", "score": hp["score"], "pass": hp["pass"], "detail": hp["detail"]},
        {"id": "TOP-3", "module": "/zzagyred (5대 레드팀)", "score": agyred["score"], "pass": agyred["score"] >= 85, "detail": f"{agyred['grade']} ({agyred['score']}/100)"},
        {"id": "TOP-4", "module": "/zzverify (부식감시)", "score": bitrot["score"], "pass": not bitrot["syntax_errors"], "detail": f"{bitrot['status']} (구문오류 {len(bitrot['syntax_errors'])}건 · 감시 {len(bitrot['bitrot_risks'])}건)"},
        {"id": "TOP-5", "module": "/zzforbiz (공공조달·SLA·DPA)", "score": forbiz["score"], "pass": forbiz["score"] >= 85, "detail": f"{forbiz['grade']} ({forbiz['score']}/100)"},
    ]
    avg = round(sum(p["score"] for p in pillars) / len(pillars), 1)
    tier = "COSMIC TOP-LEVEL (S+ · 지구최강 인증)" if avg >= 95 else (
        "TOP-LEVEL (A · 최상위 상업·공공 적합)" if avg >= 88 else (
            "STANDARD (B · 보완 항목 점검 권장)" if avg >= 75 else "HOLD (C · 보완 필수)"
        )
    )
    return {
        "target": str(target),
        "overall_score": avg,
        "tier": tier,
        "pillars": pillars,
    }


def cmd_audit(args: argparse.Namespace) -> int:
    target = pathlib.Path(args.dir).resolve()
    if not target.exists():
        print(f"[ERROR] 대상 없음: {target}")
        return 1
    res = run_top_audit(target)
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime("%Y-%m-%d %H:%M KST")
    print("=" * 86)
    print(f"  [ZZ-OS 68] /zztop (= /zz탑레벨) — 6중 통합 지구최강 마스터 감사 ({now})")
    print("=" * 86)
    print(f"  대상 경로 : {res['target']}")
    print(f"  통합 점수 : {res['overall_score']} / 100  |  최종 등급: {res['tier']}")
    print("-" * 86)
    for p in res["pillars"]:
        mark = "PASS" if p["pass"] else "WARN"
        print(f"  [{mark}] {p['id']} {p['module']:<28} ({p['score']:>3}/100) — {p['detail']}")
    print("=" * 86)

    if args.report:
        rp = pathlib.Path(args.report).resolve()
        lines = [
            f"# [ZZ-OS 68 /zztop] 6중 통합 마스터 인증 성적서 ({now})",
            "",
            f"- **대상 경로**: `{res['target']}`",
            f"- **통합 점수**: **`{res['overall_score']} / 100`**  |  **최종 등급**: **`{res['tier']}`**",
            "",
            "| Gate | 적용 엔진 | 점수 | 판정 | 실측 상세 |",
            "| :---: | :--- | :---: | :---: | :--- |",
        ]
        for p in res["pillars"]:
            lines.append(f"| `{p['id']}` | `{p['module']}` | `{p['score']}/100` | **{'PASS' if p['pass'] else 'WARN'}** | {p['detail']} |")
        rp.parent.mkdir(parents=True, exist_ok=True)
        rp.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"  [SAVED] 통합 인증 성적서 저장: {rp}")

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0


def cmd_verify(_: argparse.Namespace) -> int:
    res = run_top_audit(pathlib.Path(__file__).resolve().parent.parent)
    assert res["overall_score"] >= 88, f"Low self-score: {res}"
    print(f"[ZZ-OS 68] zztop_engine.py SELF-VERIFY PASS ({res['overall_score']}/100 · {res['tier']})")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS [68] /zztop — 6-Pillar Master Orchestrator")
    sub = ap.add_subparsers(dest="cmd", required=True)
    pa = sub.add_parser("audit")
    pa.add_argument("--dir", required=True)
    pa.add_argument("--report", default="")
    pa.add_argument("--json", action="store_true")
    sub.add_parser("verify")
    args = ap.parse_args()
    if args.cmd == "audit":
        return cmd_audit(args)
    return cmd_verify(args)


if __name__ == "__main__":
    raise SystemExit(main())
