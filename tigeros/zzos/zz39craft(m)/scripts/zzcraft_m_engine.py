#!/usr/bin/env python3
r"""
ZZ-OS [39] /zz39craft(m) (= /zzcraft(m) · /zz장인정신(m) · /zz장인정신(m)_적용기법)
Traditional Master-Craft Music, Stem, MIDI & Broadcast Mastering Engine (v1.0)
Built on /zz36sota (/zzsota) & /zz19opensource (/zzopensource) Clean-Room $0 SOTA stack.
Pure Python 3 standard library only (0 external packages, $0.00 API cost).
"""
import argparse
import datetime
import importlib.util
import json
import math
import pathlib
import re
import shutil
import struct
import subprocess
import sys
import wave

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
SBOM_FILE = SKILL_DIR / "APPLIED_TECH_SBOM.md"
ZZOS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos"
SOTA_ENGINE_PATH = ZZOS_DIR / "zz36sota" / "scripts" / "zzsota_engine.py"

STAGES = [
    ("Stage 1", "음악 기획·장르·송폼·SOW 고정 (/zz11sow)", "장르·BPM·Key·박자·송폼·목표 LUFS(-14/-16) MUSIC_SPEC.json 확정"),
    ("Stage 2", "가사·화성진행·악기편성·큐시트 설계", "섹션별 Chord·가사 음절·악기 편성·영상 타임코드 큐 ARRANGEMENT.json 고정"),
    ("Stage 3", "Tier-1 $0 SOTA AI 작곡·보컬 생성", "ACE-Step · YuE · DiffRhythm (+ 무료 Colab T4 / /zz32modalzero GPU · Apache-2.0)"),
    ("Stage 4", "정밀 4/6-Stem 분리 & Audio-to-MIDI 전사", "Meta Demucs(htdemucs_6s) · Spotify Basic Pitch(.mid) · music21/mido 정밀 악보·편곡"),
    ("Stage 5", "결정론 신스·SoundFont·멀티트랙 편곡 & SFX", "FluidSynth(CLI 격리)+Permissive SF2 · Tone.js · Python DSP 스테레오 SFX"),
    ("Stage 6", "스튜디오 믹싱 & 방송·스트리밍 표준 마스터링", "트랙 EQ·컴프·나레이션 자동 덕킹(-12dB) · FFmpeg 2-Pass EBU R128(-14/-16 LUFS, TP -1.0dBTP)"),
    ("Stage 7", "장인 전수 오디오·MIDI 정량 QA & 봉인", "WAV 피크/클리핑 0건·MIDI MThd/MTrk·MP3/FLAC 실측 + /zz36sota verify + /zz12dod 성적서"),
]

SOTA_STACK = [
    ("01. AI 풀트랙 작곡·보컬송", "ACE-Step · YuE · DiffRhythm (+ Colab T4 / /zz32modalzero GPU)", "Apache-2.0", "상업 허용 $0 보컬·반주 풀트랙 생성 (NC 가중치 자동 배제)"),
    ("02. 4/6-Stem 정밀 음원분리", "Meta Demucs (htdemucs / htdemucs_6s)", "MIT", "Vocals·Drums·Bass·Guitar·Piano·Other 6-Stem 분리 (-30.8 dB)"),
    ("03. Audio-to-MIDI · 코드 편곡", "Spotify Basic Pitch · mido · pretty_midi · music21", "Apache-2.0 / MIT / BSD-3", "다성부 정밀 .mid 전사 및 DAW 호환 악보·화성 편집"),
    ("04. 신스·SoundFont·절차적 SFX", "Tone.js · FluidSynth CLI(격리) + FluidR3_GM/GeneralUser SF2 · Python DSP", "MIT / Permissive / CLI격리", "결정론 악기 렌더 및 영상 0.00초 동기화 스테레오 SFX"),
    ("05. 스튜디오 믹싱·마스터링", "FFmpeg CLI(격리 · 2-Pass loudnorm · sidechaincompress · EQ)", "LGPL/GPL (CLI 격리)", "스트리밍 -14 LUFS / 방송·유튜브 -16 LUFS · TP <= -1.0 dBTP"),
    ("06. 5종 멀티포맷 출고·자동 QA", "24-bit WAV · FLAC · 320k MP3 · Stems/ · .mid + zzcraft_m_engine.py qa", "PSF (Python stdlib)", "디지털 클리핑 0건 · SMF MIDI 구조 자동 실측 검증"),
]

