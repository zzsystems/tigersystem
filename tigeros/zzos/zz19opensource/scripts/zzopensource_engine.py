#!/usr/bin/env python3
"""
ZZ-OS [19] /zz19opensource (= /zzopensource · /zz오픈소스)
SOTA Open-Source First, Token Minimization & Tier-1 Quality Engine (v2.0)
Pure Python 3 standard library only (0 external packages, $0.00 API cost).
"""
import argparse
import importlib.util
import os
import pathlib
import re
import sys

SOTA_ENGINE_PATH = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos" / "zz36sota" / "scripts" / "zzsota_engine.py"


def _load_sota_module():
    if not SOTA_ENGINE_PATH.exists():
        return None
    spec = importlib.util.spec_from_file_location("zzsota_engine", str(SOTA_ENGINE_PATH))
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

DOMAINS = [
    {
        "id": "01",
        "name": "3D/VR · 월드모델 · 공간음향",
        "keywords": ["vr", "3d", "webxr", "genie", "world", "원반", "디오라마", "시뮬", "가상현실", "splat", "gaussian", "three"],
        "stack": [
            "Three.js (MIT) + WebXR Device API + SBS 입체시",
            "GaussianSplats3D / PlayCanvas SuperSplat (3DGS 원반)",
            "HY-World 2.0 / Matrix-Game 4.0 / Meta WorldGen (오픈소스 월드모델)",
            "Web Audio API 3D HRTF 절차적 공간음향",
        ],
        "paid_alt": "Genie 4 종량제 API (~$0.10/초, ~$360/시간)",
        "saving": "$0 영구 무료 · 60fps 6DoF VR · 120초 제한 0%",
    },
    {
        "id": "02",
        "name": "음성 인식 (ASR · 자막)",
        "keywords": ["asr", "stt", "자막", "음성인식", "whisper", "녹취", "트랜스크립트"],
        "stack": ["faster-whisper (Whisper large-v3-turbo)", "WhisperX (0.00ms 음소 정렬)"],
        "paid_alt": "유료 STT/자막 API",
        "saving": "$0 로컬/Colab 실행 · 정밀 타임스탬프",
    },
    {
        "id": "03",
        "name": "음성 합성 (TTS · 다중성우)",
        "keywords": ["tts", "음성", "성우", "보이스", "나레이션", "오디오", "더빙"],
        "stack": ["edge-tts", "F5-TTS", "CosyVoice 2", "Kokoro", "XTTS-v2"],
        "paid_alt": "ElevenLabs 등 유료 TTS API",
        "saving": "$0 무제한 생성 · 다중 화자 감정 제어",
    },
    {
        "id": "04",
        "name": "영상 · 립싱크 · 모션",
        "keywords": ["video", "영상", "동영상", "쇼츠", "립싱크", "mp4", "ffmpeg", "remotion", "영화"],
        "stack": ["MuseTalk 1.5", "LivePortrait", "Wan2.1/2.2", "FFmpeg", "OpenCV", "Remotion (+ Colab T4)"],
        "paid_alt": "유료 비디오 생성 API",
        "saving": "85~100% 구간 $0 대량생산",
    },
    {
        "id": "05",
        "name": "문서 · PDF · HWPX · OCR",
        "keywords": ["pdf", "hwpx", "docx", "ppt", "문서", "보고서", "ocr", "한글", "워드"],
        "stack": ["PyMuPDF (fitz)", "Docling", "Marker", "PaddleOCR", "python-docx", "lxml (OOXML/HWPX)"],
        "paid_alt": "유료 문서 파싱/OCR API",
        "saving": "레이아웃 Zero-Drift · LLM 토큰 95% 절감",
    },
    {
        "id": "06",
        "name": "비전 · 배경제거 · 객체인식",
        "keywords": ["vision", "이미지", "사진", "배경제거", "객체", "yolo", "sam", "얼굴", "검출"],
        "stack": ["SAM 2", "YOLO11", "rembg", "Pillow", "InsightFace (ArcFace)"],
        "paid_alt": "유료 비전 API",
        "saving": "100% 로컬 정량 분석 · $0",
    },
    {
        "id": "07",
        "name": "로컬 LLM · 임베딩 · RAG",
        "keywords": ["llm", "rag", "임베딩", "검색", "요약", "분류", "ollama", "gemma", "qwen"],
        "stack": ["Gemma 3 (DeepMind)", "Qwen 2.5/3", "BGE-M3", "FAISS / SQLite FTS5", "Ollama / vLLM"],
        "paid_alt": "대량 배치 유료 LLM 토큰 과금",
        "saving": "반복 분류·임베딩·RAG 토큰 0 소모",
    },
    {
        "id": "08",
        "name": "데이터 · ML · 시각화",
        "keywords": ["data", "데이터", "ml", "분석", "차트", "대시보드", "csv", "excel", "통계", "ann"],
        "stack": ["DuckDB", "Polars", "PyTorch", "LightGBM", "scikit-learn", "ECharts / Plotly"],
        "paid_alt": "클라우드 유료 BI/연산",
        "saving": "초고속 로컬 연산 · 0-토큰 집계",
    },
    {
        "id": "09",
        "name": "3D CAD · 도면 · 피지컬AI",
        "keywords": ["cad", "도면", "rhino", "로봇", "회로", "기구", "3d모델", "blender", "kicad", "arduino", "esp32"],
        "stack": ["CadQuery", "OpenSCAD", "Blender CLI", "KiCad CLI", "Trimesh", "Rhino Python"],
        "paid_alt": "고비용 외주 모델링/유료 플러그인",
        "saving": "파라메트릭 정밀 공학 모델 자동 생성",
    },
    {
        "id": "10",
        "name": "웹앱 · 인터랙티브 배포",
        "keywords": ["web", "웹", "html", "vercel", "react", "대시보드", "배포", "강의", "수강생"],
        "stack": ["단일 자립 HTML / Vite + React", "Tailwind CSS", "Vercel Hobby ($0)", "GitHub Pages ($0)"],
        "paid_alt": "유료 SaaS 호스팅",
        "saving": "수강생 무료/프로 100% 즉시 재현 · $0 호스팅",
    },
    {
        "id": "11",
        "name": "이미지 생성 · 레이어 스튜디오 (/zz나노바나나3)",
        "keywords": [
            "나노바나나", "nanobanana", "이미지생성", "그림생성", "flux", "z-image", "sdxl",
            "인페인팅", "inpaint", "레이어", "psd", "pptx", "svg", "하드마스크", "리컬러", "colab", "허깅페이스"
        ],
        "stack": [
            "FLUX.1-schnell (HF 무료 / Colab 4-bit NF4) · Tongyi-MAI/Z-Image-Turbo · SDXL-Turbo",
            "diffusers + bitsandbytes (NF4 4-bit 양자화 · 무료 Colab T4 15GB)",
            "OpenCV (Inpaint 배경복원 · GrabCut · CIE-Lab HEX 리컬러) + rembg + Pillow",
            "RapidOCR (ONNX 라이브 <text> SVG) · psd-tools (.PSD) · python-pptx (.PPTX)",
            "FastAPI/Uvicorn + cloudflared (TryCloudflare $0 GPU 브리지 터널)",
        ],
        "paid_alt": "유료 이미지 생성 API · 쿼터 제한 내장 생성기",
        "saving": "무료 요금제 수강생 쿼터 0% 소모 · $0 생성·4-Layer·PSD/PPTX 완결",
    },
]

