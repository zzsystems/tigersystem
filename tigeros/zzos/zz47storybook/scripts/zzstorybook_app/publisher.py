#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zzstorybook v2.0 World-Class Luxury Hardcover Interactive Publisher.
Produces:
1) Museum-Grade Open Hardcover 3D Page-Flip Interactive HTML Storybook
   - Full-bleed edge-to-edge artwork page + tactile center book spine crease & stacked page edges
   - Daylight Cotton & Bedtime Espresso dual luxury themes
   - Clean editorial typography (ZERO duplicate chapter heading!)
   - Floating glassmorphic bottom dock + animated soundwave equalizer + live sentence karaoke highlight
   - Visual thumbnail filmstrip scrubber + fullscreen + coloring book toggle + print
2) 300DPI Print-Ready PDF (Typst Apache-2.0 primary + ReportLab BSD fallback)
3) Printable Coloring Book / Workbook Line-Art PDF (OpenCV XDoG)
4) Optional Narrated MP4 Video Book (isolated external FFmpeg CLI subprocess)
License: MIT
"""
from __future__ import annotations

import base64
import html
import io
import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

from PIL import Image

from .schemas import ART_STYLES, StoryBook


def _file_to_data_uri(path: Path, mime: str) -> str:
    if not path.is_file():
        return ""
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def _audio_to_compact_data_uri(wav_path: Path) -> str:
    if not wav_path.is_file():
        return ""
    ffmpeg = shutil.which("ffmpeg")
    if ffmpeg:
        mp3_tmp = wav_path.with_suffix(".mp3")
        try:
            proc = subprocess.run(
                [ffmpeg, "-y", "-i", str(wav_path), "-codec:a", "libmp3lame", "-b:a", "64k", str(mp3_tmp)],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                timeout=20,
                check=False,
            )
            if proc.returncode == 0 and mp3_tmp.is_file() and mp3_tmp.stat().st_size > 200:
                uri = _file_to_data_uri(mp3_tmp, "audio/mpeg")
                mp3_tmp.unlink(missing_ok=True)
                return uri
        except Exception:
            pass
    return _file_to_data_uri(wav_path, "audio/wav")


def _image_to_compact_jpeg_uri(img_path: Path, max_w: int = 1280, quality: int = 90) -> str:
    if not img_path.is_file():
        return ""
    im = Image.open(img_path).convert("RGB")
    if im.width > max_w:
        nh = int(im.height * max_w / im.width)
        im = im.resize((max_w, nh), Image.Resampling.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, format="JPEG", quality=quality, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def export_standalone_html(book: StoryBook, book_dir: Path) -> Path:
    exp_dir = book_dir / "exports"
    exp_dir.mkdir(parents=True, exist_ok=True)
    out_html = exp_dir / "storybook_standalone.html"

    embedded_pages: list[dict[str, Any]] = []
    for p in book.pages:
        img_uri = _image_to_compact_jpeg_uri(book_dir / p.image_rel) if p.image_rel else ""
        col_uri = _image_to_compact_jpeg_uri(book_dir / p.coloring_rel, quality=82) if p.coloring_rel else ""
        aud_ko = _audio_to_compact_data_uri(book_dir / p.audio_ko_rel) if p.audio_ko_rel else ""
        aud_en = _audio_to_compact_data_uri(book_dir / p.audio_en_rel) if p.audio_en_rel else ""
        style_meta = ART_STYLES.get(p.art_style, ART_STYLES["watercolor"])
        embedded_pages.append({
            "page_number": p.page_number,
            "kind": p.kind,
            "title_ko": p.title_ko,
            "title_en": p.title_en,
            "text_ko": p.text_ko,
            "text_en": p.text_en,
            "key_ko": p.key_concept_ko,
            "key_en": p.key_concept_en,
            "style_ko": style_meta["name_ko"],
            "style_en": style_meta["name_en"],
            "revision": p.revision,
            "image": img_uri,
            "coloring": col_uri,
            "audio_ko": aud_ko,
            "audio_en": aud_en,
            "cues_ko": p.cues_ko,
            "cues_en": p.cues_en,
        })

    book_payload = {
        "book_id": book.book_id,
        "title_ko": book.title_ko,
        "title_en": book.title_en,
        "subtitle_ko": book.subtitle_ko,
        "subtitle_en": book.subtitle_en,
        "language_mode": book.language_mode,
        "compute_backend": book.compute_backend,
        "character_dna": {
            "name": book.character_dna.name,
            "palette": book.character_dna.palette_hex,
            "seed": book.character_dna.seed,
        },
        "pages": embedded_pages,
    }
    json_blob = json.dumps(book_payload, ensure_ascii=False).replace("</", "<\\/")

    html_doc = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%231b263b'/%3E%3Ctext x='50%25' y='58%25' text-anchor='middle' font-size='30' font-weight='700' fill='%23f4c95d'%3Ezz%3C/text%3E%3C/svg%3E" />
<title>{html.escape(book.title_ko)} — /zzstorybook Luxury Edition</title>
<style>
  :root {{
    --desk: radial-gradient(circle at 50% 25%, #2d2621 0%, #171412 100%);
    --topbar-bg: rgba(23, 20, 18, 0.72);
    --topbar-ink: #f6efe4;
    --paper: #fdf9f1;
    --paper-edge: #eae1d0;
    --ink: #222530;
    --muted: #656a78;
    --accent: #22415f;
    --gold: #d99335;
    --dock-bg: rgba(24, 22, 20, 0.84);
    --dock-ink: #f8f2e8;
    --book-shadow: 0 36px 90px rgba(0,0,0,0.58), 0 8px 24px rgba(0,0,0,0.35);
  }}
  body.daylight {{
    --desk: radial-gradient(circle at 50% 20%, #f6f1e7 0%, #e4dac9 100%);
    --topbar-bg: rgba(253, 249, 241, 0.82);
    --topbar-ink: #222530;
    --dock-bg: rgba(255, 252, 245, 0.90);
    --dock-ink: #222530;
    --book-shadow: 0 30px 75px rgba(42, 34, 24, 0.22), 0 6px 20px rgba(42, 34, 24, 0.12);
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; min-height: 100vh; display: flex; flex-direction: column;
    background: var(--desk); color: var(--ink);
    font-family: 'Malgun Gothic', 'Apple SD Gothic Neo', 'Segoe UI', sans-serif;
    transition: background 0.35s ease;
  }}
  .topbar {{
    display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
    padding: 12px 28px; background: var(--topbar-bg); backdrop-filter: blur(14px);
    color: var(--topbar-ink); border-bottom: 1px solid rgba(255,255,255,0.08);
  }}
  .brand-row {{ display: flex; align-items: center; gap: 12px; }}
  .emblem {{
    padding: 5px 12px; border-radius: 999px; font-size: 11px; font-weight: 800;
    background: linear-gradient(135deg, #d99335, #f0bc68); color: #1a1612; letter-spacing: 0.4px;
  }}
  .book-hdr-title {{ font-size: 15px; font-weight: 700; margin: 0; }}
  .book-hdr-sub {{ font-size: 11.5px; opacity: 0.72; }}
  .top-actions {{ display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }}
  .chip-btn, .chip-select {{
    background: rgba(255,255,255,0.1); color: inherit; border: 1px solid rgba(255,255,255,0.16);
    padding: 6px 12px; border-radius: 999px; font-size: 12px; font-weight: 600; cursor: pointer;
    transition: all 0.18s ease;
  }}
  body.daylight .chip-btn, body.daylight .chip-select {{
    background: rgba(34,65,95,0.06); border-color: rgba(34,65,95,0.18);
  }}
  .chip-btn:hover {{ transform: translateY(-1px); background: rgba(217,147,53,0.25); }}
  .chip-btn.active {{ background: var(--gold); color: #191512; border-color: var(--gold); }}
  .chip-select option {{ color: #1c1f29; background: #fff; }}

  .stage {{
    flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center;
    padding: 22px 24px 104px; perspective: 2200px;
  }}
  .hardcover {{
    width: min(1240px, 96vw);
    background: #3b2d23;
    padding: 8px;
    border-radius: 18px;
    box-shadow: var(--book-shadow);
    position: relative;
    transition: transform 0.38s cubic-bezier(.22,.88,.34,1), opacity 0.22s ease;
  }}
  .hardcover.flip-next {{ transform: rotateY(-10deg) scale(0.985); opacity: 0.76; }}
  .hardcover.flip-prev {{ transform: rotateY(10deg) scale(0.985); opacity: 0.76; }}
  .spread {{
    display: grid; grid-template-columns: 1.18fr 1fr; min-height: 600px;
    background: var(--paper); border-radius: 12px; overflow: hidden; position: relative;
    box-shadow: inset 6px 0 0 var(--paper-edge), inset -6px 0 0 var(--paper-edge);
  }}
  /* Realistic central spine shadow crease */
  .spread::after {{
    content: ""; position: absolute; top: 0; bottom: 0; left: 54.1%; width: 46px;
    transform: translateX(-50%); pointer-events: none;
    background: linear-gradient(90deg, rgba(0,0,0,0) 0%, rgba(28,22,16,0.16) 46%, rgba(28,22,16,0.26) 50%, rgba(255,255,255,0.35) 54%, rgba(0,0,0,0) 100%);
  }}
  @media (max-width: 900px) {{
    .spread {{ grid-template-columns: 1fr; min-height: auto; }}
    .spread::after {{ display: none; }}
  }}
  .left-page {{
    position: relative; background: #141210; display: flex; align-items: stretch; justify-content: center;
    overflow: hidden; min-height: 540px;
  }}
  .left-page img {{
    width: 100%; height: 100%; object-fit: cover; display: block;
    transition: transform 0.6s ease;
  }}
  .left-page.wireframe {{ background: #f6f0e4; }}
  .left-page.wireframe img {{ object-fit: contain; }}
  .left-page:hover img {{ transform: scale(1.018); }}
  .art-tag {{
    position: absolute; bottom: 16px; left: 16px;
    background: rgba(18, 16, 14, 0.68); backdrop-filter: blur(8px);
    color: #f6efe4; font-size: 11px; font-weight: 600; padding: 5px 11px; border-radius: 999px;
  }}

  .right-page {{
    padding: 46px 50px 38px 54px;
    display: flex; flex-direction: column; justify-content: space-between;
    background: radial-gradient(circle at 80% 10%, #fffdf8 0%, #faf3e6 100%);
    position: relative;
  }}
  .page-kicker {{
    font-size: 11px; font-weight: 800; letter-spacing: 1.6px; text-transform: uppercase;
    color: var(--gold); margin-bottom: 10px;
  }}
  .chapter-h2 {{
    margin: 0 0 6px; font-size: 27px; line-height: 1.32; color: var(--accent);
    font-family: 'Batang', 'Nanum Myeongjo', 'Georgia', 'Malgun Gothic', serif;
  }}
  .chapter-en {{
    margin: 0 0 24px; font-size: 14px; color: var(--muted); font-style: italic;
    font-family: 'Georgia', serif;
  }}
  .story-ko {{
    font-size: 17.5px; line-height: 1.95; color: #222530; letter-spacing: -0.01em;
    margin-bottom: 18px;
  }}
  .story-en {{
    font-size: 14.5px; line-height: 1.75; color: #4a5366;
    font-family: 'Georgia', serif;
    border-top: 1px solid rgba(34,65,95,0.12); padding-top: 16px; margin-bottom: 18px;
  }}
  .cue {{ padding: 2px 4px; border-radius: 6px; transition: background 0.2s ease, color 0.2s ease; }}
  .cue.speaking {{ background: rgba(236, 179, 77, 0.38); color: #141923; font-weight: 700; }}
  .insight-box {{
    margin-top: 8px; padding: 14px 16px; border-radius: 12px;
    background: rgba(34,65,95,0.055); border-left: 3.5px solid var(--gold);
    font-size: 12.8px; line-height: 1.55;
  }}
  .insight-box .en-note {{ color: var(--muted); margin-top: 4px; font-size: 12px; }}
  .folio {{
    display: flex; align-items: center; justify-content: space-between;
    margin-top: 22px; padding-top: 12px; border-top: 1px solid rgba(34,65,95,0.09);
    font-size: 11.5px; color: var(--muted);
  }}
  .swatches {{ display: inline-flex; gap: 4px; vertical-align: middle; margin-left: 6px; }}
  .sw {{ width: 11px; height: 11px; border-radius: 50%; display: inline-block; border: 1px solid rgba(0,0,0,0.18); }}

  /* Floating Glassmorphic Bottom Dock */
  .dock-wrap {{
    position: fixed; bottom: 16px; left: 50%; transform: translateX(-50%); z-index: 40;
    display: flex; flex-direction: column; align-items: center; gap: 8px; max-width: 96vw;
  }}
  .scrubber {{
    display: none; gap: 6px; padding: 8px 12px; border-radius: 14px;
    background: var(--dock-bg); backdrop-filter: blur(16px);
    overflow-x: auto; max-width: 92vw; border: 1px solid rgba(255,255,255,0.12);
  }}
  .scrubber.open {{ display: flex; }}
  .thumb-btn {{
    border: 2px solid transparent; padding: 0; border-radius: 8px; overflow: hidden;
    width: 62px; height: 46px; flex: 0 0 auto; cursor: pointer; position: relative; background: #000;
  }}
  .thumb-btn.current {{ border-color: var(--gold); }}
  .thumb-btn img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
  .thumb-btn span {{
    position: absolute; bottom: 2px; right: 4px; font-size: 10px; font-weight: 800;
    color: #fff; text-shadow: 0 1px 3px #000;
  }}
  .dock {{
    display: flex; align-items: center; gap: 10px; padding: 8px 16px; border-radius: 999px;
    background: var(--dock-bg); color: var(--dock-ink); backdrop-filter: blur(18px);
    border: 1px solid rgba(255,255,255,0.14); box-shadow: 0 16px 40px rgba(0,0,0,0.35);
  }}
  .dock button {{
    background: transparent; color: inherit; border: none; cursor: pointer;
    padding: 7px 11px; border-radius: 999px; font-size: 13px; font-weight: 700;
    transition: background 0.16s ease;
  }}
  .dock button:hover {{ background: rgba(255,255,255,0.12); }}
  .dock button:disabled {{ opacity: 0.35; cursor: not-allowed; }}
  .play-orb {{
    width: 42px; height: 42px; border-radius: 50% !important; padding: 0 !important;
    background: linear-gradient(135deg, #d99335, #f2be6b) !important; color: #191512 !important;
    display: flex; align-items: center; justify-content: center; font-size: 16px !important;
    box-shadow: 0 4px 14px rgba(217,147,53,0.45);
  }}
  .eq {{ display: inline-flex; gap: 2px; align-items: flex-end; height: 14px; margin-left: 2px; }}
  .eq i {{ width: 3px; height: 4px; background: var(--gold); border-radius: 2px; transition: height 0.15s; }}
  .eq.on i:nth-child(1) {{ animation: eqb 0.55s infinite alternate; }}
  .eq.on i:nth-child(2) {{ animation: eqb 0.40s infinite alternate 0.15s; }}
  .eq.on i:nth-child(3) {{ animation: eqb 0.65s infinite alternate 0.08s; }}
  @keyframes eqb {{ from {{ height: 4px; }} to {{ height: 14px; }} }}
  .prog-text {{ font-size: 12px; font-weight: 700; min-width: 56px; text-align: center; opacity: 0.9; }}
</style>
</head>
<body>
<div class="topbar">
  <div class="brand-row">
    <span class="emblem">/zzstorybook · SOTA</span>
    <div>
      <div class="book-hdr-title" id="hdrTitle"></div>
      <div class="book-hdr-sub" id="hdrSub"></div>
    </div>
  </div>
  <div class="top-actions">
    <select id="langSelect" class="chip-select" aria-label="Language Mode">
      <option value="bilingual">한/영 이중언어</option>
      <option value="ko">한국어</option>
      <option value="en">English</option>
    </select>
    <button id="btnTheme" class="chip-btn" type="button">주간 화실 모드</button>
    <button id="btnColoring" class="chip-btn" type="button">컬러링 선화</button>
    <button id="btnAutoTurn" class="chip-btn" type="button">자동 넘김</button>
    <button id="btnFullscreen" class="chip-btn" type="button">전체화면</button>
    <button id="btnPrint" class="chip-btn" type="button">인쇄</button>
  </div>
</div>

<div class="stage">
  <div class="hardcover" id="hardcover">
    <div class="spread">
      <div class="left-page">
        <img id="pageImg" alt="Storybook Spread Artwork" />
        <span class="art-tag" id="artTag"></span>
      </div>
      <div class="right-page">
        <div>
          <div class="page-kicker" id="pageKicker"></div>
          <h2 class="chapter-h2" id="chTitle"></h2>
          <p class="chapter-en" id="chSub"></p>
          <div class="story-ko" id="proseKo"></div>
          <div class="story-en" id="proseEn"></div>
          <div class="insight-box" id="conceptCard"></div>
        </div>
        <div class="folio">
          <div id="dnaInfo"></div>
          <div id="folioNum"></div>
        </div>
      </div>
    </div>
  </div>
</div>

<div class="dock-wrap">
  <div class="scrubber" id="scrubber"></div>
  <div class="dock">
    <button id="btnPrev" type="button" title="이전 페이지">◀</button>
    <button id="btnPlay" class="play-orb" type="button" title="낭독 재생/일시정지">▶</button>
    <span class="eq" id="eqBars"><i></i><i></i><i></i></span>
    <button id="btnVoiceLang" type="button">KO 음성</button>
    <span class="prog-text" id="progText">표지</span>
    <button id="btnThumbs" type="button">목차</button>
    <button id="btnNext" type="button" title="다음 페이지">▶</button>
  </div>
</div>
<audio id="audioPlayer" preload="auto" style="display:none;"></audio>

<script>
const BOOK = {json_blob};
let idx = 0;
let langMode = BOOK.language_mode || 'bilingual';
let voiceLang = (langMode === 'en') ? 'en' : 'ko';
let coloringMode = false;
let autoTurn = false;

const $ = (id) => document.getElementById(id);
const audioEl = $('audioPlayer');

function init() {{
  if (BOOK.compute_backend === 'offline_wireframe') {{
    document.querySelector('.left-page').classList.add('wireframe');
  }}
  $('hdrTitle').textContent = BOOK.title_ko;
  $('hdrSub').textContent = `${{BOOK.title_en}} · ${{BOOK.character_dna.name}}`;
  $('langSelect').value = langMode;
  const sw = (BOOK.character_dna.palette || []).map(c => `<span class="sw" style="background:${{c}}"></span>`).join('');
  $('dnaInfo').innerHTML = `DNA: ${{BOOK.character_dna.name}} #${{BOOK.character_dna.seed}}${{sw}}`;

  const sc = $('scrubber');
  BOOK.pages.forEach((p, i) => {{
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'thumb-btn';
    b.innerHTML = `<img src="${{p.image}}" alt="p${{p.page_number}}" /><span>${{p.page_number === 0 ? '표지' : p.page_number}}</span>`;
    b.onclick = () => goPage(i);
    sc.appendChild(b);
  }});

  $('langSelect').onchange = (e) => {{
    langMode = e.target.value;
    if (langMode === 'ko' || langMode === 'en') voiceLang = langMode;
    renderPage(false);
  }};
  $('btnTheme').onclick = () => {{
    const day = document.body.classList.toggle('daylight');
    $('btnTheme').textContent = day ? '야간 감성 모드' : '주간 화실 모드';
  }};
  $('btnColoring').onclick = () => {{
    coloringMode = !coloringMode;
    $('btnColoring').classList.toggle('active', coloringMode);
    renderPage(false);
  }};
  $('btnAutoTurn').onclick = () => {{
    autoTurn = !autoTurn;
    $('btnAutoTurn').classList.toggle('active', autoTurn);
  }};
  $('btnFullscreen').onclick = () => {{
    if (!document.fullscreenElement) document.documentElement.requestFullscreen().catch(() => {{}});
    else document.exitFullscreen().catch(() => {{}});
  }};
  $('btnPrint').onclick = () => window.print();
  $('btnThumbs').onclick = () => $('scrubber').classList.toggle('open');
  $('btnVoiceLang').onclick = () => {{ voiceLang = (voiceLang === 'ko') ? 'en' : 'ko'; loadAudio(false); }};
  $('btnPlay').onclick = () => {{
    if (audioEl.paused) audioEl.play().catch(() => {{}});
    else audioEl.pause();
  }};
  $('btnPrev').onclick = () => {{ if (idx > 0) goPage(idx - 1, false, 'prev'); }};
  $('btnNext').onclick = () => {{ if (idx < BOOK.pages.length - 1) goPage(idx + 1, false, 'next'); }};

  document.addEventListener('keydown', (e) => {{
    if (e.key === 'ArrowRight' && idx < BOOK.pages.length - 1) goPage(idx + 1, false, 'next');
    if (e.key === 'ArrowLeft' && idx > 0) goPage(idx - 1, false, 'prev');
    if (e.key === ' ') {{ e.preventDefault(); $('btnPlay').click(); }}
  }});

  audioEl.addEventListener('timeupdate', syncKaraoke);
  audioEl.addEventListener('play', () => {{ $('btnPlay').textContent = '⏸'; $('eqBars').classList.add('on'); }});
  audioEl.addEventListener('pause', () => {{ $('btnPlay').textContent = '▶'; $('eqBars').classList.remove('on'); }});
  audioEl.addEventListener('ended', () => {{
    $('btnPlay').textContent = '▶'; $('eqBars').classList.remove('on');
    document.querySelectorAll('.cue.speaking').forEach(n => n.classList.remove('speaking'));
    if (autoTurn && idx < BOOK.pages.length - 1) goPage(idx + 1, true, 'next');
  }});

  renderPage(false);
}}

function goPage(nextIdx, autoPlay = false, dir = 'next') {{
  const hc = $('hardcover');
  const cls = dir === 'prev' ? 'flip-prev' : 'flip-next';
  hc.classList.add(cls);
  setTimeout(() => {{
    idx = nextIdx;
    renderPage(autoPlay);
    hc.classList.remove(cls);
  }}, 190);
}}

function fillCues(container, cues, fallback, langKey) {{
  container.innerHTML = '';
  if (cues && cues.length) {{
    cues.forEach((c, i) => {{
      const s = document.createElement('span');
      s.className = 'cue'; s.dataset.lang = langKey; s.dataset.start = c.start; s.dataset.end = c.end;
      s.textContent = c.text + (i < cues.length - 1 ? ' ' : '');
      container.appendChild(s);
    }});
  }} else {{
    container.textContent = fallback || '';
  }}
}}

function syncKaraoke() {{
  const t = audioEl.currentTime;
  document.querySelectorAll(`.cue[data-lang="${{voiceLang}}"]`).forEach(n => {{
    const s = parseFloat(n.dataset.start || '0'), e = parseFloat(n.dataset.end || '0');
    n.classList.toggle('speaking', t >= s && t <= e + 0.14);
  }});
}}

function loadAudio(autoPlay) {{
  const p = BOOK.pages[idx];
  $('btnVoiceLang').textContent = (voiceLang === 'ko') ? 'KO 음성' : 'EN Voice';
  const src = (voiceLang === 'ko') ? (p.audio_ko || p.audio_en) : (p.audio_en || p.audio_ko);
  if (src) {{
    audioEl.src = src; audioEl.load();
    if (autoPlay) audioEl.play().catch(() => {{}});
  }}
}}

function renderPage(autoPlay) {{
  const p = BOOK.pages[idx];
  const total = BOOK.pages.length - 1;
  $('pageKicker').textContent = p.page_number === 0 ? 'ILLUSTRATED EDITION · COVER' : `CHAPTER ${{p.page_number}} OF ${{total}}`;
  $('artTag').textContent = `${{p.style_ko}} · Rev ${{p.revision}}`;
  $('pageImg').src = (coloringMode && p.coloring) ? p.coloring : p.image;
  $('chTitle').textContent = (langMode === 'en') ? p.title_en : p.title_ko;
  $('chSub').textContent = (langMode === 'bilingual') ? p.title_en : '';

  const koEl = $('proseKo'), enEl = $('proseEn');
  koEl.style.display = (langMode === 'en') ? 'none' : 'block';
  enEl.style.display = (langMode === 'ko') ? 'none' : 'block';
  fillCues(koEl, p.cues_ko, p.text_ko, 'ko');
  fillCues(enEl, p.cues_en, p.text_en, 'en');

  const cc = $('conceptCard');
  if (langMode === 'ko') cc.innerHTML = `<div>${{p.key_ko}}</div>`;
  else if (langMode === 'en') cc.innerHTML = `<div>${{p.key_en}}</div>`;
  else cc.innerHTML = `<div>${{p.key_ko}}</div><div class="en-note">${{p.key_en}}</div>`;

  $('folioNum').textContent = p.page_number === 0 ? 'Cover' : `p. ${{p.page_number}} / ${{total}}`;
  $('progText').textContent = p.page_number === 0 ? '표지' : `${{p.page_number}} / ${{total}}`;
  $('btnPrev').disabled = (idx === 0);
  $('btnNext').disabled = (idx === BOOK.pages.length - 1);
  document.querySelectorAll('.thumb-btn').forEach((b, i) => b.classList.toggle('current', i === idx));
  loadAudio(autoPlay);
}}

init();
</script>
</body>
</html>
"""
    out_html.write_text(html_doc, encoding="utf-8")
    book.exports["standalone_html"] = "exports/storybook_standalone.html"
    return out_html


