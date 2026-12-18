#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 17: /zz17wthangeul (= /zzwthangeul · /zz반뭉한글)
===============================================================================
CLI 한글 뭉침·자모분리·검정배경 가독성 충돌 영구 방어 엔진 (v1.0)
자동 연동 모듈: /zz01basecamp · /zz02start · /zz08diet

[4중 한글 뭉침 방어 체계 — 관리자 권한 불필요 · 100% 가역 백업]
  1. Antigravity IDE / VS Code 터미널 (`settings.json`) 5종 고정:
     - terminal.integrated.gpuAcceleration = "off"   (WebGL <-> IME 자모 조합 충돌 차단)
     - terminal.integrated.cursorBlinking  = false   (깜빡임 리페인트로 자모 조합 끊김 방지)
     - terminal.integrated.fontFamily      = D2Coding / Malgun Gothic (한글 2칸 폭 정렬)
     - terminal.integrated.scrollback      = 1000    (장문 스크롤 누적 렉·IME 지연 방지)
     - terminal.integrated.unicodeVersion  = "11"    (2바이트 폭 계산 통일)
  2. Windows Terminal (`wt` `settings.json`) 한글 고정폭 폰트(`D2Coding`) + ClearType 고정
     (선택 옵션 `--wt-light`: 밝은 색 구성표 `One Half Light`로 검은배경/검은글씨 충돌 해소)
  3. Windows 11 Microsoft IME 호환성 점검 (읽기 전용 진단 + `open-ime` 1클릭 설정창 열기)
  4. UTF-8 콘솔 코드페이지(65001) 확인

Zero external dependencies (Python 3 standard library only · 100% portable).
===============================================================================
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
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


def detect_d2coding() -> bool:
    font_dirs = [
        Path(os.environ.get("WINDIR", r"C:\Windows")) / "Fonts",
        Path(os.environ.get("LOCALAPPDATA", "")) / "Microsoft" / "Windows" / "Fonts",
    ]
    for fd in font_dirs:
        if fd.is_dir():
            for f in fd.iterdir():
                if "d2coding" in f.name.lower():
                    return True
    return False


def ide_settings_paths() -> list[Path]:
    appdata = os.environ.get("APPDATA", "")
    if not appdata:
        return []
    candidates = [
        Path(appdata) / "Antigravity IDE" / "User" / "settings.json",
        Path(appdata) / "Antigravity" / "User" / "settings.json",
    ]
    return [p for p in candidates if p.parent.is_dir()]


def wt_settings_paths() -> list[Path]:
    local_app = os.environ.get("LOCALAPPDATA", "")
    if not local_app:
        return []
    pkgs = Path(local_app) / "Packages"
    found: list[Path] = []
    if pkgs.is_dir():
        for d in pkgs.iterdir():
            if d.is_dir() and d.name.startswith("Microsoft.WindowsTerminal"):
                sp = d / "LocalState" / "settings.json"
                if sp.is_file():
                    found.append(sp)
    return found


def check_legacy_ime_hint() -> str:
    """Read-only check for Windows 11 Korean Legacy IME TSF override."""
    try:
        import winreg  # type: ignore
        key_path = r"Software\Microsoft\InputMethod\TSF\Tsf3Override\{A028AE76-01B1-46C2-99C4-ACD9858AE02F}"
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path) as k:
            val, _ = winreg.QueryValueEx(k, "NoTsf3Override2")
            if int(val) == 1:
                return "LEGACY_IME_ON"
    except Exception:
        pass
    return "CHECK_WIN_SETTINGS"


def backup_once(path: Path) -> Path:
    bak = path.with_suffix(path.suffix + ".bak_before_zz17")
    if path.is_file() and not bak.exists():
        shutil.copy2(path, bak)
    return bak


