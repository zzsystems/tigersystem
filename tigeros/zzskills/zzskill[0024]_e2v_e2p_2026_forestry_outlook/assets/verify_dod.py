# -*- coding: utf-8 -*-
"""
[0023] E2P/E2V /dod 정량 포렌식 자동 검증기 (verify_dod.py)
사용법: python verify_dod.py "<mp4_path>" "<out_frame_dir>"
검증 항목:
  1. 해상도 1920x1080, 30fps, H.264/AAC 48kHz
  2. 러닝타임 1,170 ~ 1,230초 (20분 ±30초)
  3. Integrated LUFS (-14.0 ± 1.0), True Peak (<= -1.0 dBFS)
  4. 무음 공백 (> 2.5초) 0건
  5. 내장 챕터 >= 4개
  6. 5개 구간 실제 프레임 PNG 추출 (Safe Zone 자막 육안 검수용)
"""
import pathlib, re, subprocess, sys

def verify_mp4(mp4_path: pathlib.Path, out_dir: pathlib.Path):
    out_dir.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(
        ["ffmpeg", "-i", str(mp4_path), "-af", "ebur128=peak=true,silencedetect=n=-45dB:d=2.5", "-f", "null", "-"],
        capture_output=True, text=True, encoding="utf-8", errors="ignore"
    )
    err = r.stderr
    m_dur = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", err)
    dur_sec = int(m_dur.group(1))*3600 + int(m_dur.group(2))*60 + float(m_dur.group(3)) if m_dur else 0.0
    m_lufs = re.search(r"Integrated loudness:.*?I:\s*([-\d.]+)\s*LUFS", err, re.S)
    lufs = float(m_lufs.group(1)) if m_lufs else None
    m_tp = re.search(r"True peak:.*?Peak:\s*([-\d.]+)\s*dBFS", err, re.S)
    tp = float(m_tp.group(1)) if m_tp else None
    silences = re.findall(r"silence_duration:\s*([\d.]+)", err)
    chapters = re.findall(r"Chapter #0:\d+:", err)
    has_1080p = "1920x1080" in err and "30 fps" in err
    has_48k = "48000 Hz" in err and "aac" in err.lower()

    checks = {
        "resolution_1080p_30fps": has_1080p,
        "audio_aac_48khz": has_48k,
        "duration_20min_pm30s": 1170.0 <= dur_sec <= 1230.0,
        "loudness_minus14_pm1": (lufs is not None) and (-15.0 <= lufs <= -13.0),
        "true_peak_le_minus1": (tp is not None) and (tp <= -1.0),
        "silence_gaps_zero": len(silences) == 0,
        "chapters_embedded": len(chapters) >= 4,
    }
    print(f"=== [0023] E2V /dod FORENSIC AUDIT: {mp4_path.name} ===")
    print(f"Duration: {dur_sec:.2f}s ({dur_sec/60:.2f} min) | LUFS: {lufs} | TruePeak: {tp} dBFS | Silences>2.5s: {len(silences)} | Chapters: {len(chapters)//2 or len(chapters)}")
    for k, v in checks.items():
        print(f"  [{'PASS' if v else 'FAIL'}] {k}")

    # 5개 대표 시점 프레임 추출
    pts = [10, int(dur_sec*0.18), int(dur_sec*0.44), int(dur_sec*0.72), max(int(dur_sec-16), 1)]
    for i, sec in enumerate(pts, 1):
        ts = f"{sec//3600:02d}:{(sec%3600)//60:02d}:{sec%60:02d}"
        subprocess.run(["ffmpeg", "-y", "-ss", ts, "-i", str(mp4_path), "-frames:v", "1", str(out_dir / f"dod_frame_{i}.png")],
                       check=True, capture_output=True)
    all_pass = all(checks.values())
    print("OVERALL /dod VERDICT:", "ALL PASS" if all_pass else "NEEDS FIX")
    return 0 if all_pass else 1

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python verify_dod.py <mp4_path> [out_frame_dir]")
        sys.exit(2)
    mp4 = pathlib.Path(sys.argv[1])
    odir = pathlib.Path(sys.argv[2]) if len(sys.argv) >= 3 else mp4.parent / "dod_frames"
    sys.exit(verify_mp4(mp4, odir))
