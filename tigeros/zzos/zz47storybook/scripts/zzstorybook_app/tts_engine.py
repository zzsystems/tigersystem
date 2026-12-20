#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zzstorybook Multilingual Read-Aloud TTS Engine ($0 Permissive SOTA + Offline Native Fallback).
- Tier 1: Modal (/zz32modal) CosyVoice 2 (Apache-2.0) / Kokoro-82M (Apache-2.0) / F5-TTS (MIT)
- Tier 2: Local Piper TTS (MIT) if installed
- Tier 3: 100% Offline OS Native SAPI (ko-KR Microsoft Heami / en-US Microsoft Zira) -> WAV
  + Real measured audio duration + sentence-level karaoke highlight cues!
Zero commercial TTS API keys required ($0.00).
License: MIT
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import wave
from pathlib import Path
from typing import Any
from urllib import request as urllib_request

import numpy as np

from .schemas import StoryPage


def split_sentences(text: str) -> list[str]:
    """Split Korean/English prose into clean karaoke read-along segments."""
    text = text.strip()
    if not text:
        return []
    parts = re.split(r"(?<=[.!?。])\s+", text)
    cleaned = [p.strip() for p in parts if p.strip()]
    return cleaned if cleaned else [text]


def build_karaoke_cues(text: str, total_duration: float) -> list[dict[str, Any]]:
    """Compute proportional sentence-level sync cues aligned to exact measured WAV duration."""
    sents = split_sentences(text)
    if not sents:
        return []
    weights = [max(4, len(s)) for s in sents]
    total_w = float(sum(weights))
    cues: list[dict[str, Any]] = []
    cursor = 0.0
    for idx, (s, w) in enumerate(zip(sents, weights)):
        dur = total_duration * (w / total_w)
        end = total_duration if idx == len(sents) - 1 else round(cursor + dur, 3)
        cues.append({
            "index": idx,
            "text": s,
            "start": round(cursor, 3),
            "end": round(end, 3),
        })
        cursor = end
    return cues


def measure_wav_duration(wav_path: Path) -> float:
    with wave.open(str(wav_path), "rb") as wf:
        frames = wf.getnframes()
        rate = wf.getframerate()
        return round(frames / float(rate), 3) if rate > 0 else 0.0


def _try_modal_tts(text: str, lang: str, out_wav: Path) -> str | None:
    """Tier 1: Call Modal (/zz32modal) CosyVoice 2 / Kokoro-82M endpoint if configured."""
    modal_tts_url = os.environ.get("ZZSB_MODAL_TTS_URL", "").strip()
    if not modal_tts_url:
        return None
    endpoint = modal_tts_url.rstrip("/") + "/tts/synthesize"
    payload = json.dumps({"text": text, "lang": lang}).encode("utf-8")
    try:
        req = urllib_request.Request(endpoint, data=payload, headers={"Content-Type": "application/json"}, method="POST")
        with urllib_request.urlopen(req, timeout=30.0) as resp:
            out_wav.write_bytes(resp.read())
            if out_wav.stat().st_size > 100:
                return "modal_cosyvoice2"
    except Exception:
        return None
    return None


def _try_piper_tts(text: str, lang: str, out_wav: Path) -> str | None:
    """Tier 2: Call local Piper TTS (MIT) CLI if installed with a model."""
    piper_bin = shutil.which("piper")
    model_env = "ZZSB_PIPER_KO_MODEL" if lang == "ko" else "ZZSB_PIPER_EN_MODEL"
    model_path = os.environ.get(model_env, "").strip()
    if not piper_bin or not model_path or not Path(model_path).is_file():
        return None
    try:
        proc = subprocess.run(
            [piper_bin, "--model", model_path, "--output_file", str(out_wav)],
            input=text.encode("utf-8"),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=25,
            check=False,
        )
        if proc.returncode == 0 and out_wav.is_file() and out_wav.stat().st_size > 200:
            return "piper_local"
    except Exception:
        return None
    return None