def apply_ide_guard(has_d2: bool, dry_run: bool = False) -> list[dict]:
    font_stack = (
        "'D2Coding', 'Malgun Gothic', Consolas, monospace"
        if has_d2
        else "'Malgun Gothic', 'Cascadia Mono', Consolas, monospace"
    )
    desired = {
        "terminal.integrated.gpuAcceleration": "off",
        "terminal.integrated.cursorBlinking": False,
        "terminal.integrated.fontFamily": font_stack,
        "terminal.integrated.scrollback": 1000,
        "terminal.integrated.unicodeVersion": "11",
    }
    results: list[dict] = []
    for sp in ide_settings_paths():
        if not sp.is_file():
            data = {}
        else:
            try:
                data = json.loads(sp.read_text(encoding="utf-8", errors="replace"))
            except Exception:
                results.append({"path": str(sp), "status": "SKIPPED_INVALID_JSON", "changed": []})
                continue

        changed = []
        for k, v in desired.items():
            if data.get(k) != v:
                changed.append(k)
                data[k] = v

        if not changed:
            results.append({"path": str(sp), "status": "ALREADY_PROTECTED", "changed": []})
        elif dry_run:
            results.append({"path": str(sp), "status": "WOULD_UPDATE", "changed": changed})
        else:
            backup_once(sp)
            sp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            results.append({"path": str(sp), "status": "PROTECTED_UPDATED", "changed": changed})
    return results


