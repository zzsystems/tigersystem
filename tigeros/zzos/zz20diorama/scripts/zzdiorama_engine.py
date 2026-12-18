#!/usr/bin/env python3
"""
ZZ-OS [20] /zz20diorama (= /zzdiorama · /zz디오라마)
Circular Disc 3D/VR Diorama Simulation Space Generator & Asset Engine (v1.0)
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
TEMPLATE_HTML = SKILL_DIR / "templates" / "circular_disc_vr_master.html"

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
    clean_slug = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "둥근원반VR_디오라마"
    return out_dir / f"[{max_num + 1:03d}]_{clean_slug}.html"


def cmd_info(_args):
    if not TEMPLATE_HTML.exists():
        print(f"[ERROR] 마스터 템플릿이 없습니다: {TEMPLATE_HTML}")
        sys.exit(1)
    size = TEMPLATE_HTML.stat().st_size
    digest = sha256_file(TEMPLATE_HTML)
    print("=" * 80)
    print("  [ZZ-OS 20] /zz20diorama (= /zzdiorama · /zz디오라마) — 마스터 금고 상태")
    print("=" * 80)
    print(f"  Template : {TEMPLATE_HTML}")
    print(f"  Size     : {size:,} bytes")
    print(f"  SHA-256  : {digest}")
    print("  Features : 3D 공중부양 원반 · A/B/C 포장코스 · 12대 실물 장애물 · 실제 3D 건축물 9종")
    print("             실물 100대 스턴트독 · 전체화면(F)/작게하기(ESC) · WebXR/SBS VR · Ultra 투영")
    print("  API Cost : $0.00 (무료/프로 수강생 100% 자립 실행 · Three.js + WebXR + Web Audio)")
    print("=" * 80)


def cmd_spec(_args):
    print("=" * 80)
    print("  [ZZ-OS 20 /zz20diorama] 둥근원반 디오라마 3D/VR 공간 표준 규격")
    print("=" * 80)
    print("  1. 원반 규격   : R=5.4m 공중부양 원반 · 발광 메탈 베젤 · 외곽 360도 나침반 링 · 기본 정지뷰(어지러움 0%)")
    print("  2. 3대 코스    : 🟢 A코스(R=0.415 우회) · 🔵 B코스(R=0.280 험지) · 🟠 C코스(R=0.145 복합)")
    print("  3. 12대 장애물 : 라바콘·바리케이드·낙석·모래주머니(우회) | 물웅덩이·허들·타이어(점프)")
    print("                   저상포복게이트·레이더아치(포복) | 아치형 경사다리(등반)")
    print("  4. 9대 건축물  : 전술 관제타워(중앙) · 축구장 · 골프장 · 헬기장/격납고 · 지휘/AI빌딩 · 연구동/막사 · 소나무숲")
    print("  5. VR & 제어   : 3D원반(디오라마) · 1인칭FPV(파노라마) · VR입체시(SBS 64mm) · WebXR · 전체화면(F)/작게하기(ESC)")
    print("  6. Ultra 옵션  : Project Genie MP4/WebM 및 위성 이미지 드래그&드롭 원반 실시간 투영")
    print("=" * 80)


def cmd_generate(args):
    if not TEMPLATE_HTML.exists():
        print(f"[ERROR] 마스터 템플릿을 찾을 수 없습니다: {TEMPLATE_HTML}")
        sys.exit(1)

    target_dir = pathlib.Path(args.dir).resolve()
    title = args.title.strip() or "둥근원반 디오라마 3D/VR 시뮬레이터"
    out_path = next_numbered_path(target_dir, title)

    html = TEMPLATE_HTML.read_text(encoding="utf-8")
    html = re.sub(r"<title>[^<]*</title>", f"<title>{title} — ZZ-OS [20] 둥근원반 3D/VR 디오라마</title>", html, count=1)
    html = re.sub(r"<h1>[^<]*</h1>", f"<h1>{title} — 둥근원반 3D/VR 디오라마 ($0 오픈소스)</h1>", html, count=1)

    if args.preset and args.preset in PRESETS:
        lat, lon, rad, name, biome = PRESETS[args.preset]
        html = html.replace(
            "deployAO(38.2485, 127.2130, 2.5, '철원 DMZ 평야', 'dmz');",
            f"deployAO({lat}, {lon}, {rad}, '{name}', '{biome}');",
            1,
        )

    out_path.write_text(html, encoding="utf-8")
    print("=" * 80)
    print("  [ZZ-OS 20 /zz20diorama] 둥근원반 3D/VR 시뮬레이션 공간 생성 완료")
    print("=" * 80)
    print(f"  Output  : {out_path}")
    print(f"  Size    : {out_path.stat().st_size:,} bytes")
    print(f"  Preset  : {args.preset or 'dmz'} | Cost: $0.00 (Zero Paid API)")
    print("=" * 80)


def main():
    parser = argparse.ArgumentParser(description="ZZ-OS [20] /zz20diorama 3D/VR Circular Disc Diorama Engine")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("info", help="Show sealed template integrity (SHA-256 & size)")
    sub.add_parser("spec", help="Print 3D/VR circular disc diorama specification")

    p_gen = sub.add_parser("generate", help="Generate a new circular disc 3D/VR diorama HTML (no overwrite)")
    p_gen.add_argument("--dir", default=".", help="Target project directory (uses result/ if present)")
    p_gen.add_argument("--title", default="둥근원반_디오라마_3DVR_시뮬레이터", help="Title & filename slug")
    p_gen.add_argument("--preset", choices=list(PRESETS.keys()), default="dmz", help="Default terrain preset")

    args = parser.parse_args()
    if args.cmd == "generate":
        cmd_generate(args)
    elif args.cmd == "spec":
        cmd_spec(args)
    else:
        cmd_info(args)


if __name__ == "__main__":
    main()
