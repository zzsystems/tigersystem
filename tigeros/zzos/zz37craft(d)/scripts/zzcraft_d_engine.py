#!/usr/bin/env python3
r"""
ZZ-OS [37] /zz37craft(d) (= /zzcraft(d) · /zz장인정신(d) · /zz장인정신(d)_적용기법)
Traditional Master-Craft Design, Drawing, Image, Vector & Layer Engine (v1.0)
Built on /zz36sota (/zzsota) & /zz19opensource (/zzopensource) Clean-Room $0 SOTA stack.
Pure Python 3 standard library only (0 external packages, $0.00 API cost).
"""
import argparse
import datetime
import importlib.util
import json
import pathlib
import re
import struct
import sys
import zipfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
SBOM_FILE = SKILL_DIR / "APPLIED_TECH_SBOM.md"
ZZOS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos"
SOTA_ENGINE_PATH = ZZOS_DIR / "zz36sota" / "scripts" / "zzsota_engine.py"

STAGES = [
    ("Stage 1", "기획·아트디렉션·SOW 고정 (/zz11sow)", "용도·해상도(2K/4K/8K·300DPI)·6대 화풍·금지선 DESIGN_SPEC.json 확정"),
    ("Stage 2", "구도·그리드·정본 캐릭터/팔레트 설계", "황금비/타이포 그리드·HEX 팔레트·ControlNet(Canny/Depth/Pose) 가이드 고정"),
    ("Stage 3", "Tier-1 $0 SOTA 생성", "FLUX.1-schnell·Z-Image-Turbo·SDXL-Turbo·IP-Adapter (+ /zz31nanobanana3·/zz32modalzero)"),
    ("Stage 4", "정밀 픽셀·레이어 외과 편집", "SAM 2/BiRefNet RGBA 누끼·4-Layer 배경복원·하드마스크 0% 픽셀락·CIE-Lab/HSV 리컬러·2중 접지 그림자·4K/8K 업스케일"),
    ("Stage 5", "정밀 벡터·타이포·인포그래픽 작도", "코드 SVG·VTracer 다색 벡터화·Rough.js·RapidOCR 라이브 <text>·OFL 한글 폰트(0-Tofu)"),
    ("Stage 6", "5종 무손실 프로덕션 멀티포맷 출고", "RGBA PNG(300DPI) · Layered SVG · 네이티브 .PSD · 수정가능 .PPTX · 벡터 PDF (Zero-Overwrite)"),
    ("Stage 7", "장인 전수 정량·시각 QA & 봉인", "PNG IHDR/RGBA·SVG/PSD/PPTX 자동 실측 + 컨택트시트 육안 감사 + /zz36sota verify + /zz12dod 성적서"),
]

SOTA_STACK = [
    ("01. AI 실사·아트·일러스트 생성", "FLUX.1-schnell · Z-Image-Turbo · SDXL-Turbo · diffusers+NF4", "Apache-2.0 / MIT", "무료 Colab T4 / HF / /zz32modalzero GPU · 유료 API $0"),
    ("02. 구도·캐릭터 일관성 제어", "ControlNet (Canny·Depth·Lineart·Pose) · IP-Adapter", "Apache-2.0 / MIT", "멀티컷 캐릭터 외형·구도·화풍 100% 고정"),
    ("03. 정밀 누끼·4-Layer·픽셀 외과", "SAM 2 · BiRefNet/rembg · LaMa · OpenCV · Pillow", "Apache-2.0 / MIT", "RGBA 투명 누끼 · 배경복원 · 하드마스크 0% 픽셀락 · 휘도보존 리컬러"),
    ("04. 초해상도·색보정·조명 조화", "Real-ESRGAN · SwinIR · OpenCV Ambient Grading", "BSD-3 / Apache-2.0", "2K/4K/8K 업스케일 · 물리 접지 2중 그림자 · 환경 색온도 동조"),
    ("05. 정밀 벡터·타이포·인포그래픽", "W3C SVG 2 · VTracer · Rough.js · RapidOCR · Typst · CairoSVG", "MIT / Apache-2.0 / OFL", "라이브 <text> SVG · 클린 벡터화 · 0-Tofu 한글 출판"),
    ("06. 5종 프로덕션 출고·자동 QA", "RGBA PNG · Layered SVG · psd-tools(.PSD) · python-pptx(.PPTX)", "MIT / PSF", "레이어 100% 수정가능 납품 + 순수 Python 정량 실측 QA"),
]