PAID_PATTERNS = [
    (r"api\.openai\.com", "OpenAI Paid API Endpoint"),
    (r"api\.anthropic\.com", "Anthropic Paid API Endpoint"),
    (r"generativelanguage\.googleapis\.com/v1beta/interactions", "Gemini Interactions (Genie 4 Paid Stream)"),
    (r"api\.elevenlabs\.io", "ElevenLabs Paid TTS Endpoint"),
    (r"sk-[A-Za-z0-9]{20,}", "Hardcoded Secret API Key Pattern"),
    (r"AIza[0-9A-Za-z\-_]{35}", "Hardcoded Google API Key Pattern"),
]


def cmd_matrix(_args):
    print("=" * 84)
    print("  [ZZ-OS 19] /zz19opensource (= /zzopensource · /zz오픈소스) — 11대 SOTA 오픈소스 매트릭스")
    print("=" * 84)
    for d in DOMAINS:
        print(f"  [{d['id']}] {d['name']}")
        print(f"       1순위 SOTA : {' | '.join(d['stack'])}")
        print(f"       절감 효과  : {d['saving']}  (대체: {d['paid_alt']})")
    print("=" * 84)


def cmd_route(args):
    task = args.task.strip()
    low = task.lower()
    matched = []
    for d in DOMAINS:
        score = sum(1 for kw in d["keywords"] if kw in low)
        if score > 0:
            matched.append((score, d))
    matched.sort(key=lambda x: x[0], reverse=True)
    if not matched:
        matched = [(1, DOMAINS[9]), (1, DOMAINS[7])]

    print("=" * 84)
    print("  [ZZ-OS 19 /zz19opensource] 작업 분해 & SOTA 오픈소스 라우팅 판정")
    print("=" * 84)
    print(f"  작업 목표  : {task}")
    print("  구간 분리  : [A] SOTA 오픈소스/로컬·브라우저 처리 (85~100%) | [B] LLM 핵심 설계·검수 (0~15%)")
    print("  절대 원칙  : 저품질 타협 0% · 유료 API 과금 $0 기본선 · 선택적 Ultra 플러그인 분리")
    print("-" * 84)
    for idx, (_, d) in enumerate(matched[:4], 1):
        print(f"  추천 #{idx} [{d['id']}] {d['name']}")
        for item in d["stack"]:
            print(f"     • {item}")
        print(f"     ↳ 절감: {d['saving']}")
    print("-" * 84)
    print("  [품질 게이트] 자체 실측 검증(Harness) 미달 시 저품질 반환 금지 -> 상위 SOTA 교체 후 보고")
    print("=" * 84)
    if getattr(args, "with_sota", False):
        sota_mod = _load_sota_module()
        if sota_mod and hasattr(sota_mod, "cmd_craft"):
            print()
            sota_mod.cmd_craft(argparse.Namespace(task=task, with_opensource=True))


