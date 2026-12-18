#!/usr/bin/env python3
r"""
/zzopensourceli — /zz19opensource 등록 오픈소스 기술 일람 실시간 조회 엔진 (v1.0)
Single Source of Truth: dynamically loads DOMAINS from zz19opensource/scripts/zzopensource_engine.py.
Pure Python 3 stdlib only.
"""
import argparse
import importlib.util
import pathlib
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SOURCE_ENGINE = (
    pathlib.Path.home()
    / "tigersystem"
    / "tigeros"
    / "zzos"
    / "zz19opensource"
    / "scripts"
    / "zzopensource_engine.py"
)


def load_domains():
    if not SOURCE_ENGINE.exists():
        print(f"[ERROR] 원천 엔진을 찾을 수 없습니다: {SOURCE_ENGINE}")
        sys.exit(1)
    spec = importlib.util.spec_from_file_location("zzopensource_engine_src", SOURCE_ENGINE)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return getattr(mod, "DOMAINS", [])


def main():
    ap = argparse.ArgumentParser(description="/zzopensourceli — /zzopensource 등록 오픈소스 기술 일람")
    ap.add_argument("--filter", "-f", default="", help="키워드 필터")
    ap.add_argument("--domain", "-d", default="", help="특정 분야 번호 조회 (예: 06, 11)")
    args = ap.parse_args()

    domains = load_domains()
    q = args.filter.strip().lower()
    dom_q = args.domain.strip().zfill(2) if args.domain.strip().isdigit() else args.domain.strip()

    filtered = []
    for d in domains:
        if dom_q and d.get("id") != dom_q:
            continue
        blob = " ".join([
            str(d.get("id", "")),
            str(d.get("name", "")),
            *d.get("keywords", []),
            *d.get("stack", []),
            str(d.get("saving", "")),
            str(d.get("paid_alt", "")),
        ]).lower()
        if q and q not in blob:
            continue
        filtered.append(d)

    total_items = sum(len(d.get("stack", [])) for d in filtered)
    print("=" * 100)
    header = f"  [/zzopensourceli] /zzopensource 등록 오픈소스 기술 일람 — {len(filtered)}대 분야 (총 {total_items}개 스택 항목)"
    if dom_q:
        header += f" | 분야: [{dom_q}]"
    if q:
        header += f" | 필터: '{args.filter}'"
    print(header)
    print(f"  원천: {SOURCE_ENGINE}")
    print("=" * 100)
    for d in filtered:
        print(f"  [{d['id']}] {d['name']}")
        for idx, item in enumerate(d.get("stack", []), 1):
            print(f"       {idx}. {item}")
        print(f"       ↳ 절감: {d.get('saving', '')}  (대체: {d.get('paid_alt', '')})")
    if not filtered:
        print("  (조건에 일치하는 오픈소스 분야/기술이 없습니다.)")
    print("=" * 100)


if __name__ == "__main__":
    main()
