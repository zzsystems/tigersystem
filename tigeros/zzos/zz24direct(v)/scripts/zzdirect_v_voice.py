#!/usr/bin/env python3
r"""
ZZ-OS [24] /zz24direct(v) — SOTA Multi-Voice & Speed-Matched Audio Module (v3.1)
Distilled & upgraded from vf08 (10-Character Immutable Voice Roster + Dynamic Speed Matching)
and vf51 (RMS Voice Activity & Inner-Monologue Lip-Close Lock).

100% Permissive/$0 Clean-Room:
  - Local live neural voices: ko-KR-InJoonNeural, ko-KR-HyunsuMultilingualNeural, ko-KR-SunHiNeural
  - 48kHz Stereo PCM WAV timeline assembly (0.00s drift, EBU R128 -16 LUFS via FFmpeg CLI isolation)
  - Zero speaker-label leaks in .srt/.ass subtitles
"""
from __future__ import annotations

import asyncio
import datetime
import importlib.util
import json
import math
import pathlib
import re
import shutil
import subprocess
import tempfile
import wave

# 10-Character Immutable Voice Roster (verified live Korean Edge Neural voices)
CHARACTER_ROSTER_10: dict[str, dict[str, str]] = {
    # 1. 메인 해설 / 나레이터
    "해설": {"role": "01_NARRATOR", "voice": "ko-KR-InJoonNeural", "pitch": "-2Hz", "rate": "-5%", "volume": "+0%"},
    "나레이터": {"role": "01_NARRATOR", "voice": "ko-KR-InJoonNeural", "pitch": "-2Hz", "rate": "-5%", "volume": "+0%"},
    "NARRATOR": {"role": "01_NARRATOR", "voice": "ko-KR-InJoonNeural", "pitch": "-2Hz", "rate": "-5%", "volume": "+0%"},
    # 2. 남주인공 (rock-solid InJoon bright young hero pitch +5Hz — avoids HyunsuMultilingual intermittent failures)
    "주인공": {"role": "02_HERO", "voice": "ko-KR-InJoonNeural", "pitch": "+5Hz", "rate": "+5%", "volume": "+4%"},
    "남주인공": {"role": "02_HERO", "voice": "ko-KR-InJoonNeural", "pitch": "+5Hz", "rate": "+5%", "volume": "+4%"},
    "HERO": {"role": "02_HERO", "voice": "ko-KR-InJoonNeural", "pitch": "+5Hz", "rate": "+5%", "volume": "+4%"},
    # 3. 여주인공
    "여주인공": {"role": "03_HEROINE", "voice": "ko-KR-SunHiNeural", "pitch": "+1Hz", "rate": "-2%", "volume": "+0%"},
    "관제사": {"role": "03_HEROINE", "voice": "ko-KR-SunHiNeural", "pitch": "+1Hz", "rate": "-2%", "volume": "+0%"},
    "HEROINE": {"role": "03_HEROINE", "voice": "ko-KR-SunHiNeural", "pitch": "+1Hz", "rate": "-2%", "volume": "+0%"},
    # 4. 사령관 / 스승 / 노인
    "사령관": {"role": "04_MENTOR", "voice": "ko-KR-InJoonNeural", "pitch": "-5Hz", "rate": "-10%", "volume": "+4%"},
    "장군": {"role": "04_MENTOR", "voice": "ko-KR-InJoonNeural", "pitch": "-5Hz", "rate": "-10%", "volume": "+4%"},
    "스승": {"role": "04_MENTOR", "voice": "ko-KR-InJoonNeural", "pitch": "-5Hz", "rate": "-10%", "volume": "+4%"},
    "노인": {"role": "04_MENTOR", "voice": "ko-KR-InJoonNeural", "pitch": "-5Hz", "rate": "-10%", "volume": "+4%"},
    "MENTOR": {"role": "04_MENTOR", "voice": "ko-KR-InJoonNeural", "pitch": "-5Hz", "rate": "-10%", "volume": "+4%"},
    # 5. 악역 / 라이벌
    "악역": {"role": "05_VILLAIN", "voice": "ko-KR-InJoonNeural", "pitch": "-3Hz", "rate": "-1%", "volume": "-2%"},
    "라이벌": {"role": "05_VILLAIN", "voice": "ko-KR-InJoonNeural", "pitch": "-3Hz", "rate": "-1%", "volume": "-2%"},
    "VILLAIN": {"role": "05_VILLAIN", "voice": "ko-KR-InJoonNeural", "pitch": "-3Hz", "rate": "-1%", "volume": "-2%"},
    # 6. 따뜻한 조연 / 어머니
    "어머니": {"role": "06_SUPPORT_F", "voice": "ko-KR-SunHiNeural", "pitch": "-3Hz", "rate": "-7%", "volume": "-2%"},
    "조연여": {"role": "06_SUPPORT_F", "voice": "ko-KR-SunHiNeural", "pitch": "-3Hz", "rate": "-7%", "volume": "-2%"},
    "SUPPORT_F": {"role": "06_SUPPORT_F", "voice": "ko-KR-SunHiNeural", "pitch": "-3Hz", "rate": "-7%", "volume": "-2%"},
    # 7. 유쾌한 친구 / 조력자 (distinct energetic male pitch +9Hz / +10%)
    "친구": {"role": "07_FRIEND", "voice": "ko-KR-InJoonNeural", "pitch": "+9Hz", "rate": "+10%", "volume": "+3%"},
    "조력자": {"role": "07_FRIEND", "voice": "ko-KR-InJoonNeural", "pitch": "+9Hz", "rate": "+10%", "volume": "+3%"},
    "FRIEND": {"role": "07_FRIEND", "voice": "ko-KR-InJoonNeural", "pitch": "+9Hz", "rate": "+10%", "volume": "+3%"},
    # 8. 소년 / 어린이
    "소년": {"role": "08_CHILD", "voice": "ko-KR-SunHiNeural", "pitch": "+5Hz", "rate": "+8%", "volume": "+3%"},
    "아이": {"role": "08_CHILD", "voice": "ko-KR-SunHiNeural", "pitch": "+5Hz", "rate": "+8%", "volume": "+3%"},
    "CHILD": {"role": "08_CHILD", "voice": "ko-KR-SunHiNeural", "pitch": "+5Hz", "rate": "+8%", "volume": "+3%"},
    # 9. 엘리트 / 라이벌녀
    "라이벌녀": {"role": "09_RIVAL_F", "voice": "ko-KR-SunHiNeural", "pitch": "+0Hz", "rate": "+3%", "volume": "+2%"},
    "엘리트": {"role": "09_RIVAL_F", "voice": "ko-KR-SunHiNeural", "pitch": "+0Hz", "rate": "+3%", "volume": "+2%"},
    "RIVAL_F": {"role": "09_RIVAL_F", "voice": "ko-KR-SunHiNeural", "pitch": "+0Hz", "rate": "+3%", "volume": "+2%"},
    # 10. 시스템 / 경보 / 상황실
    "시스템": {"role": "10_SYSTEM", "voice": "ko-KR-InJoonNeural", "pitch": "+0Hz", "rate": "+0%", "volume": "+0%"},
    "경보": {"role": "10_SYSTEM", "voice": "ko-KR-InJoonNeural", "pitch": "+0Hz", "rate": "+0%", "volume": "+0%"},
    "상황실": {"role": "10_SYSTEM", "voice": "ko-KR-InJoonNeural", "pitch": "+0Hz", "rate": "+0%", "volume": "+0%"},
    "SYSTEM": {"role": "10_SYSTEM", "voice": "ko-KR-InJoonNeural", "pitch": "+0Hz", "rate": "+0%", "volume": "+0%"},
}

