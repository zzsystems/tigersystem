#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS [59] /zz59smartbook (= /zzsmartbook · /zz스마트북 · /zz스마트북_적용기법)
Pure Python 3 stdlib self-contained CLI engine ($0, zero external packages).
"""
import argparse
import hashlib
import json
import pathlib
import shutil
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
SCRIPTS_DIR = SKILL_DIR / "scripts"
WEBAPP_TPL = SCRIPTS_DIR / "zzsmartbook_webapp_universal.html"
TTS_API_SRC = SCRIPTS_DIR / "api_tts_serverless.py"
BATCH_MP4_SRC = SCRIPTS_DIR / "render_10min_bilingual_mp4.py"

TECHNIQUES_16 = [
    ("T01", "구글 시작페이지 미니멀 UI/UX", "빈 입력창·작은글씨 배제·3단계 스텝퍼·6대 AI 선택(모두아이 이음/a.ll/톡톡박사·ChatGPT·Claude·Gemini)"),
    ("T02", "20~50쪽 가변 페이지 & 영어 기본 6개국어", "20~50쪽 선택 · 한국어+영어 기본 포함 + 일본어·중국어·스페인어·프랑스어·베트남어 확장"),
    ("T03", "절대 철칙 #1 — 중복 이미지 0건 법칙", "SHA-256 + dHash 지각해시 + URL/파일명 중복 차단 · 1쪽=1고유 실사 · 도형 삽화 금지"),
    ("T04", "절대 철칙 #2 — Step 2 사전 승인 & 유지/교체 게이트", "작성 전 시나리오·실사 썸네일 필수 검토 · 고유 실사 클릭 시 유지/교체 체크박스 · 승인 시 체크 항목 일괄 재생성"),
    ("T05", "Zero-Antigravity 100% 브라우저 단독 두뇌", "$0 라이브 한·영 위키백과(exlimit=max & langlinks) + 동음이의 노이즈(대학/구축함/전철역)·중첩 한자괄호 3패스 정제 + 직결 LLM(HF/Gemini/Ollama)"),
    ("T06", "타주제 오염 0% & Openverse 429 회피", "사례 하드코딩 0건 · Wikimedia Commons CORS(origin=*) 4-Worker 병렬 수집 · 콘솔 에러 0건"),
    ("T07", "Step 3 고급 3D 양장북 리더", "표지 리본·좌/우 동적 책두께·3D 책넘김·라이트/세피아/야간 3테마·시각 썸네일 목차·1클릭 /HUMAN·ELI10·에세이 다듬기"),
    ("T08", "변동형 한·영 완독 & 자동 페이지 넘김", "제목 → 한글 전 문장 → 영문 전 문장 → 제3언어 → 최소 2.0초+ 여유 → 자동 넘김 → 마지막 쪽 자동 MP4 저장"),
    ("T09", "실제 신경망 음성 /api/tts 서버리스 키트", "Vercel $0 Python(edge-tts SunHi/Jenny + Google TTS 폴백 · 1,400자 · CORS * · 24h 캐시) — 브라우저 speechSynthesis 무음 한계 돌파"),
    ("T10", "영구 오디오 표준 — 따뜻한 낮은 첼로 BGM + -12dB 오토덕킹", "피아노 BGM 금지 · C2~G3 저음역 · lowpass 340Hz · 185Hz 바디 공명 · 32초 심리스 루프 · 낭독 중 -12dB 덕킹 · 완독 후 2.0초+ 여운"),
    ("T11", "33배 초고속 오프라인 WebCodecs MP4 엔진", "W3C VideoEncoder(H.264 Main 1280x720) + AudioEncoder(AAC 44.1kHz Stereo) + MIT mp4-muxer@5.2.2 인라인 · 16병렬 TTS · Float32 DSP 직결 믹싱 · ondequeue · 12분30초→22.7초"),
    ("T12", "무오염 CORS 캔버스 이미지 로더", "crossOrigin='anonymous' + fetch→blob 폴백으로 VideoFrame SecurityError 원천 차단"),
    ("T13", "5종 출력 & 깨끗한 수강생 오프라인 앱 추출", "단독 HTML · 113+링크 동적 PDF 1.4 · 16:9 HTML 슬라이드 · Marp MD 슬라이드 · 초고속 MP4 + DOM 클론 정화 오프라인 배포판"),
    ("T14", "로컬 10분+ 방송급 Python/FFmpeg 일괄 렌더러", "render_10min_bilingual_mp4.py 내장 — 대량/장편 오프라인 MP4 배치 렌더링 지원"),
    ("T15", "5대 황금프롬프트 + ASD-STE100 통합", "/zz58humanprompt(KILLCRITIC·ALT3·X10THINK·ELI10·/HUMAN) 및 명료 단문 규칙 내장"),
    ("T16", "3대 클라우드 출고 & 실측 QA 프로토콜", "모두아이 ZIP · AWS zzarchive.kr · Vercel(/api/tts) · GitHub + Playwright 0-에러 & FFmpeg volumedetect(-18dB/-1dB) 실측 검증"),
]


def cmd_info(_args):
    print("=" * 88)
    print("  [ZZ-OS 59] /zz59smartbook (= /zzsmartbook · /zz스마트북 · /zz스마트북_적용기법)")
    print("  Pure Universal Case-Free Smartbook Engine (All 16 Verified Techniques · $0 SOTA)")
    print("=" * 88)
    print(f"  Skill Dir   : {SKILL_DIR}")
    print(f"  WebApp Core : {WEBAPP_TPL.name} ({WEBAPP_TPL.stat().st_size:,} bytes, 0-Case, 0-CDN)")
    print(f"  TTS API Kit : {TTS_API_SRC.name} ({TTS_API_SRC.stat().st_size:,} bytes)")
    print(f"  Batch MP4   : {BATCH_MP4_SRC.name} ({BATCH_MP4_SRC.stat().st_size:,} bytes)" if BATCH_MP4_SRC.exists() else "  Batch MP4   : N/A")
    print("  Subcommands : info | techniques | scaffold --dir <path> | audit-images --dir <path> | verify")
    print("=" * 88)


def cmd_techniques(_args):
    print("=" * 88)
    print("  [/zzsmartbook] 무손실 탑재 16대 핵심·세부 기법 일람 (사례 오염 0%)")
    print("=" * 88)
    for tid, name, desc in TECHNIQUES_16:
        print(f"  {tid}. {name}")
        print(f"      -> {desc}")
    print("=" * 88)


def cmd_scaffold(args):
    out = pathlib.Path(args.dir).resolve()
    app_dir = out / "app"
    api_dir = out / "deploy_vercel" / "api"
    app_dir.mkdir(parents=True, exist_ok=True)
    api_dir.mkdir(parents=True, exist_ok=True)

    shutil.copy2(WEBAPP_TPL, app_dir / "index.html")
    shutil.copy2(WEBAPP_TPL, app_dir / "zzsmartbook-student-offline-webapp.html")
    shutil.copy2(WEBAPP_TPL, out / "deploy_vercel" / "index.html")
    shutil.copy2(TTS_API_SRC, api_dir / "tts.py")
    (out / "deploy_vercel" / "requirements.txt").write_text("edge-tts>=6.1.12\n", encoding="utf-8")
    if BATCH_MP4_SRC.exists():
        shutil.copy2(BATCH_MP4_SRC, out / "render_10min_bilingual_mp4.py")

    print(f"[SCAFFOLD OK] Pure universal zzsmartbook deployed to: {out}")
    print(f"  - WebApp (local/offline) : {app_dir / 'index.html'}")
    print(f"  - Vercel Serverless Kit  : {out / 'deploy_vercel'} (index.html + api/tts.py + requirements.txt)")


def cmd_audit_images(args):
    img_dir = pathlib.Path(args.dir).resolve()
    if not img_dir.exists():
        print(f"[ERROR] Directory not found: {img_dir}")
        sys.exit(1)
    exts = {".jpg", ".jpeg", ".png", ".webp"}
    files = sorted([p for p in img_dir.iterdir() if p.is_file() and p.suffix.lower() in exts])
    seen = {}
    dups = []
    for f in files:
        h = hashlib.sha256(f.read_bytes()).hexdigest()
        if h in seen:
            dups.append((f.name, seen[h]))
        else:
            seen[h] = f.name
    res = {"dir": str(img_dir), "total": len(files), "unique": len(seen), "duplicates": dups, "ok": len(dups) == 0}
    print(json.dumps(res, ensure_ascii=False, indent=2))
    if not res["ok"]:
        sys.exit(2)


def cmd_verify(_args):
    required = [
        SKILL_DIR / "SKILL.md",
        SKILL_DIR / "meta.json",
        SKILL_DIR / "APPLIED_TECH_SBOM.md",
        SKILL_DIR / "references" / "DETAIL_GUIDE.md",
        SKILL_DIR / "references" / "GRAPH_SPEC.json",
        SKILL_DIR / "evals" / "evals.json",
        WEBAPP_TPL,
        TTS_API_SRC,
    ]
    missing = [str(p) for p in required if not p.exists()]
    html_txt = WEBAPP_TPL.read_text(encoding="utf-8") if WEBAPP_TPL.exists() else ""
    checks = {
        "all_required_files_exist": len(missing) == 0,
        "missing": missing,
        "has_mp4_muxer_mit": "var Mp4Muxer =" in html_txt,
        "has_webcodecs_engine": "pickWebCodecsConfig" in html_txt and "VideoEncoder" in html_txt and "AudioEncoder" in html_txt,
        "has_low_cello_bgm": "getWarmLowCelloLoopBuffer" in html_txt and "celloFilter.frequency.value = 340" in html_txt,
        "has_keep_replace_gate": "rejectedKeys" in html_txt and "decision" in html_txt,
        "has_zero_case_bloat": WEBAPP_TPL.stat().st_size < 450_000 and "EMBEDDED_PHOTOS = []" in html_txt,
        "webapp_bytes": WEBAPP_TPL.stat().st_size if WEBAPP_TPL.exists() else 0,
        "techniques_count": len(TECHNIQUES_16),
    }
    print(json.dumps(checks, ensure_ascii=False, indent=2))
    ok = all(v is True for k, v in checks.items() if k.startswith(("all_", "has_")))
    if not ok:
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [59] /zzsmartbook Universal Engine")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("info")
    sub.add_parser("techniques")
    p_sc = sub.add_parser("scaffold")
    p_sc.add_argument("--dir", required=True)
    p_au = sub.add_parser("audit-images")
    p_au.add_argument("--dir", required=True)
    sub.add_parser("verify")

    args = ap.parse_args()
    if args.cmd == "techniques":
        cmd_techniques(args)
    elif args.cmd == "scaffold":
        cmd_scaffold(args)
    elif args.cmd == "audit-images":
        cmd_audit_images(args)
    elif args.cmd == "verify":
        cmd_verify(args)
    else:
        cmd_info(args)


if __name__ == "__main__":
    main()
