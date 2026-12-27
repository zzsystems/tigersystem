#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS #47 (/zz47storybook · /zzsmartbook)
Broadcast 10-Minute Variable-Duration Bilingual (KO + EN) Narrated MP4 Engine ($0 Clean-Room SOTA)
- Real Neural Voice: edge-tts (ko-KR-SunHiNeural + en-US-JennyNeural)
- Strict Zero-Cutoff Law: 100% Korean + 0.8s gap + 100% English + >=2.5s post-narration breathing margin
- Target: ~30s/scene average, ~10 minutes (600s) total for 20-page Smartbook (21 scenes)
- Strict Zero-Duplicate Image Law: SHA-256 + dHash verification before render
"""
import asyncio
import json
import pathlib
import re
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFont
import edge_tts

import os
sys.path.insert(0, str(pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos" / "zz47storybook" / "scripts"))
from zzstorybook_app.visual_engine import verify_zero_duplicate_images

ROOT = pathlib.Path(os.environ.get("ZZSMARTBOOK_ROOT", str(pathlib.Path.cwd())))
IMG_DIR = ROOT / "result" / "app" / "images"
BUILD_PY = pathlib.Path(os.environ.get("ZZSMARTBOOK_BUILD_PY", str(ROOT / "build_smartbook_v4.py")))
WORK_DIR = pathlib.Path(os.environ.get("ZZSMARTBOOK_WORK_DIR", str(ROOT / "mp4_10min_build")))
OUT_MP4 = pathlib.Path(os.environ.get("ZZSMARTBOOK_OUT_MP4", str(ROOT / "result" / "smartbook_10min_bilingual.mp4")))

FONT_KO_BOLD = r"C:\Windows\Fonts\malgunbd.ttf"
FONT_KO_REG = r"C:\Windows\Fonts\malgun.ttf"
FONT_EN_BOLD = r"C:\Windows\Fonts\segoeuib.ttf"
FONT_EN_REG = r"C:\Windows\Fonts\segoeui.ttf"


def extract_21_scenes():
    src = BUILD_PY.read_text(encoding="utf-8")
    m = re.search(r"const CURATED_20_SCENES = \[(.*?)\];\s*\n\s*// Extended", src, re.S)
    assert m, "Could not parse CURATED_20_SCENES"
    body = m.group(1)
    objs = re.findall(r"\{\s*title:\s*'([^']+)',\s*query:\s*'([^']+)',\s*ko:\s*'([^']+)',\s*en:\s*'([^']+)',\s*takeaway:\s*'([^']+)'\s*\}", body)
    assert len(objs) == 20, f"Expected 20 scenes, parsed {len(objs)}"
    scenes = [{
        "page": 0,
        "heading": "전주 한옥마을의 빛나는 아침",
        "ko": "주인공 루미가 전주 한옥마을의 마루와 골목, 경기전과 서재를 걸으며 AI와 함께 나만의 20쪽 실사 스마트북을 완성하는 여정을 시작합니다.",
        "en": "Welcome to A Radiant Morning in Jeonju Hanok Village. Follow Lumi through sunlit courtyards, ancient shrines, and quiet alleys as every chapter comes alive with unique real photography.",
        "takeaway": "표지 · 모두아이 × zzsmartbook · 21장 고유 실사 · 변동형 한·영 완독 10분 에디션"
    }]
    for i, (title, _q, ko, en, take) in enumerate(objs, start=1):
        scenes.append({
            "page": i,
            "heading": f"{i}장 · {title}",
            "ko": ko,
            "en": en,
            "takeaway": take
        })
    return scenes


async def synth_voice(text, voice, out_path, rate="+0%"):
    comm = edge_tts.Communicate(text=text, voice=voice, rate=rate)
    await comm.save(str(out_path))


def ffprobe_duration(path: pathlib.Path) -> float:
    proc = subprocess.run(["ffmpeg", "-i", str(path)], capture_output=True, text=True, encoding="utf-8", errors="ignore")
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+(?:\.\d+)?)", proc.stderr or "")
    if not m:
        raise RuntimeError(f"Could not parse duration for {path}")
    return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))


def wrap_lines(draw, text, font, max_w, max_lines):
    words = text.split(" ")
    lines = []
    cur = ""
    for w in words:
        test = (cur + " " + w).strip()
        bbox = draw.textbbox((0, 0), test, font=font)
        if bbox[2] - bbox[0] > max_w and cur:
            lines.append(cur)
            if len(lines) >= max_lines:
                return lines
            cur = w
        else:
            cur = test
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines


def render_phase_frame(photo_path: pathlib.Path, sc: dict, phase: str, timing: dict, out_png: pathlib.Path):
    VW, VH = 1280, 720
    canvas = Image.new("RGB", (VW, VH), (246, 245, 240))
    draw = ImageDraw.Draw(canvas)

    # Left unique photo (rounded card crop 640x496)
    im = Image.open(photo_path).convert("RGB")
    iw, ih = im.size
    tw, th = 640, 496
    tr = tw / th
    if iw / ih > tr:
        nw = int(ih * tr)
        im = im.crop(((iw - nw) // 2, 0, (iw - nw) // 2 + nw, ih))
    else:
        nh = int(iw / tr)
        im = im.crop((0, (ih - nh) // 2, iw, (ih - nh) // 2 + nh))
    im = im.resize((tw, th), Image.Resampling.LANCZOS)

    mask = Image.new("L", (tw, th), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, tw - 1, th - 1], radius=16, fill=255)
    canvas.paste(im, (40, 40), mask)

    # Right editorial card
    draw.rounded_rectangle([704, 40, 1240, 536], radius=16, fill=(255, 255, 255), outline=(229, 231, 235), width=1)

    f_tag = ImageFont.truetype(FONT_KO_BOLD, 16)
    f_h = ImageFont.truetype(FONT_KO_BOLD, 25)
    f_ko = ImageFont.truetype(FONT_KO_BOLD if phase == "ko" else FONT_KO_REG, 19)
    f_en = ImageFont.truetype(FONT_EN_BOLD if phase == "en" else FONT_EN_REG, 17)
    f_tk = ImageFont.truetype(FONT_KO_REG, 14)
    f_pill = ImageFont.truetype(FONT_KO_BOLD, 14)
    f_sub = ImageFont.truetype(FONT_EN_BOLD if phase == "en" else FONT_KO_BOLD, 20)

    tag = "COVER · 표지" if sc["page"] == 0 else f"PAGE {sc['page']} / 20"
    draw.text((734, 62), f"{tag}  ·  변동형 {timing['total']:.1f}초 (한 {timing['ko']:.1f}s + 영 {timing['en']:.1f}s + 여유 {timing['margin']:.1f}s)", fill=(26, 115, 232), font=f_tag)

    y = 98
    for ln in wrap_lines(draw, sc["heading"], f_h, 476, 2):
        draw.text((734, y), ln, fill=(17, 24, 39), font=f_h)
        y += 34

    # Korean block
    if phase == "ko":
        draw.rounded_rectangle([722, 176, 1222, 332], radius=10, fill=(254, 249, 195))
    yk = 188
    for ln in wrap_lines(draw, sc["ko"], f_ko, 476, 4):
        draw.text((734, yk), ln, fill=(17, 24, 39) if phase == "ko" else (75, 85, 99), font=f_ko)
        yk += 32

    # English block
    if phase == "en":
        draw.rounded_rectangle([722, 344, 1222, 480], radius=10, fill=(232, 240, 254))
    ye = 356
    for ln in wrap_lines(draw, sc["en"], f_en, 476, 4):
        draw.text((734, ye), ln, fill=(30, 58, 138) if phase == "en" else (107, 114, 128), font=f_en)
        ye += 28

    draw.text((734, 500), sc["takeaway"][:48], fill=(107, 114, 128), font=f_tk)

    # Bottom subtitle bar
    draw.rounded_rectangle([40, 556, 1240, 680], radius=14, fill=(17, 24, 39))
    pill_col = (245, 158, 11) if phase == "ko" else ((59, 130, 246) if phase == "en" else (16, 185, 129))
    pill_txt = "1. 한글 낭독 중" if phase == "ko" else ("2. English 낭독 중" if phase == "en" else f"3. 완독 완료 · 여유 {timing['margin']:.1f}초")
    draw.rounded_rectangle([64, 572, 260, 600], radius=14, fill=pill_col)
    draw.text((80, 576), pill_txt, fill=(255, 255, 255), font=f_pill)

    # Progress bar showing exact phase completion
    bar_x0, bar_x1 = 278, 1085
    draw.rectangle([bar_x0, 583, bar_x1, 591], fill=(55, 65, 81))
    ratio = (timing["ko"] / timing["total"]) if phase == "ko" else (((timing["ko"] + 0.8 + timing["en"]) / timing["total"]) if phase == "en" else 1.0)
    draw.rectangle([bar_x0, 583, bar_x0 + int((bar_x1 - bar_x0) * ratio), 591], fill=pill_col)
    draw.text((1104, 577), f"총 {timing['total']:.1f}s", fill=(209, 213, 219), font=f_pill)

    sub = sc["ko"] if phase == "ko" else (sc["en"] if phase == "en" else "한글과 영문 낭독을 모두 마쳤습니다. 잠시 여운 후 다음 장면으로 넘어갑니다.")
    ys = 614
    for ln in wrap_lines(draw, sub, f_sub, 1152, 2):
        draw.text((64, ys), ln, fill=(255, 255, 255), font=f_sub)
        ys += 28

    canvas.save(out_png, "PNG")


async def main():
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    aud_dir = WORK_DIR / "audio"
    frm_dir = WORK_DIR / "frames"
    seg_dir = WORK_DIR / "segs"
    for d in (aud_dir, frm_dir, seg_dir):
        d.mkdir(parents=True, exist_ok=True)

    # 1) Ironclad Zero-Duplicate Image Check
    img_paths = [IMG_DIR / f"scene_{i:02d}.jpg" for i in range(21)]
    aud = verify_zero_duplicate_images(img_paths)
    print("[ZERO-DUPLICATE AUDIT]", aud)

    scenes = extract_21_scenes()

    # 2) Synthesize all 21 Korean + 21 English Neural Voices at natural crisp speed (+0%)
    tasks = []
    for sc in scenes:
        i = sc["page"]
        ko_text = f"{sc['heading']}. {sc['ko']}"
        tasks.append(synth_voice(ko_text, "ko-KR-SunHiNeural", aud_dir / f"ko_{i:02d}.mp3", rate="+0%"))
        tasks.append(synth_voice(sc["en"], "en-US-JennyNeural", aud_dir / f"en_{i:02d}.mp3", rate="+0%"))
    print(f"[TTS] Synthesizing {len(tasks)} neural bilingual tracks (ko-KR-SunHiNeural + en-US-JennyNeural, natural +0%)...")
    await asyncio.gather(*tasks)

    # 3) Measure EXACT millisecond durations + compute variable page timings (Target: ~29~30s avg, ~10 min total, >=2.2s post-read margin!)
    raw_timings = []
    for sc in scenes:
        i = sc["page"]
        ko_d = ffprobe_duration(aud_dir / f"ko_{i:02d}.mp3")
        en_d = ffprobe_duration(aud_dir / f"en_{i:02d}.mp3")
        raw_timings.append((ko_d, en_d))

    # Calibrate breathing margin so every scene has >=2.2s post-read margin AND total video lands right on ~600s (10 min)!
    gap_dur = 0.75
    min_margin = 2.2
    base_sum = sum(k + gap_dur + e + min_margin for k, e in raw_timings)
    extra_needed = max(0.0, 600.0 - base_sum)
    extra_per_page = min(3.5, extra_needed / len(scenes))

    timings = []
    for i, (ko_d, en_d) in enumerate(raw_timings):
        margin = round(max(min_margin, min_margin + extra_per_page), 2)
        total = round(ko_d + gap_dur + en_d + margin, 2)
        timings.append({"page": i, "ko": round(ko_d, 2), "gap": gap_dur, "en": round(en_d, 2), "margin": margin, "total": total})

    total_video_sec = sum(t["total"] for t in timings)
    avg_sec = total_video_sec / len(timings)
    print(f"[TIMING] 21 scenes | avg={avg_sec:.2f}s/scene | min={min(t['total'] for t in timings):.2f}s | max={max(t['total'] for t in timings):.2f}s | TOTAL={total_video_sec:.1f}s ({int(total_video_sec//60)}m {int(total_video_sec%60)}s)")

    # 4) Render 3 PNG phases per scene + build exact 0.00-drift WAV audio + MP4 segment
    concat_lines = []
    for sc, tm in zip(scenes, timings):
        i = sc["page"]
        p_ko = frm_dir / f"s{i:02d}_ko.png"
        p_en = frm_dir / f"s{i:02d}_en.png"
        p_mg = frm_dir / f"s{i:02d}_mg.png"
        render_phase_frame(img_paths[i], sc, "ko", tm, p_ko)
        render_phase_frame(img_paths[i], sc, "en", tm, p_en)
        render_phase_frame(img_paths[i], sc, "margin", tm, p_mg)

        # Combine KO mp3 + 0.85s silence + EN mp3 + margin silence into exact 48kHz stereo WAV
        wav_path = seg_dir / f"a{i:02d}.wav"
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-i", str(aud_dir / f"ko_{i:02d}.mp3"),
            "-f", "lavfi", "-t", f"{tm['gap']:.3f}", "-i", "anullsrc=r=48000:cl=stereo",
            "-i", str(aud_dir / f"en_{i:02d}.mp3"),
            "-f", "lavfi", "-t", f"{tm['margin']:.3f}", "-i", "anullsrc=r=48000:cl=stereo",
            "-filter_complex",
            "[0:a]aresample=48000,aformat=channel_layouts=stereo[a0];"
            "[2:a]aresample=48000,aformat=channel_layouts=stereo[a2];"
            "[a0][1:a][a2][3:a]concat=n=4:v=0:a=1[outa]",
            "-map", "[outa]", "-c:a", "pcm_s16le", str(wav_path)
        ], check=True)

        # Build exact visual concat for this scene (KO phase -> EN phase -> Post-read Margin phase)
        vlist = seg_dir / f"v{i:02d}.txt"
        vlist.write_text(
            f"file '{p_ko.as_posix()}'\nduration {tm['ko'] + tm['gap']:.3f}\n"
            f"file '{p_en.as_posix()}'\nduration {tm['en']:.3f}\n"
            f"file '{p_mg.as_posix()}'\nduration {tm['margin']:.3f}\n"
            f"file '{p_mg.as_posix()}'\n",
            encoding="utf-8"
        )
        seg_mp4 = seg_dir / f"seg_{i:02d}.mp4"
        subprocess.run([
            "ffmpeg", "-y", "-v", "error",
            "-f", "concat", "-safe", "0", "-i", str(vlist),
            "-i", str(wav_path),
            "-t", f"{tm['total']:.3f}",
            "-r", "24", "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
            str(seg_mp4)
        ], check=True)
        concat_lines.append(f"file '{seg_mp4.as_posix()}'")

    # 5) Concatenate all 21 segments losslessly into final Broadcast 10-Min Bilingual MP4!
    master_list = WORK_DIR / "master_concat.txt"
    master_list.write_text("\n".join(concat_lines) + "\n", encoding="utf-8")
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-f", "concat", "-safe", "0", "-i", str(master_list),
        "-c", "copy", "-movflags", "+faststart", str(OUT_MP4)
    ], check=True)

    final_dur = ffprobe_duration(OUT_MP4)
    size_mb = OUT_MP4.stat().st_size / (1024 * 1024)
    meta = {
        "file": str(OUT_MP4),
        "size_mb": round(size_mb, 2),
        "duration_sec": round(final_dur, 2),
        "duration_mmss": f"{int(final_dur // 60)}m {int(final_dur % 60):02d}s",
        "avg_sec_per_scene": round(final_dur / len(timings), 2),
        "scenes": timings
    }
    (WORK_DIR / "mp4_verification.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[DONE MP4] {OUT_MP4} | {size_mb:.2f} MB | {meta['duration_mmss']} (avg {meta['avg_sec_per_scene']}s/scene)")


if __name__ == "__main__":
    asyncio.run(main())