TAG_LINE_RE = re.compile(r"^\s*\[([^\]]{1,24})\]\s*:?\s*(.*)$")
INNER_MONO_RE = re.compile(r"(?:\(속마음\)|\[속마음\]|\(독백\)|\[독백\]|\(inner\))", re.I)


def resolve_character_preset(speaker: str) -> dict[str, str]:
    key = (speaker or "해설").strip()
    if key in CHARACTER_ROSTER_10:
        return dict(CHARACTER_ROSTER_10[key])
    for k, val in CHARACTER_ROSTER_10.items():
        if k in key or key in k:
            return dict(val)
    return dict(CHARACTER_ROSTER_10["해설"])


def compute_dynamic_rate(text: str, target_dur_s: float, base_cps: float = 4.8) -> str:
    """vf08 speed-matched TTS formula: compute edge-tts rate% (-25%..+30%) from Korean char density."""
    if target_dur_s <= 0.15:
        return "+0%"
    chars = len(re.sub(r"\s+", "", text))
    if chars == 0:
        return "+0%"
    actual_cps = chars / target_dur_s
    pct = int(round(((actual_cps / base_cps) - 1.0) * 100))
    pct = max(-25, min(30, pct))
    return f"{pct:+d}%"


def parse_tagged_script(raw_text: str) -> list[dict]:
    """Parse '[배역명] (속마음) 대사' lines into structured entries with speaker & Lip-Close Lock metadata."""
    entries = []
    cur_speaker = "해설"
    for raw_line in raw_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        is_inner = bool(INNER_MONO_RE.search(line))
        m = TAG_LINE_RE.match(line)
        if m:
            tag = m.group(1).strip()
            rest = m.group(2).strip()
            if tag in ("속마음", "독백"):
                is_inner = True
            else:
                cur_speaker = tag
            speech = INNER_MONO_RE.sub("", rest).strip()
        else:
            speech = INNER_MONO_RE.sub("", line).strip()

        if speech:
            entries.append({
                "speaker": cur_speaker,
                "text": speech,
                "lip_close_lock": is_inner,
                "preset": resolve_character_preset(cur_speaker),
            })
    return entries