STYLE_PRESETS = {
    "auto": "작업 목적 기반 자동 최적 화풍",
    "photoreal_commercial": "상업 스튜디오 초고화질 실사 (조명·질감·심도 정밀 제어)",
    "editorial_illustration": "한국 수채·잉크·에디토리얼 일러스트 (강제 사진풍 왜곡 0%)",
    "graphic_novel": "그래픽노블·만화 라인아트 (명확한 잉크 외곽선·셀/수채 셰이딩)",
    "arch_cad_diagram": "건축·공학 설명도·아이소메트릭·단면도 (정밀 치수선·벡터 타이포)",
    "minimal_vector": "미니멀 브랜드 벡터·아이콘·인포그래픽 (클린 패스·그리드 정렬)",
    "historical_monochrome": "은염 흑백 역사화보·다큐멘터리 스틸 (정밀 톤 커브·그레인)",
}


def next_numbered_path(target_dir: pathlib.Path, slug: str, ext: str) -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max(
        [int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))],
        default=0,
    )
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz37craft_d"
    return out_dir / f"[{mx + 1:03d}]_{clean}{ext}"


def inspect_png(p: pathlib.Path) -> dict:
    data = p.read_bytes()
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return {"ok": False, "detail": "Invalid PNG signature"}
    w, h, bit_depth, color_type = struct.unpack(">IIBB", data[16:26])
    ctype_map = {0: "Gray", 2: "RGB", 3: "Indexed", 4: "GrayA", 6: "RGBA"}
    return {
        "ok": w > 0 and h > 0,
        "detail": f"{w}x{h}px, {bit_depth}-bit {ctype_map.get(color_type, str(color_type))}, {len(data):,} bytes",
    }


def inspect_svg(p: pathlib.Path) -> dict:
    txt = p.read_text(encoding="utf-8", errors="ignore")
    has_svg = "<svg" in txt.lower()
    has_vb = "viewbox" in txt.lower()
    text_cnt = len(re.findall(r"<text\b", txt, re.I))
    has_tofu = "\ufffd" in txt or "□" in txt
    ok = has_svg and not has_tofu
    return {
        "ok": ok,
        "detail": f"svg={has_svg}, viewBox={has_vb}, live_<text>={text_cnt}, tofu={has_tofu}, {p.stat().st_size:,} bytes",
    }


def inspect_psd(p: pathlib.Path) -> dict:
    head = p.read_bytes()[:26]
    if len(head) < 26 or head[:4] != b"8BPS":
        return {"ok": False, "detail": "Invalid PSD (8BPS) header"}
    channels, h, w, depth = struct.unpack(">HIIH", head[12:24])
    return {"ok": w > 0 and h > 0, "detail": f"PSD {w}x{h}px, ch={channels}, {depth}-bit, {p.stat().st_size:,} bytes"}


def inspect_pptx(p: pathlib.Path) -> dict:
    try:
        with zipfile.ZipFile(p, "r") as zf:
            names = zf.namelist()
            slides = [n for n in names if re.match(r"^ppt/slides/slide\d+\.xml$", n)]
            return {"ok": len(slides) > 0, "detail": f"PPTX slides={len(slides)}, {p.stat().st_size:,} bytes"}
    except zipfile.BadZipFile:
        return {"ok": False, "detail": "Invalid PPTX zip container"}