def cmd_search(args):
    q = args.query.strip().lower()
    hits = []
    for d in DOMAINS:
        blob = " ".join([d["name"], *d["keywords"], *d["stack"], d["paid_alt"], d["saving"]]).lower()
        if q in blob:
            hits.append(d)
    print(f"[ZZ-OS 19 /zz19opensource SEARCH] query='{args.query}' -> {len(hits)} domain(s) matched")
    for d in hits:
        print(f"  [{d['id']}] {d['name']} :: {' | '.join(d['stack'])}")


def cmd_audit(args):
    root = pathlib.Path(args.dir).resolve()
    if not root.exists():
        print(f"[ERROR] 대상 경로를 찾을 수 없습니다: {root}")
        sys.exit(1)

    exts = {".html", ".htm", ".js", ".ts", ".jsx", ".tsx", ".py", ".json", ".ps1"}
    scanned = 0
    findings = []
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in exts:
            continue
        if any(part in {"node_modules", ".git", "__pycache__", ".venv"} for part in p.parts):
            continue
        scanned += 1
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for pat, label in PAID_PATTERNS:
            if re.search(pat, text):
                findings.append((str(p.relative_to(root)), label))

    print("=" * 84)
    status = "100% PASS ($0 Open-Source / Zero Paid Lock-in)" if not findings else f"REVIEW NEEDED ({len(findings)} paid ref(s))"
    print(f"  [ZZ-OS 19 /zz19opensource AUDIT] {status}")
    print("=" * 84)
    print(f"  Target Dir : {root}")
    print(f"  Scanned    : {scanned} source file(s)")
    if findings:
        for rel, label in findings:
            print(f"   - [WARN] {rel} : {label}")
    else:
        print("   - 유료 API 키 하드코딩 / 강제 유료 엔드포인트 0건 확인!")
    print("=" * 84)
    if getattr(args, "with_sota", False):
        sota_mod = _load_sota_module()
        if sota_mod and hasattr(sota_mod, "cmd_verify"):
            print()
            sota_mod.cmd_verify(argparse.Namespace(dir=str(root), with_opensource=False))


def main():
    parser = argparse.ArgumentParser(description="ZZ-OS [19] /zz19opensource SOTA Open-Source First Engine")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("matrix", help="Show 11-domain SOTA open-source matrix")

    p_route = sub.add_parser("route", help="Route task to SOTA open-source stack")
    p_route.add_argument("--task", required=True, help="Task description")
    p_route.add_argument("--with-sota", action="store_true", help="Combined mode: chain /zz36sota Clean-Room skill craft")

    p_search = sub.add_parser("search", help="Search SOTA open-source stack by keyword")
    p_search.add_argument("--query", required=True, help="Keyword")

    p_audit = sub.add_parser("audit", help="Audit directory for $0 open-source readiness")
    p_audit.add_argument("--dir", default=".", help="Directory path")
    p_audit.add_argument("--with-sota", action="store_true", help="Combined mode: also run /zz36sota Clean-Room audit")

    args = parser.parse_args()
    if args.cmd == "route":
        cmd_route(args)
    elif args.cmd == "search":
        cmd_search(args)
    elif args.cmd == "audit":
        cmd_audit(args)
    else:
        cmd_matrix(args)


if __name__ == "__main__":
    main()
