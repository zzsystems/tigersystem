#!/usr/bin/env python3
"""
ZZ-OS [21] /zz21panorama (= /zzpanorama · /zz파노라마)
360-Degree Curved Surround Monitor Wall Circular Disc VR Engine (v1.0)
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
TEMPLATE_HTML = SKILL_DIR / "templates" / "panorama_surround_vr_master.html"

THEMES = {
    "terrain": "작전실경",
    "command": "384관제실",
    "city":    "야간도심",
    "space":   "우주성운",
}

PRESETS = {
    "dmz":      ("38.2485", "127.2130", "2.5", "철원 DMZ 평야", "dmz"),
    "coast":    ("37.9690", "124.6305", "3.0", "백령도 서북해안", "coast"),
    "mountain": ("37.1640", "128.9856", "4.0", "강원 태백산악", "mountain"),
    "urban":    ("37.5665", "126.9780", "2.0", "서울 도심복합", "urban"),
    "campus":   ("35.8147", "127.0894", "1.2", "전주대 테스트베드", "campus"),
}


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def next_numbered_path(target_dir: pathlib.Path, slug: str) -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    max_num = 0
    for item in out_dir.iterdir():
        m = re.match(r"^\[(\d{3})\]_", item.name)
        if m:
            max_num = max(max_num, int(m.group(1)))
    clean_slug = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "360도파노라마_서라운드VR"
    return out_dir / f"[{max_num + 1:03d}]_{clean_slug}.html"


def cmd_info(_args):
    if not TEMPLATE_HTML.exists():
        print(f"[ERROR] 마스터 템플릿이 없습니다: {TEMPLATE_HTML}")
        sys.exit(1)
    size = TEMPLATE_HTML.stat().st_size
    digest = sha256_file(TEMPLATE_HTML)
    print("=" * 82)
    print("  [ZZ-OS 21] /zz21panorama (= /zzpanorama · /zz파노라마) — 마스터 금고 상태")
    print("=" * 82)
    print(f"  Template : {TEMPLATE_HTML}")
    print(f"  Size     : {size:,} bytes")
    print(f"  SHA-256  : {digest}")
    print("  Surround : 원반 외곽 담 360° 곡면 입체 서라운드 모니터 (THREE.BackSide 무차단 투시)")
    print("  Themes   : terrain(작전실경) | command(384관제실) | city(야간도심) | space(우주성운) | MP4/JPG 투영")
    print("  API Cost : $0.00 (무료/프로 수강생 100% 자립 실행 · Three.js + WebXR + Web Audio)")
    print("=" * 82)


def cmd_spec(_args):
    print("=" * 82)
    print("  [ZZ-OS 21 /zz21panorama] 외곽 담 360° 입체 서라운드 파노라마 VR 규격")
    print("=" * 82)
    print("  • /zz20diorama  : 외곽 담 없는 순수 공중부양 둥근 원반 디오라마")
    print("  • /zz21panorama : 원반 외곽(R=5.58m, H=3.75m)에 360° 곡면 입체 서라운드 모니터 장착")
    print("  • 투시 원리     : THREE.BackSide 단방향 렌더링 -> 외부 오빗 시 시야 가림 0%, 내부 FPV/VR 시 360° 완전 포위")
    print("  • 4대 실시간 벽 : 작전실경(산악/바다/드론/악조건) · 384관제실(48모니터) · 야간도심 · 우주성운")
    print("  • 영상/사진 투영: MP4/WebM(Project Genie 등) · PNG/JPG 360° 파노라마 파일 드래그&드롭 즉시 재생")
    print("=" * 82)


def cmd_generate(args):
    if not TEMPLATE_HTML.exists():
        print(f"[ERROR] 마스터 템플릿을 찾을 수 없습니다: {TEMPLATE_HTML}")
        sys.exit(1)

    target_dir = pathlib.Path(args.dir).resolve()
    title = args.title.strip() or "360도파노라마_서라운드모니터_원반VR"
    out_path = next_numbered_path(target_dir, title)

    html = TEMPLATE_HTML.read_text(encoding="utf-8")
    html = re.sub(r"<title>[^<]*</title>", f"<title>{title} — ZZ-OS [21] 360° 파노라마 서라운드 VR</title>", html, count=1)
    html = re.sub(r"<h1>[^<]*</h1>", f"<h1>{title} — 360° 외곽 서라운드 파노라마 VR ($0 오픈소스)</h1>", html, count=1)

    if args.preset and args.preset in PRESETS:
        lat, lon, rad, name, biome = PRESETS[args.preset]
        html = html.replace(
            "deployAO(38.2485, 127.2130, 2.5, '철원 DMZ 평야', 'dmz');",
            f"deployAO({lat}, {lon}, {rad}, '{name}', '{biome}');",
            1,
        )
    if args.theme and args.theme in THEMES:
        html = html.replace("panoTheme: 'terrain'", f"panoTheme: '{args.theme}'", 1)

    out_path.write_text(html, encoding="utf-8")
    print("=" * 82)
    print("  [ZZ-OS 21 /zz21panorama] 360° 서라운드 파노라마 3D/VR 공간 생성 완료")
    print("=" * 82)
    print(f"  Output  : {out_path}")
    print(f"  Size    : {out_path.stat().st_size:,} bytes")
    print(f"  Theme   : {args.theme} ({THEMES[args.theme]}) | Preset: {args.preset} | Cost: $0.00")
    print("=" * 82)


def main():
    parser = argparse.ArgumentParser(description="ZZ-OS [21] /zz21panorama 360-Degree Surround Monitor VR Engine")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("info", help="Show sealed template integrity (SHA-256 & size)")
    sub.add_parser("spec", help="Print 360-degree surround panorama specification")

    p_gen = sub.add_parser("generate", help="Generate a new 360-degree surround panorama VR HTML")
    p_gen.add_argument("--dir", default=".", help="Target project directory (uses result/ if present)")
    p_gen.add_argument("--title", default="360도파노라마_서라운드모니터_원반VR", help="Title & filename slug")
    p_gen.add_argument("--preset", choices=list(PRESETS.keys()), default="dmz", help="Default terrain preset")
    p_gen.add_argument("--theme", choices=list(THEMES.keys()), default="terrain", help="Default 360 surround wall theme")

    args = parser.parse_args()
    if args.cmd == "generate":
        cmd_generate(args)
    elif args.cmd == "spec":
        cmd_spec(args)
    else:
        cmd_info(args)


if __name__ == "__main__":
    main()
