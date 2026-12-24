#!/usr/bin/env python3
"""
ZZ-OS [49] /zz493dmetaverse (= /zz3dmetaverse · /zz3d메타버스)
Self-contained CLI Engine (Python 3 stdlib only, $0 paid API)
"""
import argparse
import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(r"%USERPROFILE%\tigersystem\tiger&d\rnd30_zz에이다게임\v3_3dmetaverse")
RESULT3_DIR = Path(r"%USERPROFILE%\tigersystem\tiger&d\rnd30_zz에이다게임\result3")
AWS_ENGINE = Path(r"%USERPROFILE%\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py")


def cmd_status() -> int:
    bundle = RESULT3_DIR / "index.html"
    thumb = RESULT3_DIR / "thumb_zz3dmetaverse_16x9.png"
    print("=" * 78)
    print("  ZZ-OS [49] /zz493dmetaverse (= /zz3dmetaverse · /zz3d메타버스)")
    print("=" * 78)
    print(f"  Project Dir : {PROJECT_DIR} ({'OK' if PROJECT_DIR.exists() else 'MISSING'})")
    print(f"  Bundle HTML : {bundle} ({f'{bundle.stat().st_size:,} B' if bundle.exists() else 'MISSING'})")
    print(f"  16:9 Thumb  : {thumb} ({f'{thumb.stat().st_size:,} B' if thumb.exists() else 'MISSING'})")
    print("  7-Stage Flow: 회원가입/로그인 -> 대기장(Z01) -> 입장요청/승인 -> 구역역할(100PT)")
    print("                -> 이동자격 -> 경계통과과제 -> 지정장소 3문제 + 완료버튼 순위확정")
    print("=" * 78)
    return 0


def cmd_build() -> int:
    return subprocess.call(["node", "./node_modules/vite/bin/vite.js", "build"], cwd=str(PROJECT_DIR))


def cmd_verify() -> int:
    return subprocess.call([sys.executable, str(PROJECT_DIR / "verify_v3.py")], cwd=str(PROJECT_DIR))


def cmd_deploy_aws(dry_run: bool) -> int:
    cmd = [
        sys.executable,
        str(AWS_ENGINE),
        "upload",
        "--auto-id",
        "--slug",
        "zz3dmetaverse",
        "--src",
        str(RESULT3_DIR / "index.html"),
        "--thumb",
        str(RESULT3_DIR / "thumb_zz3dmetaverse_16x9.png"),
        "--category",
        "webapp",
        "--title-ko",
        "/zz3d메타버스 — 20캐릭터·10공간 7단계 단체미션 3D 숲 메타버스",
        "--title-en",
        "ZZ 3D Metaverse — 20 Avatars & 10-Zone 7-Stage Team Quest",
        "--title-zh",
        "ZZ 3D元宇宙 — 20角色·10空间 7阶段团队任务森林元宇宙",
        "--sub-ko",
        "회원가입·입장승인·12간지 OX 3점·경계과제·전체모임방 가위바위보 5점 버튼·3문제·깃발만세 순서기록 메타버스",
        "--visibility",
        "public",
    ]
    cmd.append("--dry-run" if dry_run else "--deploy")
    return subprocess.call(cmd)


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS [49] /zz493dmetaverse CLI")
    ap.add_argument("action", nargs="?", default="status", choices=["status", "build", "verify", "deploy-aws"])
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if args.action == "status":
        return cmd_status()
    if args.action == "build":
        return cmd_build()
    if args.action == "verify":
        return cmd_verify()
    return cmd_deploy_aws(args.dry_run)


if __name__ == "__main__":
    sys.exit(main())
