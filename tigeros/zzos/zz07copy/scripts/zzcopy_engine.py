#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 07: /zz07copy (= /zzcopy · /zz복사)
===============================================================================
클립보드 화면 캡처(Win+Shift+S) & 텍스트 직결 추출 · [001]~[999] 무덮어쓰기 분석 엔진 (v2.0)

[핵심 원칙]
1. Ctrl + V 누를 필요 0%: Win+Shift+S 캡처 후 `/zz07copy` · `/zzcopy` · `/zz복사 [질문]` 입력만으로 즉시 추출
2. 모든 Windows PC 100% 자립 실행:
   - 1순위: Python Pillow (`PIL.ImageGrab.grabclipboard()` — 이미지 & ScreenClip 파일 경로 지원)
   - 2순위: Windows 내장 PowerShell `System.Windows.Forms.Clipboard` 자동 Fallback (Pillow 미설치 시에도 0-Error)
   - 텍스트 복사 시: `zzcopy/[NNN]_clipboard_text.txt` 자동 저장 지원
3. 절대 덮어쓰기 금지: `zzcopy/` 및 `result/` 모두 `[001]~[999]` 순차 채번 엄수

Subcommands:
  - grab   : 클립보드 이미지/파일/텍스트를 zzcopy/[NNN]_... 로 무덮어쓰기 추출 (기본 실행)
  - report : result/[NNN]_zzcopy_<slug>.md 분석 보고서 무덮어쓰기 생성
  - status : 현재 폴더의 zzcopy/ · result/ 현황 및 다음 [NNN] 번호 조회
===============================================================================
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

NUM_PREFIX_RE = re.compile(r"^\[(\d{3})\]")
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".webp", ".gif"}
SKIP_FILES = {"desktop.ini", "thumbs.db", ".ds_store", ".gitkeep"}


def next_number(folder: Path) -> tuple[int, str, int]:
    if not folder.exists():
        return 1, "[001]", 0
    files = [f for f in folder.iterdir() if f.is_file() and f.name.lower() not in SKIP_FILES]
    max_n = 0
    for f in files:
        m = NUM_PREFIX_RE.match(f.name)
        if m:
            max_n = max(max_n, int(m.group(1)))
    nxt = max_n + 1
    return nxt, f"[{nxt:03d}]", len(files)


def safe_slug(text: str, default: str = "clipboard_capture") -> str:
    s = re.sub(r"[^\w가-힣-]+", "_", text.strip()).strip("_")
    return s[:48] if s else default


def try_screen_grab(out_png: Path, all_screens: bool = False) -> dict | None:
    """Direct desktop capture (bypassing Windows Win+Shift+S completely when overlay glitches!)."""
    try:
        from PIL import ImageGrab  # type: ignore
        img = ImageGrab.grab(all_screens=all_screens)
        img.save(out_png, format="PNG")
        return {
            "kind": "image",
            "method": "PIL.DirectScreenGrab",
            "path": str(out_png),
            "width": img.width,
            "height": img.height,
            "bytes": out_png.stat().st_size,
        }
    except Exception:
        return None


def try_pil_grab(out_png: Path) -> dict | None:
    try:
        from PIL import Image, ImageGrab  # type: ignore
    except Exception:
        return None

    try:
        data = ImageGrab.grabclipboard()
    except Exception:
        return None

    if data is None:
        return None

    if isinstance(data, Image.Image):
        data.save(out_png, format="PNG")
        return {
            "kind": "image",
            "method": "PIL.ImageGrab",
            "path": str(out_png),
            "width": data.width,
            "height": data.height,
            "bytes": out_png.stat().st_size,
        }

    if isinstance(data, list):
        for item in data:
            p = Path(str(item))
            if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
                try:
                    with Image.open(p) as im:
                        im.save(out_png, format="PNG")
                        return {
                            "kind": "image",
                            "method": "PIL.FileDrop",
                            "source": str(p),
                            "path": str(out_png),
                            "width": im.width,
                            "height": im.height,
                            "bytes": out_png.stat().st_size,
                        }
                except Exception:
                    shutil.copy2(p, out_png)
                    return {
                        "kind": "image",
                        "method": "FileCopy",
                        "source": str(p),
                        "path": str(out_png),
                        "bytes": out_png.stat().st_size,
                    }
    return None


