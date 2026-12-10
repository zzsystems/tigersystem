#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 14: /zz14assetization (= /zzassetization · /zz자산등록)
===============================================================================
영구 기법·스킬 금고([0001]~[9999]) 유일한 입구 브리지 엔진 (v2.0)
짝꿍 출구 모듈: /zz15callup (= /zzcallup · /zz자산활용)

- 실전 금고 본진(`zzassetization_zzrecall/engine/zz_vault.py`)을 자동 탐색하여
  `list`, `register`, `commit`, `audit`, `find` 명령을 무손실 직결 실행한다.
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
    proc = subprocess.run([sys.executable, str(vault_py)] + cmd)
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