def inspect_pdf(p: pathlib.Path) -> dict:
    head = p.read_bytes()[:8]
    ok = head.startswith(b"%PDF-") and p.stat().st_size > 100
    return {"ok": ok, "detail": f"PDF header={head[:8].decode('ascii', errors='replace').strip()}, {p.stat().st_size:,} bytes"}


def cmd_pipeline(_args):
    print("=" * 98)
    print("  [ZZ-OS 37] /zz37craft(d) (= /zzcraft(d) | /zz장인정신(d) | /zz장인정신(d)_적용기법)")
    print("  전통 장인 7단계 디자인·드로잉·이미지·벡터·레이어 마스터 엔진 (v1.0 | /zzsota + /zzopensource)")
    print("=" * 98)
    print("  [트랙 구분] /zz23direct(d) = 초고속 실시간 시안 (1~2)  vs  /zz37craft(d) = 장인 정밀 완제품 (10)")
    print("  [품질 목표] 상용 최고급 AI 이미지·그래픽 도구 대비 동등 이상 (>=100%) | 불법복제 시비 0%")
    print("-" * 98)
    for sid, title, desc in STAGES:
        print(f"  [{sid}] {title}")
        print(f"           -> {desc}")
    print("-" * 98)
    print("  [빠른 실행]")
    print('   - 스택 조회 : python zzcraft_d_engine.py stack')
    print('   - 명세 생성 : python zzcraft_d_engine.py plan --task "<목표>" --style editorial_illustration --dir "<폴더>"')
    print('   - 정량 QA   : python zzcraft_d_engine.py qa --dir "<산출물폴더>"')
    print('   - 이중 감사 : python zzcraft_d_engine.py audit --dir "<폴더>"')
    print("=" * 98)


def cmd_stack(_args):
    print("=" * 98)
    print("  [ZZ-OS 37 /zz37craft(d) STACK] 6대 영역 최고급 $0 SOTA Permissive 오픈소스 풀스택")
    print("=" * 98)
    for area, tools, lic, role in SOTA_STACK:
        print(f"  {area}")
        print(f"     • 엔진     : {tools}")
        print(f"     • 라이선스 : {lic}")
        print(f"     • 역할     : {role}")
    print("=" * 98)


def cmd_plan(args):
    style_key = args.style if args.style in STYLE_PRESETS else "auto"
    fmts = [x.strip().lower() for x in args.formats.split(",") if x.strip()]
    spec = {
        "engine": "ZZ-OS [37] /zz37craft(d) (=/zzcraft(d) | /zz장인정신(d))",
        "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "task": args.task,
        "style_preset": style_key,
        "style_description": STYLE_PRESETS[style_key],
        "resolution_target": args.resolution,
        "export_formats": fmts,
        "shield_engines": ["/zz36sota (/zzsota · /zz오픈탑)", "/zz19opensource (/zzopensource · /zz오픈소스)"],
        "quality_rules": [
            "상용 최고급 AI 이미지·그래픽 도구 대비 동등 이상 (>=100% Parity)",
            "하드마스크 비대상 영역 픽셀 오차 0 수학적 보증",
            "강제 사진풍 왜곡 0% · 한글 깨짐(0-Tofu) 0건 · 입간판 합성 0건",
            "Permissive 오픈소스 전용 · 타사 코드/가중치/상표/UI 복제 0%",
        ],
        "stages": [{"id": s[0], "title": s[1], "spec": s[2], "status": "PENDING"} for s in STAGES],
    }

    if args.dir:
        out_path = next_numbered_path(pathlib.Path(args.dir).resolve(), "craft_d_design_spec", ".json")
        out_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[ZZ-OS 37 /zz37craft(d) PLAN] 7단계 장인 설계 명세서 저장 완료: {out_path} ({out_path.stat().st_size:,} bytes)")
    else:
        print(json.dumps(spec, ensure_ascii=False, indent=2))


