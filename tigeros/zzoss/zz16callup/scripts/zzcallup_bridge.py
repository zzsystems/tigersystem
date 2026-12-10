#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 16: /zz16callup (= /zzcallup · /zz불러오기 · 구 /zz우렁각시 · /zzrecall 호환)
===============================================================================
영구 스킬 금고([15] /zz15skills) 공식 출구(불러오기·실전 재현) 브리지 엔진 (v2.1)

[3단 금고 파이프라인]
  [14] /zz14assetization (/zzassetization · /zz자산등록) : 신규 기법·스킬 등록 입구
  [15] /zz15skills       (/zzskills       · /zz스킬)     : 영구 스킬 금고 ([0001]~[9999])
  [16] /zz16callup       (/zzcallup       · /zz불러오기) : 저장된 스킬 불러와 작업 수행 후 퇴장

[지원 호출 형태]
  - 인자 없음 / list / *      -> 불러올 수 있는 전체 스킬 일람표 출력 (`list`)
  - 0024 / [0024] / 24        -> 자동으로 `callup 0024` (SHA-256 무결성 검증 후 즉시 불러오기)
  - callup <NNNN>             -> `callup <NNNN>`
  - find <키워드> / find:키워드 -> 금고 통합 키워드 검색
  - audit                     -> 전체 스킬 SHA-256 무결성 100% 감사

외부 패키지 0개 (Python 3 표준 라이브러리 전용 · 100% 이식 가능).
===============================================================================
"""
from __future__ import annotations

import os
import re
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

ID_TOKEN_RE = re.compile(r"^\[?(\d{1,4})\]?$")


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


def normalize_args(args: list[str]) -> list[str]:
    if not args:
        return ["list"]
    first = args[0].strip()
    low = first.lower()
    if low in ("*", "[*]", "list", "[list]", "목록"):
        return ["list"]
    if low in ("audit", "[audit]", "감사"):
        return ["audit"]
    if low.startswith("find:") or low.startswith("[find:"):
        kw = first.split(":", 1)[1].rstrip("]").strip()
        return ["find", kw] if kw else ["list"]
    if low in ("검색", "찾기") and len(args) >= 2:
        return ["find"] + args[1:]
    m = ID_TOKEN_RE.match(first)
    if m:
        return ["callup", f"{int(m.group(1)):04d}"] + args[1:]
    if low in ("callup", "recall", "우렁각시", "불러오기", "자산활용", "우렁금고") and len(args) >= 2:
        m2 = ID_TOKEN_RE.match(args[1].strip())
        if m2:
            return ["callup", f"{int(m2.group(1)):04d}"] + args[2:]
    return args


def main(argv: list[str] | None = None) -> int:
    raw_args = list(sys.argv[1:] if argv is None else argv)
    vault_py = locate_vault_engine()
    if not vault_py:
        print(
            "[ERROR] zz_vault.py 금고 엔진을 찾을 수 없습니다. "
            "ZZ_VAULT_ROOT 환경변수 또는 C:\\Users\\note\\tigersystem\\zzassetization_zzrecall 경로를 확인해 주세요.",
            file=sys.stderr,
        )
        return 1

    cmd = normalize_args(raw_args)
    proc = subprocess.run([sys.executable, str(vault_py)] + cmd)
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