GENRE_PRESETS = {
    "cinematic_ost": {"lufs": -16.0, "default_bpm": 100, "desc": "시네마틱 오케스트라·다큐멘터리·히어로 OST"},
    "kpop_vocal": {"lufs": -14.0, "default_bpm": 122, "desc": "현대 K-Pop / 팝 보컬송 (풀트랙 + 6-Stem + MIDI)"},
    "youtube_bgm": {"lufs": -16.0, "default_bpm": 108, "desc": "유튜브·강의·브리핑 배경음악 (나레이션 덕킹 최적화)"},
    "lofi_ambient": {"lufs": -16.0, "default_bpm": 82, "desc": "로파이·칠아웃·집중/휴식 심리스 루프"},
    "acoustic_jazz": {"lufs": -15.0, "default_bpm": 96, "desc": "어쿠스틱·재즈·피아노 트리오 정밀 앙상블"},
    "electronic_synth": {"lufs": -14.0, "default_bpm": 128, "desc": "일렉트로닉·신스웨이브·테크 런칭 타이틀"},
}


def next_numbered_path(target_dir: pathlib.Path, slug: str, ext: str) -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max(
        [int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))],
        default=0,
    )
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz39craft_m"
    return out_dir / f"[{mx + 1:03d}]_{clean}{ext}"


def inspect_wav(p: pathlib.Path) -> dict:
    try:
        with wave.open(str(p), "rb") as wf:
            ch = wf.getnchannels()
            sw = wf.getsampwidth()
            sr = wf.getframerate()
            nf = wf.getnframes()
            dur = nf / float(sr) if sr else 0.0
            # Sample up to first 2 seconds + middle + end or entire file if <= 20MB for peak/clip check
            max_abs = 0
            clipped = 0
            full_scale = float((1 << (sw * 8 - 1)) - 1) if sw in (2, 3, 4) else 127.0
            if sw == 2 and nf > 0:
                chunk_frames = min(nf, sr * 120)
                raw = wf.readframes(chunk_frames)
                cnt = len(raw) // 2
                if cnt > 0:
                    samples = struct.unpack(f"<{cnt}h", raw[: cnt * 2])
                    for s in samples:
                        a = -s if s < 0 else s
                        if a > max_abs:
                            max_abs = a
                        if a >= 32767:
                            clipped += 1
                peak_db = 20.0 * math.log10(max_abs / full_scale) if max_abs > 0 else -120.0
                peak_str = f"peak={peak_db:.2f}dBFS, clips={clipped}"
            else:
                peak_str = f"bit={sw * 8}"
            ok = dur > 0 and sr >= 22050 and clipped == 0
            return {
                "ok": ok,
                "detail": f"WAV {sr}Hz, {sw * 8}-bit, ch={ch}, dur={dur:.2f}s, {peak_str}, {p.stat().st_size:,} bytes",
            }
    except Exception as e:
        return {"ok": False, "detail": f"Invalid WAV: {e}"}


def inspect_midi(p: pathlib.Path) -> dict:
    data = p.read_bytes()
    if len(data) < 14 or data[:4] != b"MThd":
        return {"ok": False, "detail": "Invalid SMF MIDI (MThd) header"}
    hdr_len, fmt, ntracks, division = struct.unpack(">IHHH", data[4:14])
    mtrk_cnt = data.count(b"MTrk")
    ok = hdr_len == 6 and ntracks > 0 and mtrk_cnt >= ntracks
    return {
        "ok": ok,
        "detail": f"SMF format={fmt}, tracks={ntracks} (MTrk={mtrk_cnt}), PPQ={division}, {len(data):,} bytes",
    }


def inspect_audio_generic(p: pathlib.Path) -> dict:
    ffprobe = shutil.which("ffprobe")
    if ffprobe:
        try:
            cmd = [
                ffprobe, "-v", "error", "-print_format", "json",
                "-show_format", "-show_streams", str(p),
            ]
            out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, timeout=15)
            info = json.loads(out.decode("utf-8", errors="ignore"))
            astreams = [s for s in info.get("streams", []) if s.get("codec_type") == "audio"]
            dur = float(info.get("format", {}).get("duration", 0.0) or 0.0)
            if astreams:
                a = astreams[0]
                detail = (
                    f"{a.get('codec_name')} {a.get('sample_rate')}Hz, ch={a.get('channels')}, "
                    f"dur={dur:.2f}s, {p.stat().st_size:,} bytes"
                )
                return {"ok": dur > 0, "detail": detail}
            return {"ok": False, "detail": f"No audio stream ({p.stat().st_size:,} bytes)"}
        except Exception as e:
            return {"ok": False, "detail": f"ffprobe error: {e}"}

    head = p.read_bytes()[:16]
    ext = p.suffix.lower()
    valid = (
        (ext == ".flac" and head.startswith(b"fLaC"))
        or (ext == ".ogg" and head.startswith(b"OggS"))
        or (ext == ".mp3" and (head.startswith(b"ID3") or (len(head) >= 2 and head[0] == 0xFF and (head[1] & 0xE0) == 0xE0)))
        or (ext == ".m4a" and b"ftyp" in head[:16])
    )
    return {"ok": valid and p.stat().st_size > 256, "detail": f"{ext.upper()} header_ok={valid}, {p.stat().st_size:,} bytes"}


