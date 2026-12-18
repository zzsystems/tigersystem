#!/usr/bin/env python3
"""
ZZ-OS [22] /zz22skydive (= /zzskydive · /zz하다)
Sam Altman Skydive Paradigm Universal Live-Drawing & Clock Studio Engine (v1.0)
Pure Python 3 standard library only (0 external packages, $0.00 API cost).
"""
import argparse
import hashlib
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE_HTML = SKILL_DIR / "templates" / "skydrive_studio_v2_master.html"
TEMPLATE_CLOCK_V1 = SKILL_DIR / "templates" / "skydrive_clock_master.html"
TEMPLATE_DESKTOP = SKILL_DIR / "templates" / "skydrive_clock_desktop.py"
TEMPLATE_STITCH = SKILL_DIR / "templates" / "skydrive_stitch_prompts.md"


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def next_numbered_path(target_dir: pathlib.Path, slug: str, ext: str = ".html") -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    max_num = 0
    for item in out_dir.iterdir():
        m = re.match(r"^\[(\d{3})\]_", item.name)
        if m:
            max_num = max(max_num, int(m.group(1)))
    clean_slug = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zzskydive_studio"
    return out_dir / f"[{max_num + 1:03d}]_{clean_slug}{ext}"


def cmd_info(_args):
    print("=" * 84)
    print("  [ZZ-OS 22] /zz22skydive (= /zzskydive · /zz하다) — 마스터 금고 상태")
    print("=" * 84)
    for label, path in [
        ("Studio v2.0", TEMPLATE_HTML),
        ("Clock v1.0 ", TEMPLATE_CLOCK_V1),
        ("Desktop App", TEMPLATE_DESKTOP),
        ("Stitch Spec", TEMPLATE_STITCH),
    ]:
        if path.exists():
            print(f"  {label}: {path.name} | {path.stat().st_size:,} bytes | SHA-256: {sha256_file(path)[:16]}...")
        else:
            print(f"  {label}: [MISSING] {path}")
    print("  Aliases   : /zz22skydive · /zzskydive · /zz하다 (구 호환: /zz알트만시계 · /zz그리기)")
    print("  API Cost  : $0.00 (100% /zzopensource 로컬·브라우저 SOTA 오픈소스 자립 실행)")
    print("=" * 84)


def cmd_spec(_args):
    print("=" * 84)
    print("  [ZZ-OS 22 /zz22skydive] 범용 실시간 작도 & 샘 알트만 시계 스튜디오 규격")
    print("=" * 84)
    print("  • 좌측 3단계 UX : ① 입력(키워드·이미지·코멘트) -> ② /grill-me 1문1답 -> ③ 작도 로그 & 중간 개입")
    print("  • 우측 캔버스   : Illustrator 2D 벡터 / 무한 도트 화이트보드 / 다크 3D PBR(Three.js) 자동 전환")
    print("  • Skydive 연출  : 블랙 커서 · Lorem ipsum 타이핑 · anchor/glyphbound 가이드 · X/Y pt 툴팁")
    print("  • $0 SOTA 스택  : SVG/Canvas/GSAP/Three.js · Whisper · Qwen3/Gemma3 · Kokoro · UI-TARS-1.5")
    print("  • 프로 내보내기 : .SVG · 4K .PNG · 3D .GLB · 단독 실행 .HTML · Python Desktop(.py)")
    print("=" * 84)


def cmd_generate(args):
    if not TEMPLATE_HTML.exists():
        print(f"[ERROR] 마스터 HTML 템플릿이 없습니다: {TEMPLATE_HTML}")
        sys.exit(1)

    target_dir = pathlib.Path(args.dir).resolve()
    title = args.title.strip() or "zzskydive_studio"
    out_html = next_numbered_path(target_dir, title, ".html")

    html = TEMPLATE_HTML.read_text(encoding="utf-8")
    html = re.sub(
        r"<title>[^<]*</title>",
        f"<title>{title} — ZZ-OS [22] /zz22skydive</title>",
        html,
        count=1,
    )
    out_html.write_text(html, encoding="utf-8")

    outputs = [out_html]
    if args.with_desktop and TEMPLATE_DESKTOP.exists():
        out_py = next_numbered_path(target_dir, f"{title}_desktop", ".py")
        out_py.write_text(TEMPLATE_DESKTOP.read_text(encoding="utf-8"), encoding="utf-8")
        outputs.append(out_py)

    print("=" * 84)
    print("  [ZZ-OS 22 /zz22skydive] 스튜디오 앱 생성 완료 (Zero-Overwrite)")
    print("=" * 84)
    for p in outputs:
        print(f"  Output  : {p} ({p.stat().st_size:,} bytes)")
    print("  Cost    : $0.00 (100% Offline & SOTA Open-Source)")
    print("=" * 84)


def cmd_stitch(args):
    if not TEMPLATE_STITCH.exists():
        print(f"[ERROR] Stitch 프롬프트 파일이 없습니다: {TEMPLATE_STITCH}")
        sys.exit(1)
    content = TEMPLATE_STITCH.read_text(encoding="utf-8")
    if args.out:
        out_path = next_numbered_path(pathlib.Path(args.out).resolve(), "zzskydive_stitch_prompt", ".md")
        out_path.write_text(content, encoding="utf-8")
        print(f"[ZZ-OS 22 /zz22skydive] Stitch 프롬프트 내보내기 완료: {out_path}")
    else:
        print(content)


def main():
    parser = argparse.ArgumentParser(description="ZZ-OS [22] /zz22skydive Universal Live-Drawing & Clock Studio Engine")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("info", help="Show sealed template integrity (SHA-256 & size)")
    sub.add_parser("spec", help="Print /zz22skydive architecture & $0 SOTA stack spec")

    p_gen = sub.add_parser("generate", help="Generate Skydive Live Studio HTML (and optional Python Desktop app)")
    p_gen.add_argument("--dir", default=".", help="Target project directory (uses result/ if present)")
    p_gen.add_argument("--title", default="zzskydive_studio", help="Title & filename slug")
    p_gen.add_argument("--with-desktop", action="store_true", help="Also generate pure Python tkinter desktop app")

    p_stitch = sub.add_parser("stitch-prompt", help="Print or export finalized Google Stitch 2-screen UI/UX prompts")
    p_stitch.add_argument("--out", default="", help="Optional target directory to export markdown prompt")

    args = parser.parse_args()
    if args.cmd == "generate":
        cmd_generate(args)
    elif args.cmd == "spec":
        cmd_spec(args)
    elif args.cmd == "stitch-prompt":
        cmd_stitch(args)
    else:
        cmd_info(args)


if __name__ == "__main__":
    main()
