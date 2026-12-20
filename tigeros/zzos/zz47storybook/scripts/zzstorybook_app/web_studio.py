#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zzstorybook Clean-Room Interactive Web Studio & 3D Page-Flip Reader (FastAPI + Vanilla ES6).
Zero external CDN dependency, 100% self-contained UI, MIT License.
"""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse
from pydantic import BaseModel

from .cli import create_storybook_e2e, edit_storybook_page_e2e, load_book_manifest, save_book_manifest
from .publisher import export_narrated_mp4, export_print_pdf, export_standalone_html
from .schemas import ART_STYLES, AUDIENCE_LEVELS
from .visual_engine import load_bridge_config, save_bridge_config, test_gpu_bridge_connectivity


class PageEditRequest(BaseModel):
    title_ko: str | None = None
    title_en: str | None = None
    text_ko: str | None = None
    text_en: str | None = None
    art_style: str | None = None
    instruction: str | None = None


class BridgeConfigRequest(BaseModel):
    primary_mode: str = "balanced"
    modal_gpu_url: str = ""
    modal_tts_url: str = ""
    hf_token: str = ""
    hf_model: str = "black-forest-labs/FLUX.1-schnell"
    colab_gpu_url: str = ""


def _list_books(workspace_dir: Path) -> list[dict[str, Any]]:
    result_dir = workspace_dir / "result"
    if not result_dir.is_dir():
        return []
    items = []
    for d in sorted(result_dir.iterdir(), key=lambda p: p.name, reverse=True):
        manifest = d / "book.json"
        if d.is_dir() and manifest.is_file():
            try:
                data = json.loads(manifest.read_text(encoding="utf-8"))
                items.append({
                    "folder": d.name,
                    "book_id": data.get("book_id", d.name),
                    "title_ko": data.get("title_ko", d.name),
                    "title_en": data.get("title_en", ""),
                    "art_style": data.get("art_style", "watercolor"),
                    "page_count": data.get("page_count", 10),
                    "updated_at": data.get("updated_at", ""),
                })
            except Exception:
                continue
    return items


def _resolve_book_dir(workspace_dir: Path, folder: str) -> Path:
    if "/" in folder or "\\" in folder or ".." in folder:
        raise HTTPException(status_code=400, detail="Invalid book folder name")
    target = (workspace_dir / "result" / folder).resolve()
    if not target.is_dir() or not (target / "book.json").is_file():
        raise HTTPException(status_code=404, detail=f"Storybook not found: {folder}")
    return target


STUDIO_HTML = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23284b63'/%3E%3Ctext x='50%25' y='56%25' text-anchor='middle' font-size='32' fill='%23ffe49e'%3Ezz%3C/text%3E%3C/svg%3E" />
<title>/zzstorybook — Clean-Room SOTA Interactive Storybook Studio</title>
<style>
  :root {
    --bg: #f3eee5; --panel: #fffdf9; --ink: #1e2433; --muted: #5f677a;
    --primary: #284b63; --gold: #e09f3e; --border: rgba(40,75,99,0.14);
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; font-family: 'Malgun Gothic', 'Segoe UI', sans-serif;
    background: var(--bg); color: var(--ink); display: flex; flex-direction: column; min-height: 100vh;
  }
  header {
    background: var(--panel); border-bottom: 1px solid var(--border);
    padding: 12px 22px; display: flex; align-items: center; justify-content: space-between; gap: 12px; flex-wrap: wrap;
  }
  .logo { display: flex; align-items: center; gap: 10px; font-weight: 800; font-size: 18px; color: var(--primary); }
  .pill { background: var(--primary); color: #fff; font-size: 11px; padding: 4px 10px; border-radius: 999px; font-weight: 700; }
  .pill.gold { background: var(--gold); }
  .layout { display: grid; grid-template-columns: 330px 1fr; flex: 1; min-height: calc(100vh - 58px); }
  @media (max-width: 980px) { .layout { grid-template-columns: 1fr; } }
  aside {
    background: var(--panel); border-right: 1px solid var(--border); padding: 18px; overflow-y: auto;
  }
  main { padding: 20px 24px; overflow-y: auto; display: flex; flex-direction: column; gap: 18px; }
  h3 { margin: 0 0 10px; font-size: 14px; color: var(--primary); text-transform: uppercase; letter-spacing: 0.4px; }
  .card {
    background: var(--panel); border: 1px solid var(--border); border-radius: 16px;
    padding: 16px; box-shadow: 0 8px 24px rgba(24,30,48,0.06);
  }
  label { display: block; font-size: 12px; font-weight: 700; color: var(--muted); margin: 9px 0 4px; }
  input[type="text"], input[type="number"], select, textarea {
    width: 100%; padding: 8px 10px; border: 1px solid var(--border); border-radius: 10px;
    font-family: inherit; font-size: 13px; background: #fff;
  }
  textarea { resize: vertical; min-height: 62px; }
  button {
    border: 1px solid var(--border); background: #fff; color: var(--ink);
    padding: 8px 13px; border-radius: 10px; font-size: 13px; font-weight: 700; cursor: pointer;
  }
  button.primary { background: var(--primary); color: #fff; border-color: var(--primary); }
  button.gold { background: var(--gold); color: #fff; border-color: var(--gold); }
  button:disabled { opacity: 0.55; cursor: not-allowed; }
  .book-list { display: flex; flex-direction: column; gap: 8px; margin-bottom: 16px; }
  .book-item {
    padding: 10px 12px; border: 1px solid var(--border); border-radius: 12px;
    cursor: pointer; background: #faf7f1; transition: 0.15s;
  }
  .book-item.active { border-color: var(--primary); background: #eaf2f7; }
  .book-item strong { display: block; font-size: 13px; }
  .book-item small { color: var(--muted); font-size: 11px; }
  .reader-spread { display: grid; grid-template-columns: 1.15fr 1fr; gap: 20px; align-items: start; }
  @media (max-width: 860px) { .reader-spread { grid-template-columns: 1fr; } }
  .art-box { background: #ebe5da; padding: 14px; border-radius: 14px; text-align: center; }
  .art-box img { width: 100%; max-height: 460px; object-fit: contain; border-radius: 10px; }
  .cue { padding: 2px 3px; border-radius: 5px; }
  .cue.speaking { background: #ffe49e; font-weight: 700; }
  .row { display: flex; gap: 8px; flex-wrap: wrap; align-items: center; }
  .status { font-size: 12px; color: var(--primary); font-weight: 700; margin-top: 8px; min-height: 18px; }
  .exports-bar a {
    display: inline-block; padding: 7px 12px; background: #edf3f7; border-radius: 9px;
    color: var(--primary); font-size: 12px; font-weight: 700; text-decoration: none; border: 1px solid var(--border);
  }
  .edit-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
  @media (max-width: 720px) { .edit-grid { grid-template-columns: 1fr; } }
</style>
</head>
<body>
<header>
  <div class="logo">
    <span>/zzstorybook Studio</span>
    <span class="pill">ZZ-OS [47]</span>
    <span class="pill gold">$0 Clean-Room Permissive SOTA</span>
  </div>
  <div class="row">
    <span id="computeBadge" style="font-size:12px;color:#5f677a;font-weight:700;">Compute: Checking...</span>
    <button type="button" id="btnToggleBridge">3단 GPU 브리지 설정</button>
  </div>
</header>

<div class="layout">
  <aside>
    <h3>서재 (생성된 스토리북)</h3>
    <div class="book-list" id="bookList"></div>

    <h3>새 스토리북 만들기</h3>
    <form id="createForm">
      <label for="fTopic">주제 (Topic)</label>
      <textarea id="fTopic" required>AI는 어떻게 그림을 그리고 말을 배울까?</textarea>

      <label for="fAudience">대상 · 모드</label>
      <select id="fAudience"></select>

      <label for="fStyle">10대 공식 화풍 프리셋</label>
      <select id="fStyle"></select>

      <div class="row">
        <div style="flex:1;">
          <label for="fLang">언어 모드</label>
          <select id="fLang">
            <option value="bilingual">한/영 이중언어</option>
            <option value="ko">한국어</option>
            <option value="en">English</option>
          </select>
        </div>
        <div style="width:90px;">
          <label for="fPages">페이지 수</label>
          <input type="number" id="fPages" value="10" min="4" max="24" />
        </div>
      </div>

      <label for="fChar">주인공 이름 (Character DNA)</label>
      <input type="text" id="fChar" value="루미 (Lumi)" />

      <label for="fRef">개인화 사진 · 아이 그림 (선택)</label>
      <input type="file" id="fRef" accept="image/*" />

      <div style="margin-top:12px;">
        <button type="submit" class="primary" style="width:100%;" id="btnCreate">스토리북 E2E 생성 ($0)</button>
      </div>
      <div class="status" id="createStatus"></div>
    </form>
  </aside>

  <main>
    <div class="card" id="bridgePanel" style="display:none;">
      <h3>SOTA GPU 브리지 우선순위 (Tier 1 동급 최우선: HF ≡ Modal → Tier 2 후순위: Colab T4 → Tier 3 오프라인)</h3>
      <div class="edit-grid">
        <div>
          <label>Tier 1 [동급 최우선 A]: 무료 Hugging Face Token (FLUX.1-schnell)</label>
          <input type="text" id="cfgHfToken" placeholder="hf_..." />
        </div>
        <div>
          <label>Tier 1 [동급 최우선 B]: Modal (/zz32modal) L40S GPU URL</label>
          <input type="text" id="cfgModalGpu" placeholder="https://your-app--zzstorybook-gpu.modal.run" />
        </div>
        <div>
          <label>Tier 1 동급 라우팅 정책 (둘 다 연결 시)</label>
          <select id="cfgPrimaryMode">
            <option value="balanced">동급 균등 분산 + 상호 페일오버 (Balanced · 추천)</option>
            <option value="hf_first">Hugging Face 우선 → Modal 페일오버</option>
            <option value="modal_first">Modal 우선 → Hugging Face 페일오버</option>
          </select>
        </div>
        <div>
          <label>Tier 1 Modal TTS URL (CosyVoice2 / Kokoro · 선택)</label>
          <input type="text" id="cfgModalTts" placeholder="https://your-app--zzstorybook-tts.modal.run" />
        </div>
        <div>
          <label>Tier 2 [후순위 백업]: 무료 Colab T4 GPU URL (Tier 1 미가동 시)</label>
          <input type="text" id="cfgColabGpu" placeholder="https://xxxx.trycloudflare.com" />
        </div>
      </div>
      <div class="row" style="margin-top:10px;">
        <button type="button" class="primary" id="btnSaveBridge">영구 저장 및 적용</button>
        <span class="status" id="bridgeStatus"></span>
      </div>
    </div>

    <div class="card" id="readerCard">
      <div class="row" style="justify-content:space-between;margin-bottom:12px;">
        <div>
          <strong id="bookTitle" style="font-size:18px;">스토리북을 선택하거나 새로 생성하세요</strong>
          <div id="bookMeta" style="font-size:12px;color:#5f677a;"></div>
        </div>
        <div class="row">
          <button type="button" id="btnColoringView">컬러링 선화</button>
          <button type="button" id="btnVoiceToggle">음성: 한국어</button>
          <button type="button" id="btnPrev">◀ 이전</button>
          <span id="pageIndicator" style="font-size:13px;font-weight:700;">-</span>
          <button type="button" id="btnNext">다음 ▶</button>
        </div>
      </div>

      <div class="reader-spread">
        <div class="art-box">
          <img id="readerImg" alt="Page Illustration" />
        </div>
        <div>
          <h2 id="pTitleKo" style="margin:0 0 4px;color:#284b63;"></h2>
          <div id="pTitleEn" style="font-size:13px;color:#5f677a;margin-bottom:14px;font-weight:600;"></div>
          <div id="pTextKo" style="line-height:1.8;font-size:15.5px;margin-bottom:12px;"></div>
          <div id="pTextEn" style="line-height:1.65;font-size:14px;color:#3f4a5e;border-top:1px dashed #ccc;padding-top:10px;"></div>
          <div id="pConcept" style="margin-top:12px;padding:10px 12px;background:#f4f7fa;border-left:4px solid #e09f3e;border-radius:8px;font-size:12.5px;"></div>
          <div style="margin-top:14px;">
            <audio id="readerAudio" controls style="width:100%;height:36px;"></audio>
          </div>
        </div>
      </div>

      <div class="row exports-bar" id="exportsBar" style="margin-top:16px;padding-top:12px;border-top:1px solid var(--border);"></div>
    </div>

    <div class="card" id="editorCard">
      <h3>대화형 단일 페이지 원자적 수정 (0% Drift — 선택 페이지만 수정·재생성)</h3>
      <div class="edit-grid">
        <div>
          <label>페이지 제목 (한국어)</label>
          <input type="text" id="edTitleKo" />
          <label>본문 (한국어)</label>
          <textarea id="edTextKo"></textarea>
        </div>
        <div>
          <label>Page Title (English)</label>
          <input type="text" id="edTitleEn" />
          <label>Story Text (English)</label>
          <textarea id="edTextEn"></textarea>
        </div>
      </div>
      <div class="edit-grid" style="margin-top:6px;">
        <div>
          <label>이 페이지만 화풍 변경</label>
          <select id="edStyle"></select>
        </div>
        <div>
          <label>자연어 수정 지시 (선택)</label>
          <input type="text" id="edInstruction" placeholder="예: 밤하늘에 오로라를 추가해줘" />
        </div>
      </div>
      <div class="row" style="margin-top:12px;">
        <button type="button" class="gold" id="btnApplyEdit">이 페이지만 원자적 수정 & 재생성</button>
        <span class="status" id="editStatus"></span>
      </div>
    </div>
  </main>
</div>

<script>
let currentFolder = null;
let currentBook = null;
let pageIdx = 0;
let voiceLang = 'ko';
let coloringMode = false;

const $ = (id) => document.getElementById(id);
const audioEl = $('readerAudio');

async function boot() {
  const meta = await (await fetch('/api/meta')).json();
  $('computeBadge').textContent = `Compute: ${meta.active_compute_tier} · Clean-Room Permissive`;
  const styleOpts = Object.values(meta.art_styles).map(s => `<option value="${s.id}">${s.name_ko} (${s.name_en})</option>`).join('');
  $('fStyle').innerHTML = styleOpts;
  $('edStyle').innerHTML = styleOpts;
  $('fAudience').innerHTML = Object.entries(meta.audience_levels).map(([k, v]) => `<option value="${k}">${v.label_ko}</option>`).join('');
  $('fAudience').value = 'knowledge_edu';

  $('btnToggleBridge').onclick = () => {
    const p = $('bridgePanel');
    p.style.display = (p.style.display === 'none') ? 'block' : 'none';
  };
  $('btnSaveBridge').onclick = async () => {
    const res = await fetch('/api/bridge', {
      method: 'POST', headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({
        primary_mode: $('cfgPrimaryMode').value,
        modal_gpu_url: $('cfgModalGpu').value, modal_tts_url: $('cfgModalTts').value,
        colab_gpu_url: $('cfgColabGpu').value, hf_token: $('cfgHfToken').value
      })
    });
    const d = await res.json();
    $('bridgeStatus').textContent = '적용 완료: ' + d.active_compute_tier;
    $('computeBadge').textContent = `Compute: ${d.active_compute_tier} · Clean-Room Permissive`;
  };

  $('btnPrev').onclick = () => { if (pageIdx > 0) { pageIdx--; renderCurrentPage(); } };
  $('btnNext').onclick = () => { if (currentBook && pageIdx < currentBook.pages.length - 1) { pageIdx++; renderCurrentPage(); } };
  $('btnColoringView').onclick = () => { coloringMode = !coloringMode; renderCurrentPage(); };
  $('btnVoiceToggle').onclick = () => { voiceLang = (voiceLang === 'ko') ? 'en' : 'ko'; renderCurrentPage(); };

  audioEl.addEventListener('timeupdate', () => {
    const t = audioEl.currentTime;
    document.querySelectorAll(`.cue[data-lang="${voiceLang}"]`).forEach(sp => {
      const s = parseFloat(sp.dataset.start || '0'), e = parseFloat(sp.dataset.end || '0');
      sp.classList.toggle('speaking', t >= s && t <= e + 0.12);
    });
  });

  $('createForm').onsubmit = async (ev) => {
    ev.preventDefault();
    $('btnCreate').disabled = true;
    $('createStatus').textContent = '스토리보드 · 캐릭터 DNA · 10p 일러스트 · 다국어 낭독 · PDF/HTML 생성 중...';
    try {
      const fd = new FormData();
      fd.append('topic', $('fTopic').value);
      fd.append('audience', $('fAudience').value);
      fd.append('art_style', $('fStyle').value);
      fd.append('language_mode', $('fLang').value);
      fd.append('page_count', $('fPages').value);
      fd.append('character_name', $('fChar').value);
      if ($('fRef').files[0]) fd.append('reference_image', $('fRef').files[0]);
      const res = await fetch('/api/books', { method: 'POST', body: fd });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || '생성 실패');
      $('createStatus').textContent = '생성 완료: ' + data.folder;
      await refreshLibrary(data.folder);
    } catch (err) {
      $('createStatus').textContent = '오류: ' + err.message;
    } finally {
      $('btnCreate').disabled = false;
    }
  };

  $('btnApplyEdit').onclick = async () => {
    if (!currentFolder || !currentBook) return;
    const p = currentBook.pages[pageIdx];
    $('btnApplyEdit').disabled = true;
    $('editStatus').textContent = `Page ${p.page_number} 원자적 수정 및 재생성 중...`;
    try {
      const res = await fetch(`/api/books/${encodeURIComponent(currentFolder)}/pages/${p.page_number}`, {
        method: 'POST', headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({
          title_ko: $('edTitleKo').value, title_en: $('edTitleEn').value,
          text_ko: $('edTextKo').value, text_en: $('edTextEn').value,
          art_style: $('edStyle').value, instruction: $('edInstruction').value
        })
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || '수정 실패');
      currentBook = data.book;
      $('editStatus').textContent = `완료 (Rev ${data.report.new_revision} · 타 페이지 Drift: ${data.report.drifted_other_pages.length}건)`;
      $('edInstruction').value = '';
      renderCurrentPage();
    } catch (err) {
      $('editStatus').textContent = '오류: ' + err.message;
    } finally {
      $('btnApplyEdit').disabled = false;
    }
  };

  await refreshLibrary();
}

async function refreshLibrary(selectFolder = null) {
  const list = await (await fetch('/api/books')).json();
  const wrap = $('bookList');
  wrap.innerHTML = '';
  if (list.length === 0) {
    wrap.innerHTML = '<div style="font-size:12px;color:#666;">아직 생성된 스토리북이 없습니다.</div>';
    return;
  }
  const target = selectFolder || currentFolder || list[0].folder;
  list.forEach(item => {
    const div = document.createElement('div');
    div.className = 'book-item' + (item.folder === target ? ' active' : '');
    div.innerHTML = `<strong>${item.title_ko}</strong><small>${item.art_style} · ${item.page_count}p · ${item.folder}</small>`;
    div.onclick = () => loadBook(item.folder);
    wrap.appendChild(div);
  });
  await loadBook(target);
}

async function loadBook(folder) {
  currentFolder = folder;
  currentBook = await (await fetch(`/api/books/${encodeURIComponent(folder)}`)).json();
  pageIdx = 0;
  document.querySelectorAll('.book-item').forEach(el => {
    el.classList.toggle('active', el.innerHTML.includes(folder));
  });
  $('bookTitle').textContent = currentBook.title_ko;
  $('bookMeta').textContent = `${currentBook.title_en} · Character DNA: ${currentBook.character_dna.name} · Visual: ${currentBook.compute_backend} · TTS: ${currentBook.tts_backend}`;
  renderCurrentPage();
}

function buildCues(container, cues, fallback, langKey) {
  container.innerHTML = '';
  if (cues && cues.length) {
    cues.forEach((c, i) => {
      const s = document.createElement('span');
      s.className = 'cue'; s.dataset.lang = langKey; s.dataset.start = c.start; s.dataset.end = c.end;
      s.textContent = c.text + (i < cues.length - 1 ? ' ' : '');
      container.appendChild(s);
    });
  } else {
    container.textContent = fallback || '';
  }
}

function renderCurrentPage() {
  if (!currentBook) return;
  const p = currentBook.pages[pageIdx];
  $('pageIndicator').textContent = p.page_number === 0 ? '표지' : `${p.page_number} / ${currentBook.page_count}`;
  $('btnVoiceToggle').textContent = '음성: ' + (voiceLang === 'ko' ? '한국어' : 'English');
  const imgRel = (coloringMode && p.coloring_rel) ? p.coloring_rel : p.image_rel;
  $('readerImg').src = `/books/${encodeURIComponent(currentFolder)}/${imgRel}?rev=${p.revision}`;
  $('pTitleKo').textContent = p.title_ko;
  $('pTitleEn').textContent = p.title_en;
  buildCues($('pTextKo'), p.cues_ko, p.text_ko, 'ko');
  buildCues($('pTextEn'), p.cues_en, p.text_en, 'en');
  $('pConcept').innerHTML = `<strong>${p.key_concept_ko}</strong><br/><span style="color:#5f677a;">${p.key_concept_en}</span>`;

  const audRel = (voiceLang === 'ko') ? (p.audio_ko_rel || p.audio_en_rel) : (p.audio_en_rel || p.audio_ko_rel);
  if (audRel) {
    audioEl.src = `/books/${encodeURIComponent(currentFolder)}/${audRel}?rev=${p.revision}`;
  }

  $('edTitleKo').value = p.title_ko;
  $('edTitleEn').value = p.title_en;
  $('edTextKo').value = p.text_ko;
  $('edTextEn').value = p.text_en;
  $('edStyle').value = p.art_style;

  const ex = currentBook.exports || {};
  const links = [];
  if (ex.standalone_html) links.push(`<a href="/books/${encodeURIComponent(currentFolder)}/${ex.standalone_html}" target="_blank">자립 HTML 동화책 열기</a>`);
  if (ex.print_pdf) links.push(`<a href="/books/${encodeURIComponent(currentFolder)}/${ex.print_pdf}" target="_blank">인쇄용 300DPI PDF</a>`);
  if (ex.coloring_pdf) links.push(`<a href="/books/${encodeURIComponent(currentFolder)}/${ex.coloring_pdf}" target="_blank">컬러링북 선화 PDF</a>`);
  if (ex.video_ko_mp4) links.push(`<a href="/books/${encodeURIComponent(currentFolder)}/${ex.video_ko_mp4}" target="_blank">읽어주는 MP4 영상</a>`);
  $('exportsBar').innerHTML = '<strong style="font-size:12px;">출판 산출물:</strong> ' + links.join(' ');
}

boot();
</script>
</body>
</html>
"""