def try_powershell_grab(out_png: Path, out_txt: Path, allow_text: bool) -> dict | None:
    ps_script = f"""
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
$img = [System.Windows.Forms.Clipboard]::GetImage()
if ($null -ne $img) {{
    $img.Save('{str(out_png).replace("'", "''")}', [System.Drawing.Imaging.ImageFormat]::Png)
    Write-Output ("IMAGE|" + $img.Width + "|" + $img.Height)
    exit 0
}}
$files = [System.Windows.Forms.Clipboard]::GetFileDropList()
if ($null -ne $files -and $files.Count -gt 0) {{
    foreach ($f in $files) {{
        if (Test-Path $f) {{
            Write-Output ("FILE|" + $f)
            exit 0
        }}
    }}
}}
$txt = [System.Windows.Forms.Clipboard]::GetText()
if (-not [string]::IsNullOrWhiteSpace($txt)) {{
    [System.IO.File]::WriteAllText('{str(out_txt).replace("'", "''")}', $txt, [System.Text.UTF8Encoding]::new($false))
    Write-Output ("TEXT|" + $txt.Length)
    exit 0
}}
Write-Output "EMPTY"
exit 0
"""
    try:
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-STA", "-Command", ps_script],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=10,
        )
    except Exception:
        return None

    line = (proc.stdout or "").strip().splitlines()
    if not line:
        return None
    head = line[-1].strip()
    if head.startswith("IMAGE|") and out_png.exists():
        parts = head.split("|")
        return {
            "kind": "image",
            "method": "PowerShell.Clipboard",
            "path": str(out_png),
            "width": int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else None,
            "height": int(parts[2]) if len(parts) > 2 and parts[2].isdigit() else None,
            "bytes": out_png.stat().st_size,
        }
    if head.startswith("FILE|"):
        src = Path(head.split("|", 1)[1].strip())
        if src.is_file() and src.suffix.lower() in IMAGE_EXTS:
            shutil.copy2(src, out_png)
            return {
                "kind": "image",
                "method": "PowerShell.FileDrop",
                "source": str(src),
                "path": str(out_png),
                "bytes": out_png.stat().st_size,
            }
    if head.startswith("TEXT|") and out_txt.exists():
        if not allow_text:
            out_txt.unlink(missing_ok=True)
            return None
        return {
            "kind": "text",
            "method": "PowerShell.ClipboardText",
            "path": str(out_txt),
            "chars": int(head.split("|")[1]) if "|" in head else out_txt.stat().st_size,
            "bytes": out_txt.stat().st_size,
        }
    return None