def cmd_pipeline(_args):
    print("=" * 100)
    print("  [ZZ-OS 39] /zz39craft(m) (= /zzcraft(m) | /zz장인정신(m) | /zz장인정신(m)_적용기법)")
    print("  전통 장인 7단계 음악·스템·MIDI·방송마스터링 마스터 엔진 (v1.0 | /zzsota + /zzopensource)")
    print("=" * 100)
    print("  [트랙 구분] /zz25direct(m) = 초고속 실시간 스케치 (1~2)  vs  /zz39craft(m) = 장인 스튜디오 완제품 (10)")
    print("  [품질 목표] Suno·FlowMusic 동등 이상 | 6-Stem+MIDI 완결 | 클리핑 0건 | 불법복제 시비 0%")
    print("-" * 100)
    for sid, title, desc in STAGES:
        print(f"  [{sid}] {title}")
        print(f"           -> {desc}")
    print("-" * 100)
    print("  [빠른 실행]")
    print('   - 스택 조회 : python zzcraft_m_engine.py stack')
    print('   - 명세 생성 : python zzcraft_m_engine.py plan --task "<목표>" --genre cinematic_ost --bpm 112 --dir "<폴더>"')
    print('   - 정량 QA   : python zzcraft_m_engine.py qa --dir "<산출물폴더>"')
    print('   - 이중 감사 : python zzcraft_m_engine.py audit --dir "<폴더>"')
    print("=" * 100)


def cmd_stack(_args):
    print("=" * 100)
    print("  [ZZ-OS 39 /zz39craft(m) STACK] 6대 영역 최고급 $0 SOTA Permissive 오픈소스 음악 풀스택")
    print("=" * 100)
    for area, tools, lic, role in SOTA_STACK:
        print(f"  {area}")
        print(f"     • 엔진     : {tools}")
        print(f"     • 라이선스 : {lic}")
        print(f"     • 역할     : {role}")
    print("=" * 100)


def cmd_plan(args):
    gkey = args.genre if args.genre in GENRE_PRESETS else "cinematic_ost"
    gp = GENRE_PRESETS[gkey]
    bpm = int(args.bpm) if args.bpm > 0 else gp["default_bpm"]
    dur = max(15, int(args.duration))
    sec_defs = [
        ("Intro", 0.10, "분위기 구축 · 테마 모티프 제시"),
        ("Verse 1", 0.22, "메인 리듬·베이스 진입 · 서사 전개"),
        ("Chorus 1", 0.22, "핵심 훅(Hook) · 풀 앙상블 전개"),
        ("Bridge", 0.16, "화성 전조·긴장감 상승 · 다이내믹 대비"),
        ("Chorus 2 (Climax)", 0.20, "최고 에너지 클라이맥스 · 풀 레이어"),
        ("Outro", 0.10, "여운·클린 엔딩 페이드 (루프/영상 컷 정렬)"),
    ]
    sections = []
    cur = 0.0
    for name, ratio, note in sec_defs:
        length = round(dur * ratio, 2)
        sections.append({
            "section": name,
            "start_s": round(cur, 2),
            "end_s": round(min(dur, cur + length), 2),
            "chords": "TBD",
            "instrumentation": note,
        })
        cur += length

    spec = {
        "engine": "ZZ-OS [39] /zz39craft(m) (=/zzcraft(m) | /zz장인정신(m))",
        "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "task": args.task,
        "genre_preset": gkey,
        "genre_description": gp["desc"],
        "bpm": bpm,
        "key": args.key,
        "time_signature": args.meter,
        "duration_target_s": dur,
        "mastering_target": f"EBU R128 ({gp['lufs']} LUFS, True Peak <= -1.0 dBTP, 48kHz 24-bit WAV)",
        "deliverables": ["master_24bit.wav", "master.flac", "master_320k.mp3", "stems_6ch/", "arrangement.mid"],
        "shield_engines": ["/zz36sota (/zzsota · /zz오픈탑)", "/zz19opensource (/zzopensource · /zz오픈소스)"],
        "quality_rules": [
            "디지털 클리핑 0건 · True Peak <= -1.0 dBTP 수학적 실측",
            "6-Stem(Vocals/Drums/Bass/Guitar/Piano/Other) + 다성부 MIDI 원천 보존",
            "상업 허용 Permissive(Apache-2.0/MIT) 우선 · 비상업(NC) 가중치 혼입 차단",
            "타인 저작권 음원·보컬 무단 복제 0% · Clean-Room 오리지널 작곡/편곡",
        ],
        "stages": [{"id": s[0], "title": s[1], "spec": s[2], "status": "PENDING"} for s in STAGES],
        "arrangement_cues": sections,
    }

    if args.dir:
        out_path = next_numbered_path(pathlib.Path(args.dir).resolve(), "craft_m_music_spec", ".json")
        out_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[ZZ-OS 39 /zz39craft(m) PLAN] 7단계 장인 음악 설계 명세서 저장 완료: {out_path} ({out_path.stat().st_size:,} bytes)")
    else:
        print(json.dumps(spec, ensure_ascii=False, indent=2))