def apply_wt_guard(has_d2: bool, wt_light: bool = False, dry_run: bool = False) -> list[dict]:
    font_face = "D2Coding" if has_d2 else "Malgun Gothic"
    results: list[dict] = []
    for sp in wt_settings_paths():
        try:
            data = json.loads(sp.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            results.append({"path": str(sp), "status": "SKIPPED_INVALID_JSON", "changed": []})
            continue

        profiles = data.setdefault("profiles", {})
        defaults = profiles.setdefault("defaults", {})
        font_cfg = defaults.setdefault("font", {}) if isinstance(defaults.get("font"), dict) else {}
        defaults["font"] = font_cfg

        changed = []
        if font_cfg.get("face") != font_face:
            font_cfg["face"] = font_face
            changed.append(f"font.face={font_face}")
        if defaults.get("antialiasingMode") != "cleartype":
            defaults["antialiasingMode"] = "cleartype"
            changed.append("antialiasingMode=cleartype")
        if wt_light and defaults.get("colorScheme") != "One Half Light":
            defaults["colorScheme"] = "One Half Light"
            changed.append("colorScheme=One Half Light")

        if not changed:
            results.append({"path": str(sp), "status": "ALREADY_PROTECTED", "changed": []})
        elif dry_run:
            results.append({"path": str(sp), "status": "WOULD_UPDATE", "changed": changed})
        else:
            backup_once(sp)
            sp.write_text(json.dumps(data, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")
            results.append({"path": str(sp), "status": "PROTECTED_UPDATED", "changed": changed})
    return results


def cmd_apply(args: argparse.Namespace) -> int:
    has_d2 = detect_d2coding()
    ide_res = apply_ide_guard(has_d2, dry_run=args.dry_run)
    wt_res = apply_wt_guard(has_d2, wt_light=args.wt_light, dry_run=args.dry_run)
    ime_hint = check_legacy_ime_hint()
    font_name = "D2Coding" if has_d2 else "Malgun Gothic"

    payload = {
        "module": "zz17wthangeul",
        "d2coding_installed": has_d2,
        "font": font_name,
        "ide": ide_res,
        "wt": wt_res,
        "ime_status": ime_hint,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    if args.quiet:
        ide_st = ide_res[0]["status"] if ide_res else "NONE"
        wt_st = wt_res[0]["status"] if wt_res else "NONE"
        print(f"  [ZZ-OS 17 /zz반뭉한글] IDE={ide_st}({font_name}·GPU=off·Blink=off) | WT={wt_st}({font_name})")
        return 0

    print("=" * 78)
    print("  [ZZ-OS 17] /zz17wthangeul (= /zzwthangeul · /zz반뭉한글) — 한글 뭉침 방어 완료")
    print("=" * 78)
    print(f"  고정폭 한글 폰트 : {font_name} ({'설치 확인됨' if has_d2 else '기본 폴백'})")
    print("-" * 78)
    print("  [1. Antigravity IDE 터미널 5종 방어 (GPU=off · Blink=off · Font · Scrollback=1000 · Unicode=11)]")
    for r in ide_res:
        detail = f" ({', '.join(r['changed'])})" if r["changed"] else ""
        print(f"    • {r['status']}{detail} : {r['path']}")
    if not ide_res:
        print("    • Antigravity IDE settings.json 경로 없음")
    print("-" * 78)
    print("  [2. Windows Terminal (`wt`) 한글 폰트·ClearType 방어]")
    for r in wt_res:
        detail = f" ({', '.join(r['changed'])})" if r["changed"] else ""
        print(f"    • {r['status']}{detail} : {r['path']}")
    if not wt_res:
        print("    • Windows Terminal settings.json 경로 없음")
    print("-" * 78)
    print("  [3. Windows 11 이전 버전 Microsoft IME 호환성 (한글 자모분리 90% 차단 핵심)]")
    if ime_hint == "LEGACY_IME_ON":
        print("    • [OK] 이전 버전 Microsoft IME 호환성 모드 활성화 확인!")
    else:
        print("    • [권장] Win+I -> 시간 및 언어 -> 언어 및 지역 -> 한국어(...) -> 언어 옵션")
        print("             -> Microsoft 입력기(...) -> 키보드 옵션 -> '이전 버전의 Microsoft IME 사용' ON")
        print("      (바로 열기: `zzwthangeul_engine.py open-ime`)")
    print("-" * 78)
    print("  [안내] Antigravity IDE 터미널에 즉시 반영하려면 IDE 창을 1회 새로 열거나 새 터미널 탭(+)을 여세요.")
    print("  [원복] 문제 시 언제든 `zzwthangeul_engine.py revert`로 변경 전 원본(.bak_before_zz17) 100% 복구 가능")
    print("=" * 78)
    return 0


def cmd_revert(_args: argparse.Namespace) -> int:
    restored = 0
    for sp in ide_settings_paths() + wt_settings_paths():
        bak = sp.with_suffix(sp.suffix + ".bak_before_zz17")
        if bak.is_file():
            shutil.copy2(bak, sp)
            print(f"[REVERTED] {sp} <- {bak}")
            restored += 1
    if restored == 0:
        print("[INFO] 복구할 백업(.bak_before_zz17)이 없습니다.")
    return 0


def cmd_open_ime(_args: argparse.Namespace) -> int:
    try:
        os.startfile("ms-settings:regionlanguage")
        print("[OPENED] Windows 언어 및 지역 설정 창을 열었습니다. (한국어 -> 언어 옵션 -> Microsoft 입력기 -> 이전 버전 IME ON)")
        return 0
    except Exception as exc:
        print(f"[ERROR] 설정 창 열기 실패: {exc}", file=sys.stderr)
        return 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zzwthangeul_engine.py",
        description="ZZ-OS [17] /zz17wthangeul (= /zzwthangeul · /zz반뭉한글) 한글 뭉침 방어 엔진",
    )
    sub = parser.add_subparsers(dest="command")

    p_ap = sub.add_parser("apply", help="IDE 및 Windows Terminal 한글 뭉침 방지 5종 자동 적용 (기본)")
    p_ap.add_argument("--wt-light", action="store_true", help="Windows Terminal 색 구성표를 One Half Light(밝은 배경)로 설정")
    p_ap.add_argument("--dry-run", action="store_true", help="파일 수정 없이 점검만 수행")
    p_ap.add_argument("--quiet", action="store_true", help="1줄 간결 출력 (/zz01basecamp·/zz02start·/zz08diet 자동 연동용)")
    p_ap.add_argument("--json", action="store_true")

    p_st = sub.add_parser("status", help="현재 한글 뭉침 방지 적용 상태 비변경 점검")
    p_st.add_argument("--json", action="store_true")

    sub.add_parser("revert", help="적용 전 원본 설정(.bak_before_zz17)으로 100%% 원상복구")
    sub.add_parser("open-ime", help="Windows 한국어 이전 버전 Microsoft IME 설정창 바로 열기")

    args = parser.parse_args(argv)
    if args.command is None:
        return cmd_apply(argparse.Namespace(wt_light=False, dry_run=False, quiet=False, json=False))
    if args.command == "apply":
        return cmd_apply(args)
    if args.command == "status":
        return cmd_apply(argparse.Namespace(wt_light=False, dry_run=True, quiet=False, json=args.json))
    if args.command == "revert":
        return cmd_revert(args)
    if args.command == "open-ime":
        return cmd_open_ime(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