# ---------------------------------------------------------------------------
# 2. 300DPI Print-Ready PDF (Typst Apache-2.0 Primary + ReportLab BSD Fallback)
# ---------------------------------------------------------------------------
def _escape_typst(text: str) -> str:
    return (
        text.replace("\\", "\\\\")
        .replace("#", "\\#")
        .replace("$", "\\$")
        .replace("*", "\\*")
        .replace("_", "\\_")
        .replace("@", "\\@")
        .replace("<", "\\<")
        .replace(">", "\\>")
    )


def export_print_pdf(book: StoryBook, book_dir: Path, coloring: bool = False) -> Path:
    exp_dir = book_dir / "exports"
    exp_dir.mkdir(parents=True, exist_ok=True)
    filename = "storybook_coloring_book.pdf" if coloring else "storybook_print.pdf"
    out_pdf = exp_dir / filename

    typst_bin = shutil.which("typst")
    if typst_bin:
        typ_path = exp_dir / ("_coloring.typ" if coloring else "_print.typ")
        lines = [
            '#set page(paper: "a4", flipped: true, margin: (x: 16mm, y: 14mm))',
            '#set text(font: ("Malgun Gothic", "NanumGothic", "DejaVu Sans"), size: 11pt, fill: rgb("#212636"))',
        ]
        for idx, p in enumerate(book.pages):
            if idx > 0:
                lines.append("#pagebreak()")
            rel_img = p.coloring_rel if coloring else p.image_rel
            typ_img = "../" + rel_img.replace("\\", "/")
            if coloring:
                lines.extend([
                    f'#align(center)[#text(size: 15pt, weight: "bold")[{_escape_typst(p.title_ko)} — 컬러링 활동지]]',
                    f'#align(center)[#text(size: 9.5pt, fill: rgb("#555555"))[{_escape_typst(p.title_en)}]]',
                    "#v(4mm)",
                    f'#align(center)[#image("{typ_img}", height: 138mm)]',
                    "#v(3mm)",
                    f'#rect(width: 100%, inset: 8pt, radius: 6pt, stroke: 0.7pt + rgb("#333333"))['
                    f'#text(size: 9.5pt)[{_escape_typst(p.key_concept_ko)} / {_escape_typst(p.key_concept_en)}]]',
                ])
            elif p.kind == "cover":
                lines.extend([
                    '#align(center)[#text(size: 10pt, fill: rgb("#22415F"), weight: "bold")[ZZ-OS [47] /zzstorybook · Clean-Room Permissive SOTA Edition]]',
                    "#v(3mm)",
                    f'#align(center)[#text(size: 22pt, weight: "bold", fill: rgb("#1B263B"))[{_escape_typst(book.title_ko)}]]',
                    f'#align(center)[#text(size: 12pt, fill: rgb("#4A5568"))[{_escape_typst(book.title_en)}]]',
                    "#v(4mm)",
                    f'#align(center)[#image("{typ_img}", height: 122mm)]',
                    "#v(4mm)",
                    f'#align(center)[#text(size: 10.5pt)[{_escape_typst(book.subtitle_ko)}]]',
                    f'#align(center)[#text(size: 9pt, fill: rgb("#666666"))[Character DNA: {_escape_typst(book.character_dna.name)} · Seed #{book.character_dna.seed}]]',
                ])
            else:
                lines.extend([
                    '#grid(columns: (1.22fr, 1fr), gutter: 14mm,',
                    f'  align(center + horizon)[#image("{typ_img}", width: 100%)],',
                    '  [',
                    f'    #text(size: 9pt, fill: rgb("#D99335"), weight: "bold")[CHAPTER {p.page_number} OF {book.page_count} · Rev {p.revision}]',
                    '    #v(2mm)',
                    f'    #text(size: 16pt, weight: "bold", fill: rgb("#22415F"))[{_escape_typst(p.title_ko)}]',
                    '    #v(1mm)',
                    f'    #text(size: 10pt, fill: rgb("#5F667A"))[{_escape_typst(p.title_en)}]',
                    '    #v(6mm)',
                    f'    #par(leading: 0.9em)[#text(size: 11.5pt)[{_escape_typst(p.text_ko)}]]',
                    '    #v(5mm)',
                    f'    #par(leading: 0.8em)[#text(size: 9.8pt, fill: rgb("#3D485E"))[{_escape_typst(p.text_en)}]]',
                    '    #v(7mm)',
                    '    #rect(width: 100%, inset: 9pt, radius: 6pt, fill: rgb("#F6F4EE"), stroke: (left: 3pt + rgb("#D99335")))[',
                    f'      #text(size: 9.2pt, weight: "bold")[{_escape_typst(p.key_concept_ko)}]\\',
                    f'      #text(size: 8.5pt, fill: rgb("#555555"))[{_escape_typst(p.key_concept_en)}]',
                    '    ]',
                    '  ]',
                    ')',
                ])
        typ_path.write_text("\n".join(lines), encoding="utf-8")
        proc = subprocess.run(
            [typst_bin, "compile", "--root", str(book_dir.resolve()), str(typ_path), str(out_pdf)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=45,
            check=False,
        )
        typ_path.unlink(missing_ok=True)
        if proc.returncode == 0 and out_pdf.is_file() and out_pdf.stat().st_size > 1000:
            book.exports["coloring_pdf" if coloring else "print_pdf"] = f"exports/{filename}"
            return out_pdf

    from reportlab.lib.pagesizes import A4, landscape
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.pdfgen import canvas

    font_name = "Helvetica"
    malgun = Path(r"C:\Windows\Fonts\malgun.ttf")
    if malgun.is_file():
        pdfmetrics.registerFont(TTFont("Malgun", str(malgun)))
        font_name = "Malgun"

    c = canvas.Canvas(str(out_pdf), pagesize=landscape(A4))
    pw, ph = landscape(A4)
    for p in book.pages:
        img_abs = book_dir / (p.coloring_rel if coloring else p.image_rel)
        c.setFont(font_name, 16)
        c.drawString(42, ph - 48, p.title_ko)
        if img_abs.is_file():
            c.drawImage(str(img_abs), 42, 120, width=420, height=315, preserveAspectRatio=True)
        c.setFont(font_name, 10)
        c.drawString(480, ph - 120, p.text_ko[:52])
        c.drawString(480, ph - 140, p.text_ko[52:104])
        c.showPage()
    c.save()
    book.exports["coloring_pdf" if coloring else "print_pdf"] = f"exports/{filename}"
    return out_pdf


def _render_hd_video_slide(
    book: StoryBook,
    page: Any,
    img_abs: Path,
    lang: str,
    out_png: Path,
) -> Path:
    """
    Compose a broadcast-grade 1920x1080 Full-HD editorial slide frame (Pillow) for MP4 video:
    - Left 1140px: crisp full-bleed SOTA illustration with subtle bevel border
    - Right 780px: dark luxury slate editorial panel with step kicker, crisp Korean/English title,
      wrapped body prose, and golden Key Technical Spec / Safety Callout box!
    """
    from PIL import ImageDraw, ImageFont

    W, H = 1920, 1080
    canvas = Image.new("RGB", (W, H), (18, 24, 34))
    draw = ImageDraw.Draw(canvas)

    # Subtle top gold hairline & right editorial panel gradient backdrop
    draw.rectangle([0, 0, W, 6], fill=(212, 154, 58))
    draw.rectangle([1140, 6, W, H], fill=(23, 31, 44))
    draw.rectangle([1140, 6, 1144, H], fill=(212, 154, 58))

    # Left full-bleed illustration (1140 x 1074, center-cropped neatly)
    art = Image.open(img_abs).convert("RGB")
    target_w, target_h = 1140, 1074
    scale = max(target_w / art.width, target_h / art.height)
    nw, nh = int(round(art.width * scale)), int(round(art.height * scale))
    art_r = art.resize((nw, nh), Image.Resampling.LANCZOS)
    x0 = (nw - target_w) // 2
    y0 = (nh - target_h) // 2
    art_crop = art_r.crop((x0, y0, x0 + target_w, y0 + target_h))
    canvas.paste(art_crop, (0, 6))

    def load_font(sz: int, bold: bool = False):
        cands = [
            r"C:\Windows\Fonts\malgunbd.ttf" if bold else r"C:\Windows\Fonts\malgun.ttf",
            r"C:\Windows\Fonts\NanumGothicBold.ttf" if bold else r"C:\Windows\Fonts\NanumGothic.ttf",
            r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        ]
        for c in cands:
            if Path(c).is_file():
                try:
                    return ImageFont.truetype(c, sz)
                except Exception:
                    continue
        return ImageFont.load_default()

    def wrap_text(text: str, font: Any, max_px: int) -> list[str]:
        lines: list[str] = []
        cur = ""
        for ch in text:
            test = cur + ch
            if draw.textlength(test, font=font) > max_px and cur:
                # Try breaking on space for cleaner English wrapping
                if " " in cur and not ("\uac00" <= ch <= "\ud7a3"):
                    sp = cur.rfind(" ")
                    if sp > len(cur) // 2:
                        lines.append(cur[:sp].strip())
                        cur = cur[sp + 1:] + ch
                        continue
                lines.append(cur.strip())
                cur = ch
            else:
                cur = test
        if cur.strip():
            lines.append(cur.strip())
        return lines

    f_kicker = load_font(22, bold=True)
    f_title = load_font(42, bold=True)
    f_sub = load_font(24, bold=False)
    f_body = load_font(28, bold=False)
    f_key_hdr = load_font(21, bold=True)
    f_key = load_font(22, bold=False)
    f_foot = load_font(19, bold=False)

    px = 1192
    max_w = W - px - 52

    # Kicker pill
    kicker = "GLOBAL TECHNICAL EDITION · COVER" if page.page_number == 0 else f"STEP {page.page_number:02d} OF {book.page_count:02d}  ·  /zzstorybook"
    draw.text((px, 64), kicker, fill=(228, 174, 82), font=f_kicker)

    # Primary & secondary titles
    main_title = page.title_ko if lang == "ko" else page.title_en
    sub_title = page.title_en if lang == "ko" else page.title_ko
    y = 114
    for ln in wrap_text(main_title, f_title, max_w)[:3]:
        draw.text((px, y), ln, fill=(248, 250, 252), font=f_title)
        y += 56
    y += 6
    for ln in wrap_text(sub_title, f_sub, max_w)[:2]:
        draw.text((px, y), ln, fill=(156, 173, 196), font=f_sub)
        y += 34

    # Divider line
    y += 18
    draw.rectangle([px, y, W - 52, y + 2], fill=(56, 74, 98))
    y += 30

    # Body prose
    body_txt = page.text_ko if lang == "ko" else page.text_en
    for ln in wrap_text(body_txt, f_body, max_w)[:9]:
        draw.text((px, y), ln, fill=(228, 234, 242), font=f_body)
        y += 44

    # Golden Key Technical Callout Card pinned near bottom
    card_top = 770
    card_bot = 964
    draw.rounded_rectangle([px, card_top, W - 52, card_bot], radius=16, fill=(32, 44, 62), outline=(212, 154, 58), width=2)
    draw.rectangle([px, card_top + 14, px + 6, card_bot - 14], fill=(212, 154, 58))
    key_txt = page.key_concept_ko if lang == "ko" else page.key_concept_en
    key_sub = page.key_concept_en if lang == "ko" else page.key_concept_ko
    ky = card_top + 22
    for ln in wrap_text(key_txt, f_key_hdr, max_w - 40)[:2]:
        draw.text((px + 22, ky), ln, fill=(248, 214, 134), font=f_key_hdr)
        ky += 32
    ky += 8
    for ln in wrap_text(key_sub, f_key, max_w - 40)[:2]:
        draw.text((px + 22, ky), ln, fill=(185, 198, 216), font=f_key)
        ky += 30

    # Progress bar & footer
    prog = (page.page_number + 1) / float(max(1, len(book.pages)))
    draw.rectangle([px, 1004, W - 52, 1012], fill=(42, 54, 72))
    draw.rectangle([px, 1004, px + int((W - 52 - px) * prog), 1012], fill=(212, 154, 58))
    foot_l = f"{book.title_ko}  |  OEM / ASE Global Standard" if lang == "ko" else f"{book.title_en}  |  OEM / ASE Standard"
    draw.text((px, 1026), foot_l[:54], fill=(138, 154, 176), font=f_foot)

    canvas.save(out_png, format="PNG")
    return out_png


def export_narrated_mp4(book: StoryBook, book_dir: Path, lang: str = "ko") -> Path | None:
    """
    Assemble broadcast-grade 1920x1080 Full-HD narrated MP4 video via external FFmpeg CLI subprocess.
    Each slide renders crisp editorial typography + full-bleed SOTA artwork + audio narration.
    """
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        return None
    exp_dir = book_dir / "exports"
    exp_dir.mkdir(parents=True, exist_ok=True)
    tmp_dir = exp_dir / f"_mp4_segments_{lang}"
    tmp_dir.mkdir(parents=True, exist_ok=True)
    out_mp4 = exp_dir / f"storybook_video_{lang}.mp4"
    seg_files: list[Path] = []
    try:
        for p in book.pages:
            img_abs = book_dir / p.image_rel
            aud_rel = p.audio_ko_rel if lang == "ko" else p.audio_en_rel
            aud_abs = book_dir / aud_rel if aud_rel else None
            if not img_abs.is_file() or not aud_abs or not aud_abs.is_file():
                continue
            slide_png = tmp_dir / f"slide_{p.page_number:02d}.png"
            _render_hd_video_slide(book, p, img_abs, lang, slide_png)
            seg = tmp_dir / f"seg_{p.page_number:02d}.mp4"
            cmd = [
                ffmpeg, "-y", "-loop", "1", "-framerate", "24", "-i", str(slide_png), "-i", str(aud_abs),
                "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-tune", "stillimage", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", str(seg),
            ]
            proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=45, check=False)
            if proc.returncode == 0 and seg.is_file():
                seg_files.append(seg)
        if not seg_files:
            return None
        concat_txt = tmp_dir / "concat.txt"
        concat_txt.write_text("\n".join(f"file '{s.resolve().as_posix()}'" for s in seg_files), encoding="utf-8")
        proc = subprocess.run(
            [ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(out_mp4)],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=60, check=False,
        )
        if proc.returncode == 0 and out_mp4.is_file() and out_mp4.stat().st_size > 2000:
            book.exports[f"video_{lang}_mp4"] = f"exports/{out_mp4.name}"
            return out_mp4
        return None
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)
