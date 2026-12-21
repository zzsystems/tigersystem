#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
ZZ-OS [48] /zz48awsupload (/zzawsupload · /zz아마존업로드) CLI Engine
- Zero-secret, Clean-Room Apache-2.0 / PSF AWS S3 + CloudFront 100+ Scale Publisher
- Wraps C:\Users\note\tigersystem\tiger&d\rnd18_zzarchive.kr\scripts\register_zzarchive_app.py
"""
from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys

ARCHIVE_ROOT = pathlib.Path(r"C:\Users\note\tigersystem\tiger&d\rnd18_zzarchive.kr")
REGISTRAR = ARCHIVE_ROOT / "scripts" / "register_zzarchive_app.py"
CATALOG_PATH = ARCHIVE_ROOT / "site" / "catalog.json"


def cmd_status() -> None:
    if not CATALOG_PATH.is_file():
        print(f"[ERR] catalog.json not found: {CATALOG_PATH}")
        sys.exit(1)
    cat = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    items = cat.get("items", [])
    nums = [int(str(it.get("id", "0"))) for it in items if str(it.get("id", "")).isdigit()]
    next_id = f"{(max(nums) + 1) if nums else 1:03d}"
    print("=" * 74)
    print("  ZZ-OS [48] /zz48awsupload — AWS zzarchive.kr 100+ Scale Status")
    print("=" * 74)
    print(f"  Portal URL   : https://www.zzarchive.kr/")
    print(f"  Total Apps   : {len(items)} / 100+ Ready (Next auto-id: #{next_id})")
    print(f"  Updated At   : {cat.get('updated_at', '-')}")
    print("-" * 74)
    for it in items:
        ko = (it.get("i18n") or {}).get("ko") or {}
        print(f"  #{it.get('id')} [{it.get('category','webapp')}] {ko.get('title','')} -> {it.get('url','')}")
    print("=" * 74)


def main() -> None:
    if len(sys.argv) >= 2 and sys.argv[1] == "status":
        cmd_status()
        return
    if len(sys.argv) >= 2 and sys.argv[1] == "upload":
        cmd = [sys.executable, str(REGISTRAR), *sys.argv[2:]]
        raise SystemExit(subprocess.call(cmd))
    ap = argparse.ArgumentParser(description="ZZ-OS [48] /zz48awsupload — AWS zzarchive.kr 100+ Publisher")
    ap.add_argument("action", choices=["status", "upload"], help="'status' to view portal state, 'upload' to register/deploy")
    ap.parse_args()


if __name__ == "__main__":
    main()
