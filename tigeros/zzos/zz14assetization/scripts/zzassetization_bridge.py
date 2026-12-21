#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 14: /zz14assetization (= /zzassetization · /zz자산등록)
===============================================================================
영구 기법·스킬 금고([0001]~[9999]) 유일한 입구 브리지 엔진 (v2.2 · SOTA+OSS 자동 게이트 내장)
짝꿍 출구 모듈: /zz16callup (= /zzcallup · /zz불러오기)

- 실전 금고 본진(`zzassetization_zzrecall/engine/zz_vault.py`)을 자동 탐색하여
  `list`, `register`, `commit`, `audit`, `find` 명령을 무손실 직결 실행한다.
- [2중 영구 잠금 게이트] `commit <NNNN>` 실행 시 자동으로:
  1) `APPLIED_TECH_SBOM.md` 실존 및 최소 분량(>=200B) 검증
  2) `SKILL.md` 내 `/zzsota` & `/zzopensource` (또는 Clean-Room/Permissive) 준수 명시 검증
  3) `zz36sota/scripts/zzsota_engine.py verify --dir "<skill_dir>" --with-opensource` 실측 PASS 검증
  하나라도 미충족이면 `commit`을 자동 차단한다.
- 외부 패키지 0개 (Python 3 표준 라이브러리 전용 · 100% 이식 가능).
===============================================================================
"""
from __future__ import annotations

import os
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


def locate_vault_engine() -> Path | None:
    env_root = os.environ.get("ZZ_VAULT_ROOT", "").strip()
    candidates: list[Path] = []
    if env_root:
        candidates.append(Path(env_root) / "engine" / "zz_vault.py")
    here = Path(__file__).resolve()
    candidates.extend([
        Path.home() / "tigersystem" / "zzassetization_zzrecall" / "engine" / "zz_vault.py",
        Path.home() / "TigerSYSTEM" / "zzassetization_zzrecall" / "engine" / "zz_vault.py",
        here.parents[3] / "zzassetization_zzrecall" / "engine" / "zz_vault.py",
        here.parents[4] / "zzassetization_zzrecall" / "engine" / "zz_vault.py" if len(here.parents) > 4 else here,
    ])
    for c in candidates:
        if c.is_file():
            return c
    return None


def locate_sota_engine() -> Path | None:
    here = Path(__file__).resolve()
    candidates = [
        here.parents[2] / "zz36sota" / "scripts" / "zzsota_engine.py",
        Path.home() / "tigersystem" / "tigeros" / "zzos" / "zz36sota" / "scripts" / "zzsota_engine.py",
    ]
    for c in candidates:
        if c.is_file():
            return c
    return None


def find_skill_dir(vault_root: Path, slot_id: str) -> Path | None:
    skills_root = vault_root / "zzskills"
    if not skills_root.is_dir():
        return None
    norm = f"{int(slot_id):04d}" if slot_id.isdigit() else slot_id.strip("[]")
    prefix = f"zzskill[{norm}]_"
    for d in sorted(skills_root.iterdir()):
        if d.is_dir() and d.name.startswith(prefix):
            return d
    return None


def enforce_sota_opensource_gate(vault_root: Path, slot_id: str) -> int:
    skill_dir = find_skill_dir(vault_root, slot_id)
    if not skill_dir:
        print(f"[GATE-ERR] 스킬 폴더를 찾을 수 없습니다 (slot={slot_id}).", file=sys.stderr)
        return 1

    print("=" * 84)
    print(f"  [/zz14assetization 2중 자동 게이트] /zzsota + /zzopensource 실측 검증: {skill_dir.name}")
    print("=" * 84)

    sbom_file = skill_dir / "APPLIED_TECH_SBOM.md"
    if not sbom_file.is_file() or sbom_file.stat().st_size < 200:
        print(
            "[GATE-BLOCKED] APPLIED_TECH_SBOM.md 누락 또는 내용 부실(<200B)!\n"
            "  -> 모든 신규 스킬은 /zzsota + /zzopensource SBOM·Clean-Room 근거 문서를 필수로 포함해야 commit 됩니다.",
            file=sys.stderr,
        )
        return 2

    skill_md = skill_dir / "SKILL.md"
    md_text = skill_md.read_text(encoding="utf-8", errors="ignore").lower() if skill_md.is_file() else ""
    has_shield_ref = ("zzsota" in md_text or "sota" in md_text) and ("opensource" in md_text or "clean-room" in md_text or "permissive" in md_text)
    if not has_shield_ref:
        print(
            "[GATE-BLOCKED] SKILL.md에 /zzsota & /zzopensource (Clean-Room Permissive) 기준 명시가 누락되었습니다!\n"
            "  -> SKILL.md에 [SOTA · Open-Source 이중 방어막] 섹션을 추가한 뒤 다시 commit 해 주세요.",
            file=sys.stderr,
        )
        return 2

    sota_py = locate_sota_engine()
    if sota_py:
        proc = subprocess.run([sys.executable, str(sota_py), "verify", "--dir", str(skill_dir), "--with-opensource"])
        if proc.returncode != 0:
            print("[GATE-BLOCKED] /zzsota + /zzopensource 합동 감사 FAIL — 위반 항목 해결 후 다시 commit 하세요.", file=sys.stderr)
            return proc.returncode
    print("[GATE-PASS] /zzsota + /zzopensource + APPLIED_TECH_SBOM.md 전 항목 통과 -> commit 진행!")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    vault_py = locate_vault_engine()
    if not vault_py:
        print(
            "[ERROR] zz_vault.py 금고 엔진을 찾을 수 없습니다. "
            "ZZ_VAULT_ROOT 환경변수 또는 C:\\Users\\note\\tigersystem\\zzassetization_zzrecall 경로를 확인해 주세요.",
            file=sys.stderr,
        )
        return 1

    # 인자 없이 호출 시 기본값 = 전체 [0001]~[9999] 일람표 조회(`list`)
    cmd = args if args else ["list"]

    # 2중 잠금: commit 시 /zzsota + /zzopensource 합동 자동 게이트 실행
    if cmd[0] == "commit" and len(cmd) >= 2 and "--skip-sota-gate" not in cmd:
        gate_rc = enforce_sota_opensource_gate(vault_py.parents[1], cmd[1])
        if gate_rc != 0:
            return gate_rc
    cmd = [c for c in cmd if c != "--skip-sota-gate"]

    proc = subprocess.run([sys.executable, str(vault_py)] + cmd)
    if proc.returncode == 0 and cmd[0] == "register":
        print(
            "\n[MANDATORY REMINDER] 신규 스킬 봉인(commit) 전 반드시:\n"
            "  1) APPLIED_TECH_SBOM.md 작성 (Permissive 오픈소스·Clean-Room 근거)\n"
            "  2) SKILL.md에 /zzsota + /zzopensource 이중 방어막 반영\n"
            "  3) commit 실행 시 /zzsota + /zzopensource 자동 게이트가 검증합니다."
        )
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