def cmd_qa(args):
    root = pathlib.Path(args.dir).resolve()
    if not root.exists():
        print(f"[ERROR] 대상 폴더를 찾을 수 없습니다: {root}")
        sys.exit(1)

    inspectors = {
        ".png": inspect_png,
        ".svg": inspect_svg,
        ".psd": inspect_psd,
        ".pptx": inspect_pptx,
        ".pdf": inspect_pdf,
    }
    files = sorted(
        p for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() in inspectors
        and not any(part in {"node_modules", ".git", "__pycache__", ".venv"} for part in p.parts)
    )

    passed = 0
    failed = 0
    print("=" * 98)
    print(f"  [ZZ-OS 37 /zz37craft(d) QA] 산출물 정량 실측 검사 — 대상: {root}")
    print("=" * 98)
    if not files:
        print("  [INFO] 검사 대상 그래픽 산출물(.png/.svg/.psd/.pptx/.pdf) 0건")
    for p in files:
        res = inspectors[p.suffix.lower()](p)
        if res["ok"]:
            passed += 1
            badge = "PASS"
        else:
            failed += 1
            badge = "FAIL"
        print(f"  [{badge}] {str(p.relative_to(root)):<42} | {res['detail']}")
    print("-" * 98)
    print(f"  [요약] 총 {len(files)}건 | PASS: {passed} | FAIL: {failed}")
    print("=" * 98)
    if failed > 0:
        sys.exit(2)


def cmd_audit(args):
    if not SOTA_ENGINE_PATH.exists():
        print(f"[ERROR] /zz36sota 엔진을 찾을 수 없습니다: {SOTA_ENGINE_PATH}")
        sys.exit(1)
    spec = importlib.util.spec_from_file_location("zzsota_engine", str(SOTA_ENGINE_PATH))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    target = str(pathlib.Path(args.dir).resolve())
    mod.cmd_verify(argparse.Namespace(dir=target, with_opensource=True))


def cmd_sbom(_args):
    if SBOM_FILE.exists():
        print(SBOM_FILE.read_text(encoding="utf-8"))
    else:
        print(f"[ERROR] SBOM 문서를 찾을 수 없습니다: {SBOM_FILE}")


def main():
    parser = argparse.ArgumentParser(
        description="ZZ-OS [37] /zz37craft(d) — Traditional Master-Craft Design/Drawing/Image Engine"
    )
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("pipeline", help="Show 7-stage craftsman design/drawing pipeline")
    sub.add_parser("stack", help="Show 6-area $0 SOTA Permissive open-source stack")
    sub.add_parser("sbom", help="Print Clean-Room SBOM legal document")

    p_plan = sub.add_parser("plan", help="Generate 7-stage DESIGN_SPEC.json blueprint")
    p_plan.add_argument("--task", required=True, help="Design/drawing task description")
    p_plan.add_argument("--style", default="auto", choices=list(STYLE_PRESETS.keys()), help="Style preset")
    p_plan.add_argument("--resolution", default="4K (3840x2160, 300-DPI)", help="Target resolution")
    p_plan.add_argument("--formats", default="png,svg,psd,pptx", help="Comma-separated export formats")
    p_plan.add_argument("--dir", default="", help="Optional workspace directory to save Zero-Overwrite JSON")

    p_qa = sub.add_parser("qa", help="Quantitative inspection of PNG/SVG/PSD/PPTX/PDF outputs")
    p_qa.add_argument("--dir", default=".", help="Directory containing graphics outputs")

    p_audit = sub.add_parser("audit", help="Run /zz36sota + /zz19opensource Clean-Room & $0 audit")
    p_audit.add_argument("--dir", default=str(SKILL_DIR), help="Directory to audit")

    args = parser.parse_args()
    if args.cmd == "stack":
        cmd_stack(args)
    elif args.cmd == "plan":
        cmd_plan(args)
    elif args.cmd == "qa":
        cmd_qa(args)
    elif args.cmd == "audit":
        cmd_audit(args)
    elif args.cmd == "sbom":
        cmd_sbom(args)
    else:
        cmd_pipeline(args)


if __name__ == "__main__":
    main()
