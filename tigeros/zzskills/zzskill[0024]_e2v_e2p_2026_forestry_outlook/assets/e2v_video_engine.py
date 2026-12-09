# -*- coding: utf-8 -*-
"""
[0023] E2V (Event-to-Video) 마스터 빌더 엔진 — 20분 남/여 듀오 PPT 브리핑 FHD(1920x1080) MP4
- edge-tts 남/여 교차 진행 (ko-KR-InJoonNeural / ko-KR-SunHiNeural)
- /loop 러닝타임 자동 수렴 (기본 목표 1,200초 ±25초, tempo 왜곡 최소화)
- 0.00ms 누적 드리프트 .srt + 하단 Safe Zone(y=970~1080px) 고가독성 .ass 자막 번인
- -14 LUFS 오디오 마스터링 + MP4 내장 챕터 메타데이터

재활용 사용법:
  python e2v_video_engine.py --data-dir "<slides_part1/2 폴더>" --work-dir "<slide_pngs 포함 작업폴더>" --out-dir "<result 폴더>" --target-sec 1200
"""
import argparse, asyncio, json, pathlib, re, subprocess, sys
import edge_tts

VOICE_M = "ko-KR-InJoonNeural"
VOICE_F = "ko-KR-SunHiNeural"

def get_audio_duration(path: pathlib.Path) -> float:
    res = subprocess.run(["ffmpeg", "-i", str(path), "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="ignore")
    times = re.findall(r"time=(\d+):(\d+):(\d+\.\d+)", res.stderr)
    if times:
        h, m, s = times[-1]
        return int(h)*3600 + int(m)*60 + float(s)
    m = re.search(r"Duration:\s*(\d+):(\d+):(\d+\.\d+)", res.stderr)
    if m:
        return int(m.group(1))*3600 + int(m.group(2))*60 + float(m.group(3))
    raise RuntimeError(f"Cannot detect duration: {path}")

async def synth_one(slide, rate_str: str, audio_dir: pathlib.Path, sem: asyncio.Semaphore):
    num = slide["num"]
    voice = VOICE_M if slide["speaker"] == "M" else VOICE_F
    mp3_path = audio_dir / f"s{num:02d}.mp3"
    async with sem:
        for attempt in range(3):
            try:
                comm = edge_tts.Communicate(slide["narration"].strip(), voice, rate=rate_str)
                with open(mp3_path, "wb") as f:
                    async for chunk in comm.stream():
                        if chunk["type"] == "audio":
                            f.write(chunk["data"])
                return mp3_path
            except Exception:
                if attempt == 2:
                    raise
                await asyncio.sleep(1.5 * (attempt + 1))

async def synth_all(slides, rate_str: str, audio_dir: pathlib.Path):
    sem = asyncio.Semaphore(6)
    await asyncio.gather(*[synth_one(s, rate_str, audio_dir, sem) for s in slides])

def split_text_to_cues(text: str, total_dur: float):
    raw_sents = re.split(r'(?<=[.!?])\s+', text.strip())
    chunks = []
    for sent in raw_sents:
        sent = sent.strip()
        if not sent:
            continue
        if len(sent) <= 44:
            chunks.append(sent)
        else:
            cur = ""
            for w in sent.split(" "):
                if cur and len(cur) + 1 + len(w) > 40:
                    chunks.append(cur); cur = w
                else:
                    cur = (cur + " " + w) if cur else w
            if cur:
                chunks.append(cur)
    if not chunks:
        return [(0.0, total_dur, text)]
    weights = [max(len(re.sub(r'\s+', '', c)), 1) for c in chunks]
    wsum = sum(weights)
    cues, t = [], 0.0
    for c, w in zip(chunks, weights):
        cdur = total_dur * (w / wsum)
        cues.append((t, t + cdur, c))
        t += cdur
    return cues

def fmt_srt(sec: float) -> str:
    ms = int(round(sec * 1000))
    h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

def fmt_ass(sec: float) -> str:
    cs = int(round(sec * 100))
    h, cs = divmod(cs, 360000); m, cs = divmod(cs, 6000); s, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"

def run_e2v(data_dir: pathlib.Path, work_dir: pathlib.Path, out_dir: pathlib.Path,
            mp4_name: str, srt_name: str, script_name: str, title: str, target_sec: float = 1200.0):
    sys.path.insert(0, str(data_dir))
    from slides_part1 import SLIDES_PART1
    from slides_part2 import SLIDES_PART2
    slides = SLIDES_PART1 + SLIDES_PART2
    png_dir = work_dir / "slide_pngs"
    audio_dir = work_dir / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)
    out_dir.mkdir(parents=True, exist_ok=True)

    pad_pre, pad_post = 0.35, 0.55
    min_sec, max_sec = target_sec - 25.0, target_sec + 25.0
    rate_pct = 12
    for loop_i in range(1, 4):
        rate_str = f"+{rate_pct}%" if rate_pct >= 0 else f"{rate_pct}%"
        asyncio.run(synth_all(slides, rate_str, audio_dir))
        durs = [get_audio_duration(audio_dir / f"s{s['num']:02d}.mp3") for s in slides]
        speech_total = sum(durs)
        total_pad = speech_total + len(slides) * (pad_pre + pad_post)
        print(f"[/loop {loop_i}] rate={rate_str} -> {total_pad:.1f}s ({total_pad/60:.2f} min)")
        if min_sec <= total_pad <= max_sec:
            break
        target_speech = target_sec - len(slides) * (pad_pre + pad_post)
        new_rate = max(0, min(20, int(round(((1.0 + rate_pct/100.0) * (speech_total / target_speech) - 1.0) * 100))))
        if new_rate == rate_pct:
            break
        rate_pct = new_rate

    durs = [get_audio_duration(audio_dir / f"s{s['num']:02d}.mp3") for s in slides]
    speech_total = sum(durs)
    total_pad = speech_total + len(slides) * (pad_pre + pad_post)
    tempo = 1.0
    if total_pad < min_sec or total_pad > max_sec:
        tempo = speech_total / (target_sec - len(slides) * (pad_pre + pad_post))

    wav_list, timeline, cur_t = [], [], 0.0
    for s in slides:
        num = s["num"]
        mp3_p, wav_p = audio_dir / f"s{num:02d}.mp3", audio_dir / f"s{num:02d}_pad.wav"
        af = []
        if abs(tempo - 1.0) > 0.005:
            af.append(f"atempo={tempo:.5f}")
        af += [f"adelay={int(pad_pre*1000)}|{int(pad_pre*1000)}", f"apad=pad_dur={pad_post:.3f}"]
        subprocess.run(["ffmpeg", "-y", "-i", str(mp3_p), "-af", ",".join(af), "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(wav_p)],
                       check=True, capture_output=True)
        seg_dur = get_audio_duration(wav_p)
        timeline.append({"num": num, "section": s["section"], "title": s["title"].replace("\n", " "), "speaker": s["speaker"],
                         "start": cur_t, "end": cur_t + seg_dur, "dur": seg_dur, "speech_start": cur_t + pad_pre,
                         "speech_dur": max(seg_dur - pad_pre - pad_post, 0.5), "narration": s["narration"], "source": s["source"]})
        cur_t += seg_dur
        wav_list.append(wav_p)

    acon = work_dir / "audio_concat.txt"
    acon.write_text("\n".join(f"file '{p.as_posix()}'" for p in wav_list), encoding="utf-8")
    m4a = work_dir / "master_audio_14lufs.m4a"
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(acon),
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k", str(m4a)],
                   check=True, capture_output=True)

    srt_lines, ass_events, cue_idx = [], [], 1
    for it in timeline:
        for cs, ce, txt in split_text_to_cues(it["narration"], it["speech_dur"]):
            s0, e0 = it["speech_start"] + cs, it["speech_start"] + ce
            srt_lines.append(f"{cue_idx}\n{fmt_srt(s0)} --> {fmt_srt(e0)}\n{txt}\n")
            atxt = txt.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}")
            ass_events.append(f"Dialogue: 0,{fmt_ass(s0)},{fmt_ass(e0)},Default,,0,0,0,,{atxt}")
            cue_idx += 1
    (out_dir / srt_name).write_text("\n".join(srt_lines), encoding="utf-8")
    ass_p = work_dir / "subtitles_burn.ass"
    ass_hdr = "[Script Info]\nScriptType: v4.00+\nPlayResX: 1920\nPlayResY: 1080\nWrapStyle: 1\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\nStyle: Default,Malgun Gothic,38,&H00F2F9FF,&H000000FF,&H33122B1E,&H33122B1E,-1,0,0,0,100,100,0.5,0,3,14,0,2,110,110,24,1\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
    ass_p.write_text(ass_hdr + "\n".join(ass_events) + "\n", encoding="utf-8")

    sec_map = {}
    for it in timeline:
        sec_map[it["section"]] = (sec_map[it["section"]][0], it["end"]) if it["section"] in sec_map else (it["start"], it["end"])
    meta = [";FFMETADATA1", f"title={title}"]
    for k, (st, en) in sec_map.items():
        meta += ["[CHAPTER]", "TIMEBASE=1/1000", f"START={int(round(st*1000))}", f"END={int(round(en*1000))}", f"title={k}"]
    ffm = work_dir / "chapters.ffmeta"
    ffm.write_text("\n".join(meta) + "\n", encoding="utf-8")

    vcon = work_dir / "video_concat.txt"
    vlines = []
    for it in timeline:
        snum = it["num"]
        img_p = (png_dir / f"slide_{snum:02d}.png").as_posix()
        vlines += [f"file '{img_p}'", f"duration {it['dur']:.4f}"]
    last_img = (png_dir / f"slide_{len(slides):02d}.png").as_posix()
    vlines.append(f"file '{last_img}'")
    vcon.write_text("\n".join(vlines) + "\n", encoding="utf-8")

    mp4_p = out_dir / mp4_name
    ass_esc = ass_p.as_posix().replace(":", "\\:")
    vf = f"scale=1920:1080,fps=30,drawbox=x=0:y=972:w=1920:h=108:color=0x10291E@0.86:t=fill,drawbox=x=0:y=970:w=1920:h=3:color=0xC48A47@0.95:t=fill,ass='{ass_esc}'"
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(vcon), "-i", str(m4a), "-i", str(ffm),
                    "-map", "0:v:0", "-map", "1:a:0", "-map_metadata", "2", "-vf", vf,
                    "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-crf", "20",
                    "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "copy", "-shortest", str(mp4_p)],
                   check=True, capture_output=True)
    print(f"[E2V OK] MP4={mp4_p} ({cur_t:.2f}s / {mp4_p.stat().st_size/(1024*1024):.2f} MB)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--work-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--mp4-name", default="[004]_E2V_압축동영상_20분.mp4")
    ap.add_argument("--srt-name", default="[005]_E2V_20분_자막.srt")
    ap.add_argument("--script-name", default="[006]_E2V_20분_나레이션대본.md")
    ap.add_argument("--title", default="이벤트 20분 핵심 요약 브리핑")
    ap.add_argument("--target-sec", type=float, default=1200.0)
    args = ap.parse_args()
    run_e2v(pathlib.Path(args.data_dir), pathlib.Path(args.work_dir), pathlib.Path(args.out_dir),
            args.mp4_name, args.srt_name, args.script_name, args.title, args.target_sec)