def _active_compute_tier() -> str:
    return test_gpu_bridge_connectivity()["tier"]


def create_app(workspace_dir: Path) -> FastAPI:
    app = FastAPI(title="zzstorybook Studio (ZZ-OS [47])", version="2.0.0")

    @app.get("/", response_class=HTMLResponse)
    def index() -> str:
        return STUDIO_HTML

    @app.get("/favicon.ico")
    def favicon() -> HTMLResponse:
        return HTMLResponse(status_code=204, content="")

    @app.get("/api/meta")
    def api_meta() -> dict[str, Any]:
        bridge = test_gpu_bridge_connectivity()
        return {
            "version": "2.0.0",
            "active_compute_tier": bridge["tier"],
            "gpu_ready": bridge["ready"],
            "bridge_hint": bridge.get("hint", ""),
            "art_styles": ART_STYLES,
            "audience_levels": AUDIENCE_LEVELS,
        }

    @app.post("/api/bridge")
    def api_bridge(cfg: BridgeConfigRequest) -> dict[str, Any]:
        save_bridge_config({
            "primary_mode": cfg.primary_mode.strip() or "balanced",
            "modal_gpu_url": cfg.modal_gpu_url.strip(),
            "modal_tts_url": cfg.modal_tts_url.strip(),
            "hf_token": cfg.hf_token.strip(),
            "hf_model": cfg.hf_model.strip() or "black-forest-labs/FLUX.1-schnell",
            "colab_gpu_url": cfg.colab_gpu_url.strip(),
        })
        bridge = test_gpu_bridge_connectivity()
        return {"ok": True, "active_compute_tier": bridge["tier"], "gpu_ready": bridge["ready"]}

    @app.get("/api/books")
    def api_list_books() -> list[dict[str, Any]]:
        return _list_books(workspace_dir)

    @app.get("/api/books/{folder}")
    def api_get_book(folder: str) -> dict[str, Any]:
        book_dir = _resolve_book_dir(workspace_dir, folder)
        return load_book_manifest(book_dir).to_dict()

    @app.post("/api/books")
    async def api_create_book(
        topic: str = Form(...),
        art_style: str = Form("watercolor"),
        audience: str = Form("knowledge_edu"),
        language_mode: str = Form("bilingual"),
        page_count: int = Form(10),
        character_name: str = Form("루미 (Lumi)"),
        reference_image: UploadFile | None = File(None),
    ) -> JSONResponse:
        tmp_ref: Path | None = None
        try:
            if reference_image and reference_image.filename:
                suffix = Path(reference_image.filename).suffix or ".png"
                with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tf:
                    tf.write(await reference_image.read())
                    tmp_ref = Path(tf.name)
            book, book_dir = create_storybook_e2e(
                workspace_dir=workspace_dir,
                topic=topic,
                art_style=art_style,
                audience=audience,
                language_mode=language_mode,
                page_count=page_count,
                character_name=character_name,
                ref_image=tmp_ref,
                export_formats=["html", "pdf", "coloring_pdf"],
            )
            return JSONResponse({"folder": book_dir.name, "book": book.to_dict()})
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        finally:
            if tmp_ref and tmp_ref.is_file():
                tmp_ref.unlink(missing_ok=True)

    @app.post("/api/books/{folder}/pages/{page_number}")
    def api_edit_page(folder: str, page_number: int, req: PageEditRequest) -> dict[str, Any]:
        book_dir = _resolve_book_dir(workspace_dir, folder)
        try:
            book, report = edit_storybook_page_e2e(
                book_dir=book_dir,
                page_number=page_number,
                new_title_ko=req.title_ko,
                new_title_en=req.title_en,
                new_text_ko=req.text_ko,
                new_text_en=req.text_en,
                new_art_style=req.art_style,
                instruction=req.instruction,
            )
            return {"book": book.to_dict(), "report": report}
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @app.post("/api/books/{folder}/export")
    def api_export_book(folder: str, formats: str = "html,pdf,coloring_pdf,mp4") -> dict[str, Any]:
        book_dir = _resolve_book_dir(workspace_dir, folder)
        book = load_book_manifest(book_dir)
        fmts = [f.strip() for f in formats.split(",") if f.strip()]
        if "html" in fmts:
            export_standalone_html(book, book_dir)
        if "pdf" in fmts:
            export_print_pdf(book, book_dir, coloring=False)
        if "coloring_pdf" in fmts:
            export_print_pdf(book, book_dir, coloring=True)
        if "mp4" in fmts:
            export_narrated_mp4(book, book_dir, lang="ko" if book.language_mode != "en" else "en")
        save_book_manifest(book, book_dir)
        return {"exports": book.exports}

    @app.get("/books/{folder}/{asset_path:path}")
    def serve_book_asset(folder: str, asset_path: str) -> FileResponse:
        book_dir = _resolve_book_dir(workspace_dir, folder)
        target = (book_dir / asset_path).resolve()
        if not str(target).startswith(str(book_dir.resolve())) or not target.is_file():
            raise HTTPException(status_code=404, detail="Asset not found")
        return FileResponse(target)

    return app