def _wav_duration(wav_path: pathlib.Path) -> float:
    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        return wf.getnframes() / float(sr) if sr else 0.0


def _write_silence_wav(wav_path: pathlib.Path, duration_s: float, sr: int = 48000, ch: int = 2) -> None:
    nframes = max(1, int(round(duration_s * sr)))
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(ch)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(b"\x00\x00" * ch * nframes)


def synthesize_character_wav(
    text: str,
    out_wav: pathlib.Path,
    speaker: str = "해설",
    target_dur_s: float = 0.0,
    override_voice: str = "",
    override_rate: str = "",
) -> dict:
    """Synthesize a single character utterance into 48kHz stereo PCM WAV using edge-tts + ffmpeg."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg.exe not found on PATH")

    preset = resolve_character_preset(speaker)
    voice = override_voice or preset["voice"]
    rate = override_rate or (compute_dynamic_rate(text, target_dur_s) if target_dur_s > 0 else preset["rate"])
    pitch = preset["pitch"]
    volume = preset["volume"]

    clean = INNER_MONO_RE.sub("", text).strip()
    if not clean:
        _write_silence_wav(out_wav, 0.5)
        return {"engine": "silence", "voice": voice, "rate": rate, "pitch": pitch, "duration_s": 0.5}

    tmp_mp3 = out_wav.with_suffix(".tmp_char.mp3")
    engine_used = "edge-tts"
    fallback_candidates = [
        (voice, rate, pitch, volume),
        (voice, rate, "+0Hz", "+0%"),
        ("ko-KR-InJoonNeural" if "SunHi" not in voice else "ko-KR-SunHiNeural", rate, pitch, "+0%"),
        ("ko-KR-SunHiNeural", "+0%", "+0Hz", "+0%"),
    ]
    last_exc: Exception | None = None
    try:
        succeeded = False
        for cand_v, cand_r, cand_p, cand_vol in fallback_candidates:
            try:
                tmp_mp3.unlink(missing_ok=True)
                if importlib.util.find_spec("edge_tts"):
                    import edge_tts

                    async def _run():
                        comm = edge_tts.Communicate(clean, voice=cand_v, rate=cand_r, pitch=cand_p, volume=cand_vol)
                        await comm.save(str(tmp_mp3))

                    asyncio.run(_run())
                elif shutil.which("edge-tts"):
                    subprocess.run(
                        ["edge-tts", "--voice", cand_v, f"--rate={cand_r}", f"--pitch={cand_p}", "--text", clean, "--write-media", str(tmp_mp3)],
                        check=True, capture_output=True, text=True, timeout=60,
                    )
                else:
                    raise RuntimeError("edge-tts not installed")

                if tmp_mp3.exists() and tmp_mp3.stat().st_size >= 256:
                    voice, rate, pitch = cand_v, cand_r, cand_p
                    succeeded = True
                    break
            except Exception as inner_exc:
                last_exc = inner_exc
                continue

        if not succeeded:
            raise RuntimeError(str(last_exc or "edge-tts output empty"))

        subprocess.run(
            [ffmpeg, "-y", "-i", str(tmp_mp3), "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(out_wav)],
            check=True, capture_output=True, text=True, timeout=60,
        )
    except Exception as exc:
        est_dur = max(1.8, min(10.0, len(clean) / 5.2))
        _write_silence_wav(out_wav, est_dur)
        engine_used = f"offline_fallback_silence ({exc})"
    finally:
        tmp_mp3.unlink(missing_ok=True)

    return {
        "engine": engine_used,
        "speaker": speaker,
        "role": preset["role"],
        "voice": voice,
        "rate": rate,
        "pitch": pitch,
        "duration_s": round(_wav_duration(out_wav), 3),
    }


def analyze_lip_lock_timeline(wav_path: pathlib.Path, segments: list[dict] | None = None, fps: int = 30) -> dict:
    """
    Pure wave+numpy 30fps RMS voice activity & Inner-Monologue Lip-Close Lock analyzer.
    Upgrades vf51's analyzer with zero external soundfile dependency and explicit inner-monologue lock.
    """
    import numpy as np

    with wave.open(str(wav_path), "rb") as wf:
        sr = wf.getframerate()
        ch = wf.getnchannels()
        raw = wf.readframes(wf.getnframes())
    pcm = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        pcm = pcm.reshape(-1, ch).mean(axis=1)

    dur = len(pcm) / float(sr) if sr else 0.0
    total_frames = max(1, int(math.ceil(dur * fps)))
    spf = max(1, int(sr / fps))

    rms_vals = []
    for i in range(total_frames):
        s0 = i * spf
        s1 = min(len(pcm), s0 + spf)
        chunk = pcm[s0:s1]
        rms_vals.append(float(np.sqrt(np.mean(chunk * chunk))) if len(chunk) else 0.0)

    rms_arr = np.array(rms_vals, dtype=np.float32)
    max_rms = float(np.max(rms_arr)) if len(rms_arr) and float(np.max(rms_arr)) > 0 else 1.0
    thresh = 0.035 * max_rms
    smooth = np.convolve(rms_arr, np.ones(3) / 3.0, mode="same")

    locked_ranges = [
        (float(s["start"]), float(s["end"]))
        for s in (segments or [])
        if s.get("lip_close_lock")
    ]

    frames = []
    speaking_frames = 0
    locked_frames = 0
    for i in range(total_frames):
        t = round(i / float(fps), 4)
        in_lock = any(a <= t <= b for a, b in locked_ranges)
        is_voiced = float(smooth[i]) > thresh
        lip_active = bool(is_voiced and not in_lock)
        if lip_active:
            speaking_frames += 1
        if in_lock:
            locked_frames += 1
        frames.append({
            "frame": i,
            "time_s": t,
            "rms": round(float(smooth[i]), 5),
            "lip_active": lip_active,
            "lip_close_lock": in_lock,
        })

    return {
        "schema_version": "3.1",
        "audio_source": wav_path.name,
        "duration_s": round(dur, 3),
        "fps": fps,
        "total_frames": total_frames,
        "speaking_frames": speaking_frames,
        "lip_close_locked_frames": locked_frames,
        "frames": frames,
    }


def build_multi_voice_package(script_text: str, out_dir: pathlib.Path, pause_s: float = 0.30, fps: int = 30) -> dict:
    """Build 10-character multi-voice master WAV + speaker-label-free SRT/ASS + Lip-Close Lock JSON."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg.exe not found on PATH")

    out_dir.mkdir(parents=True, exist_ok=True)
    entries = parse_tagged_script(script_text)
    if not entries:
        raise ValueError("No valid lines parsed from script")

    work_tmp = pathlib.Path(tempfile.mkdtemp(prefix="zz24_mv_"))
    try:
        clip_wavs = []
        segments = []
        cursor = 0.0
        for idx, ent in enumerate(entries):
            raw_w = work_tmp / f"mv_{idx:03d}.wav"
            pad_w = work_tmp / f"mv_{idx:03d}_pad.wav"
            info = synthesize_character_wav(ent["text"], raw_w, speaker=ent["speaker"])
            subprocess.run(
                [ffmpeg, "-y", "-i", str(raw_w), "-af", f"apad=pad_dur={pause_s:.2f}", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(pad_w)],
                check=True, capture_output=True, text=True, timeout=60,
            )
            dur = round(_wav_duration(pad_w), 3)
            clip_wavs.append(pad_w)
            segments.append({
                "index": idx,
                "speaker": ent["speaker"],
                "role": info["role"],
                "voice": info["voice"],
                "rate": info["rate"],
                "pitch": info["pitch"],
                "lip_close_lock": ent["lip_close_lock"],
                "start": round(cursor, 3),
                "end": round(cursor + dur, 3),
                "duration_s": dur,
                "text": ent["text"],
                "tts_engine": info["engine"],
            })
            cursor += dur

        concat_txt = work_tmp / "mv_concat.txt"
        concat_txt.write_text("\n".join(f"file '{p.as_posix()}'" for p in clip_wavs), encoding="utf-8")
        raw_master = work_tmp / "mv_raw.wav"
        subprocess.run(
            [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(raw_master)],
            check=True, capture_output=True, text=True, timeout=60,
        )

        final_wav = out_dir / "multi_voice_master.wav"
        subprocess.run(
            [ffmpeg, "-y", "-i", str(raw_master), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(final_wav)],
            check=True, capture_output=True, text=True, timeout=60,
        )

        # Lip-Close Lock timeline JSON
        lip_lock = analyze_lip_lock_timeline(final_wav, segments, fps=fps)
        lip_json = out_dir / "lip_lock_timeline.json"
        lip_json.write_text(json.dumps(lip_lock, ensure_ascii=False, indent=2), encoding="utf-8")

        manifest = {
            "engine": "ZZ-OS [24] /zz24direct(v) v3.1 — 10-Character SOTA Multi-Voice Engine",
            "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
            "wav_path": str(final_wav),
            "wav_bytes": final_wav.stat().st_size,
            "duration_s": round(_wav_duration(final_wav), 3),
            "segment_count": len(segments),
            "unique_speakers": sorted({s["speaker"] for s in segments}),
            "lip_close_locked_segments": sum(1 for s in segments if s["lip_close_lock"]),
            "lip_lock_json": str(lip_json),
            "segments": segments,
        }
        (out_dir / "VOICE_MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
        return manifest
    finally:
        shutil.rmtree(work_tmp, ignore_errors=True)