def _synthesize_windows_sapi_batch(jobs: list[tuple[str, str, Path]]) -> bool:
    """
    Tier 3: Synthesize multiple WAV narration files in a SINGLE fast PowerShell SAPI invocation.
    Uses installed OS voices: ko-KR (Microsoft Heami) & en-US (Microsoft Zira). 100% offline, $0.
    """
    if not jobs or os.name != "nt":
        return False

    manifest = [{"text": t, "lang": lang, "out": str(p.resolve())} for t, lang, p in jobs]
    manifest_path = jobs[0][2].parent / "_sapi_batch_manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")

    ps_script = r"""
param([string]$ManifestPath)
Add-Type -AssemblyName System.Speech
$jobs = Get-Content -LiteralPath $ManifestPath -Encoding UTF8 | ConvertFrom-Json
$synth = New-Object System.Speech.Synthesis.SpeechSynthesizer
$voices = $synth.GetInstalledVoices() | ForEach-Object { $_.VoiceInfo }
$koVoice = ($voices | Where-Object { $_.Culture.Name -like 'ko*' } | Select-Object -First 1).Name
$enVoice = ($voices | Where-Object { $_.Culture.Name -like 'en*' } | Select-Object -First 1).Name
foreach ($job in $jobs) {
    if ($job.lang -eq 'ko' -and $koVoice) {
        $synth.SelectVoice($koVoice)
        $synth.Rate = 0
    } elseif ($job.lang -eq 'en' -and $enVoice) {
        $synth.SelectVoice($enVoice)
        $synth.Rate = -1
    }
    $synth.SetOutputToWaveFile($job.out)
    $synth.Speak($job.text)
    $synth.SetOutputToNull()
}
$synth.Dispose()
"""
    script_path = jobs[0][2].parent / "_sapi_synth.ps1"
    script_path.write_text(ps_script, encoding="utf-8")
    try:
        proc = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(script_path), str(manifest_path)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=90,
            check=False,
        )
        ok = proc.returncode == 0 and all(p.is_file() and p.stat().st_size > 500 for _, _, p in jobs)
        return ok
    finally:
        for tmp in (manifest_path, script_path):
            try:
                tmp.unlink(missing_ok=True)
            except Exception:
                pass


def _write_chime_fallback_wav(out_wav: Path, duration_sec: float = 2.0) -> None:
    """Pure Python/NumPy pleasant harmonic chime fallback if running on a headless Linux box without SAPI/Piper."""
    sr = 22050
    t = np.linspace(0, duration_sec, int(sr * duration_sec), endpoint=False)
    env = np.exp(-1.6 * t) * np.minimum(1.0, t * 15.0)
    sig = 0.25 * env * (np.sin(2 * np.pi * 440 * t) + 0.5 * np.sin(2 * np.pi * 659.25 * t))
    pcm = (np.clip(sig, -1.0, 1.0) * 32767).astype(np.int16)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def synthesize_pages_audio(
    pages: list[StoryPage],
    out_dir: Path,
    language_mode: str = "bilingual",
) -> str:
    """
    Generate WAV narration + sentence-level karaoke sync cues for all provided pages.
    Returns the primary TTS backend name used.
    """
    audio_dir = out_dir / "assets" / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)

    langs = ["ko", "en"] if language_mode == "bilingual" else [language_mode if language_mode in ("ko", "en") else "ko"]
    sapi_queue: list[tuple[StoryPage, str, str, Path]] = []
    used_backend = "sapi_local"

    for p in pages:
        stem = "cover" if p.page_number == 0 else f"page_{p.page_number:02d}"
        for lang in langs:
            # Speak ONLY body prose (never repeat the chapter heading inside body karaoke cues!)
            narration = p.text_ko if lang == "ko" else p.text_en
            out_wav = audio_dir / f"{stem}_{lang}_r{p.revision}.wav"

            b1 = _try_modal_tts(narration, lang, out_wav)
            if b1:
                used_backend = b1
                dur = measure_wav_duration(out_wav)
                _assign_audio_meta(p, lang, out_wav.name, narration, dur)
                continue

            b2 = _try_piper_tts(narration, lang, out_wav)
            if b2:
                used_backend = b2
                dur = measure_wav_duration(out_wav)
                _assign_audio_meta(p, lang, out_wav.name, narration, dur)
                continue

            sapi_queue.append((p, lang, narration, out_wav))

    if sapi_queue:
        ok = _synthesize_windows_sapi_batch([(n, l, path) for _, l, n, path in sapi_queue])
        if ok:
            used_backend = "sapi_local"
        else:
            used_backend = "tone_fallback"
            for _, _, _, path in sapi_queue:
                if not path.is_file() or path.stat().st_size < 500:
                    _write_chime_fallback_wav(path, duration_sec=2.5)

        for p, lang, narration, path in sapi_queue:
            dur = measure_wav_duration(path)
            _assign_audio_meta(p, lang, path.name, narration, dur)

    return used_backend


def _assign_audio_meta(page: StoryPage, lang: str, filename: str, narration_text: str, duration: float) -> None:
    rel = f"assets/audio/{filename}"
    cues = build_karaoke_cues(narration_text, duration)
    if lang == "ko":
        page.audio_ko_rel = rel
        page.audio_ko_duration = duration
        page.cues_ko = cues
    else:
        page.audio_en_rel = rel
        page.audio_en_duration = duration
        page.cues_en = cues
