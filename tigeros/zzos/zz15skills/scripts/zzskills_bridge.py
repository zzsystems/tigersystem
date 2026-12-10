#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 15: /zz15skills (= /zzskills · /zz스킬)
===============================================================================
영구 스킬 금고([0001]~[9999]) 조회 · 검색 · 무결성 감사 · [16] 불러오기 중계 엔진 (v2.0)

[3단 금고 파이프라인]
  [14] /zz14assetization (/zzassetization · /zz자산등록) : 신규 기법·스킬 등록 입구
  [15] /zz15skills       (/zzskills       · /zz스킬)     : 영구 스킬 금고 (목록·검색·감사·번호 중계)
  [16] /zz16callup       (/zzcallup       · /zz불러오기) : 금고에서 스킬을 불러와 실전 작업 수행

[지원 호출 형태]
  - 인자 없음 / list / *      -> 금고 전체 스킬 일람표 출력 (`list`)
  - find <키워드> / find:키워드 -> 분야·기법·스킬명 통합 검색 (`find`)
  - audit                     -> 전체 스킬 SHA-256 무결성 100% 감사 (`audit`)
  - 0024 / [0024] / 24        -> [16] /zz16callup (`callup 0024`)로 자동 전환 불러오기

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
        # 번호 직접 지정 시 [16] /zz16callup 불러오기로 자동 전환 실행
        return ["우렁금고", f"{int(m.group(1)):04d}"] + args[1:]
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