def cmd_grab(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    copy_dir = root / "zzcopy"
    res_dir = root / "result"
    copy_dir.mkdir(parents=True, exist_ok=True)

    _, next_tag, _ = next_number(copy_dir)
    _, next_res_tag, _ = next_number(res_dir)
    slug = safe_slug(args.label, "clipboard_capture")
    out_png = copy_dir / f"{next_tag}_{slug}.png"
    out_txt = copy_dir / f"{next_tag}_{slug}_text.txt"

    if out_png.exists() or out_txt.exists():
        print(f"[ERROR] Target already exists (overwrite forbidden): {out_png}", file=sys.stderr)
        return 1

    if getattr(args, "screen", False):
        captured = try_screen_grab(out_png, all_screens=getattr(args, "all_screens", False))
    else:
        captured = try_pil_grab(out_png)
        if captured is None:
            captured = try_powershell_grab(out_png, out_txt, allow_text=not args.image_only)

    if captured is None:
        payload = {
            "ok": False,
            "error": "CLIPBOARD_EMPTY",
            "message": "클립보드에 이미지(또는 텍스트)가 없습니다. Win+Shift+S로 화면을 캡처한 뒤 다시 /zz07copy(/zzcopy·/zz복사)를 호출해 주세요.",
            "zzcopy_dir": str(copy_dir),
            "next_tag": next_tag,
        }
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        else:
            print(f"[CLIPBOARD_EMPTY] {payload['message']}")
        return 2

    captured["ok"] = True
    captured["tag"] = next_tag
    captured["next_result_tag"] = next_res_tag
    captured["captured_at"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if args.json:
        print(json.dumps(captured, ensure_ascii=False, indent=2))
        return 0

    print("=" * 74)
    print("  [ZZ-OS 07] /zz07copy (= /zzcopy · /zz복사) — 클립보드 캡처 추출 완료")
    print("=" * 74)
    print(f"  유형 / 엔진 : {captured['kind'].upper()} ({captured['method']})")
    print(f"  저장 파일   : {captured['path']}")
    if captured.get("width") and captured.get("height"):
        print(f"  해상도/용량 : {captured['width']}x{captured['height']} px | {captured['bytes']:,} bytes")
    else:
        print(f"  용량        : {captured['bytes']:,} bytes")
    print(f"  다음 보고서 : result/{next_res_tag}_zzcopy_분석보고서.md (필요 시 저장)")
    print("=" * 74)
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    res_dir = root / "result"
    res_dir.mkdir(parents=True, exist_ok=True)
    _, next_tag, _ = next_number(res_dir)
    slug = safe_slug(args.title, "zzcopy_답변보고서")
    out_md = res_dir / f"{next_tag}_{slug}.md"
    if out_md.exists():
        print(f"[ERROR] File already exists (overwrite forbidden): {out_md}", file=sys.stderr)
        return 1

    now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    md = (
        f"# {next_tag} {args.title.strip()}\n\n"
        f"- **작성 시각**: {now_str}\n"
        f"- **생성 모듈**: `/zz07copy` (`= /zzcopy` · `/zz복사`)\n"
        f"- **원본 캡처**: `{args.capture}`\n\n"
        f"---\n\n"
        f"{args.body.strip()}\n"
    )
    out_md.write_text(md, encoding="utf-8")
    print(f"[REPORT_SAVED] {out_md}")
    return 0


def cmd_status(args: argparse.Namespace) -> int:
    root = Path(args.dir).resolve()
    copy_dir = root / "zzcopy"
    res_dir = root / "result"
    _, next_c, cnt_c = next_number(copy_dir)
    _, next_r, cnt_r = next_number(res_dir)

    pil_ok = False
    try:
        from PIL import ImageGrab  # noqa: F401
        pil_ok = True
    except Exception:
        pil_ok = False

    payload = {
        "module": "zz07copy",
        "root": str(root),
        "pil_available": pil_ok,
        "fallback_available": True,
        "zzcopy_exists": copy_dir.exists(),
        "zzcopy_files": cnt_c,
        "next_zzcopy_tag": next_c,
        "result_exists": res_dir.exists(),
        "result_files": cnt_r,
        "next_result_tag": next_r,
    }
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print("=" * 74)
    print("  [ZZ-OS 07] /zz07copy (= /zzcopy · /zz복사) — 클립보드 엔진 상태")
    print("=" * 74)
    print(f"  작업 폴더  : {root}")
    print(f"  캡처 엔진  : PIL.ImageGrab={'OK' if pil_ok else 'FALLBACK'} | PowerShell Clipboard=OK")
    print(f"  zzcopy/    : {cnt_c}개 파일 (다음 번호: {next_c})")
    print(f"  result/    : {cnt_r}개 파일 (다음 번호: {next_r})")
    print("=" * 74)
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zzcopy_engine.py",
        description="ZZ-OS [07] /zz07copy (= /zzcopy · /zz복사) 클립보드 직결 추출 엔진",
    )
    sub = parser.add_subparsers(dest="command")

    p_grab = sub.add_parser("grab", help="클립보드 이미지/텍스트를 zzcopy/[NNN]로 추출 (기본)")
    p_grab.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_grab.add_argument("--label", default="clipboard_capture", help="파일명 접미 라벨")
    p_grab.add_argument("--image-only", action="store_true", help="이미지만 허용 (텍스트 무시)")
    p_grab.add_argument("--screen", action="store_true", help="Win+Shift+S 없이 현재 화면을 직접 캡처")
    p_grab.add_argument("--all-screens", action="store_true", help="듀얼 모니터 전체 화면 캡처(--screen과 함께 사용)")
    p_grab.add_argument("--json", action="store_true")

    p_rep = sub.add_parser("report", help="result/[NNN] 분석 보고서 생성")
    p_rep.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_rep.add_argument("--title", default="zzcopy_답변보고서", help="보고서 제목")
    p_rep.add_argument("--capture", default="", help="원본 캡처 파일 경로")
    p_rep.add_argument("--body", required=True, help="분석 본문")

    p_st = sub.add_parser("status", help="클립보드 엔진 및 폴더 채번 현황 점검")
    p_st.add_argument("--dir", default=".", help="대상 작업 폴더")
    p_st.add_argument("--json", action="store_true")

    args = parser.parse_args(argv)
    if args.command is None:
        return cmd_grab(argparse.Namespace(dir=".", label="clipboard_capture", image_only=False, json=False))
    if args.command == "grab":
        return cmd_grab(args)
    if args.command == "report":
        return cmd_report(args)
    if args.command == "status":
        return cmd_status(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