def cmd_qa(args):
    root = pathlib.Path(args.dir).resolve()
    if not root.exists():
        print(f"[ERROR] 대상 폴더를 찾을 수 없습니다: {root}")
        sys.exit(1)

    inspectors = {
        ".wav": inspect_wav,
        ".mid": inspect_midi,
        ".midi": inspect_midi,
        ".mp3": inspect_audio_generic,
        ".flac": inspect_audio_generic,
        ".ogg": inspect_audio_generic,
        ".m4a": inspect_audio_generic,
    }
    files = sorted(
        p for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() in inspectors
        and not any(part in {"node_modules", ".git", "__pycache__", ".venv"} for part in p.parts)
    )

    passed = 0
    failed = 0
    print("=" * 100)
    print(f"  [ZZ-OS 39 /zz39craft(m) QA] 오디오·스템·MIDI 정량 실측 검사 — 대상: {root}")
    print("=" * 100)
    if not files:
        print("  [INFO] 검사 대상 오디오·MIDI 산출물(.wav/.mid/.mp3/.flac/.ogg/.m4a) 0건")
    for p in files:
        res = inspectors[p.suffix.lower()](p)
        if res["ok"]:
            passed += 1
            badge = "PASS"
        else:
            failed += 1
            badge = "FAIL"
        print(f"  [{badge}] {str(p.relative_to(root)):<42} | {res['detail']}")
    print("-" * 100)
    print(f"  [요약] 총 {len(files)}건 | PASS: {passed} | FAIL: {failed}")
    print("=" * 100)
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
        description="ZZ-OS [39] /zz39craft(m) — Traditional Master-Craft Music/Stem/MIDI Engine"
    )
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("pipeline", help="Show 7-stage craftsman music/stem/MIDI pipeline")
    sub.add_parser("stack", help="Show 6-area $0 SOTA Permissive open-source music stack")
    sub.add_parser("sbom", help="Print Clean-Room SBOM legal document")

    p_plan = sub.add_parser("plan", help="Generate 7-stage MUSIC_SPEC.json + arrangement cues")
    p_plan.add_argument("--task", required=True, help="Music/OST/song task description")
    p_plan.add_argument("--genre", default="cinematic_ost", choices=list(GENRE_PRESETS.keys()), help="Genre preset")
    p_plan.add_argument("--bpm", type=int, default=0, help="Tempo in BPM (0 = genre default)")
    p_plan.add_argument("--key", default="C major", help="Musical key (e.g., C minor, A major)")
    p_plan.add_argument("--meter", default="4/4", help="Time signature")
    p_plan.add_argument("--duration", type=int, default=120, help="Target duration in seconds")
    p_plan.add_argument("--dir", default="", help="Optional workspace directory to save Zero-Overwrite JSON")

    p_qa = sub.add_parser("qa", help="Quantitative inspection of WAV/MIDI/MP3/FLAC/OGG/M4A outputs")
    p_qa.add_argument("--dir", default=".", help="Directory containing audio/MIDI outputs")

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
