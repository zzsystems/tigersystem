#!/usr/bin/env python3
# -*- coding: utf-8 -*-
r"""
===============================================================================
ZZ-OS Official Module: /zzmdreader (StackEdit + Marp Local-First Windows App)
===============================================================================
Path : tigeros/zzos/zzmdreader/zzmdreader.py (100% Portable Local Engine)
Role : Double-click any .md file in Windows Explorer (or drag-drop / open folder)
       to view, split-edit (StackEdit 3-panel UX), save directly to disk, and
       present Marp slides (--- separator) in a fast frameless app window.
===============================================================================
"""
from __future__ import annotations

import argparse
import html
import json
import mimetypes
import os
import re
import shutil
import socket
import subprocess
import sys
import threading
import time
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any

HOST = "127.0.0.1"
DEFAULT_PORT = 47821
MD_EXTS = {".md", ".markdown", ".mdown", ".mkd", ".txt"}
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", ".next", "dist", "build"}

STATE_LOCK = threading.Lock()
APP_STATE: dict[str, Any] = {
    "active_dir": str(Path.home()),
    "active_file": "",
    "recent_files": [],
    "last_heartbeat": time.time(),
}


def scan_folder_tree(root_dir: str, max_depth: int = 3, max_files: int = 400) -> dict[str, Any]:
    root = Path(root_dir)
    if not root.exists() or not root.is_dir():
        return {"root": root_dir, "items": []}

    count = 0

    def walk(p: Path, depth: int) -> list[dict[str, Any]]:
        nonlocal count
        entries: list[dict[str, Any]] = []
        if depth > max_depth or count >= max_files:
            return entries
        try:
            children = sorted(p.iterdir(), key=lambda x: (not x.is_dir(), x.name.lower()))
        except OSError:
            return entries
        for ch in children:
            if count >= max_files:
                break
            if ch.is_dir():
                if ch.name in SKIP_DIRS or ch.name.startswith("."):
                    continue
                sub = walk(ch, depth + 1)
                if sub:
                    entries.append({
                        "type": "dir",
                        "name": ch.name,
                        "path": str(ch),
                        "children": sub,
                    })
            else:
                if ch.suffix.lower() in MD_EXTS:
                    count += 1
                    try:
                        st = ch.stat()
                        sz = st.st_size
                        mt = st.st_mtime
                    except OSError:
                        sz, mt = 0, 0
                    entries.append({
                        "type": "file",
                        "name": ch.name,
                        "path": str(ch),
                        "ext": ch.suffix.lower(),
                        "size": sz,
                        "mtime": mt,
                    })
        return entries

    return {"root": str(root), "name": root.name or str(root), "items": walk(root, 0), "count": count}


def open_native_file_dialog(mode: str = "file", init_dir: str = "") -> str:
    """Open native Windows file or folder dialog via tkinter."""
    try:
        import tkinter as tk
        from tkinter import filedialog
        root = tk.Tk()
        root.withdraw()
        root.attributes("-topmost", True)
        start = init_dir if (init_dir and os.path.isdir(init_dir)) else str(Path.home())
        if mode == "folder":
            res = filedialog.askdirectory(initialdir=start, title="ZZ MD Reader — 폴더째 열기")
        else:
            res = filedialog.askopenfilename(
                initialdir=start,
                title="ZZ MD Reader — 마크다운(.md) 파일 열기",
                filetypes=[("Markdown Files", "*.md *.markdown *.mkd *.txt"), ("All Files", "*.*")],
            )
        root.destroy()
        return res or ""
    except Exception:
        return ""


def find_browser_exe() -> str | None:
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe"),
    ]
    for c in candidates:
        if os.path.isfile(c):
            return c
    return shutil.which("msedge") or shutil.which("chrome")


def is_server_alive(port: int = DEFAULT_PORT) -> bool:
    try:
        with urllib.request.urlopen(f"http://{HOST}:{port}/api/ping", timeout=0.6) as resp:
            return resp.status == 200
    except Exception:
        return False


def launch_app_window(url: str) -> None:
    exe = find_browser_exe()
    if exe:
        profile_dir = os.path.join(os.path.expanduser("~"), ".zzmdreader_profile")
        os.makedirs(profile_dir, exist_ok=True)
        subprocess.Popen(
            [
                exe,
                f"--app={url}",
                f"--user-data-dir={profile_dir}",
                "--window-size=1420,880",
                "--no-first-run",
                "--no-default-browser-check",
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            creationflags=getattr(subprocess, "DETACHED_PROCESS", 0),
        )
    else:
        import webbrowser
        webbrowser.open(url)


# =============================================================================
# STACKEDIT + MARP LOCAL-FIRST UI (ZERO EXTERNAL CDN REQUIRED!)
# =============================================================================
UI_HTML = r'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%232563EB'/%3E%3Ctext x='50%25' y='55%25' dominant-baseline='middle' text-anchor='middle' font-family='Segoe UI,Arial' font-weight='900' font-size='28' fill='white'%3EMD%3C/text%3E%3C/svg%3E">
<title>ZZ MD Reader — Local StackEdit + Marp Studio</title>
<style>
  :root {
    --bg: #FFFFFF; --bg-panel: #F3F4F6; --bg-toolbar: #2C2C2C; --bg-editor: #FAFAFA;
    --border: #E2E6EC; --text: #1E293B; --text-muted: #64748B; --accent: #2563EB;
    --accent-soft: rgba(37,99,235,0.12); --code-bg: #F1F5F9; --quote-bg: #F8FAFC;
    --slide-bg: #FFFFFF; --slide-shadow: 0 18px 50px rgba(15,23,42,0.16);
  }
  [data-theme="dark"] {
    --bg: #0F172A; --bg-panel: #131C31; --bg-toolbar: #0B1120; --bg-editor: #0B1220;
    --border: #26334D; --text: #E2E8F0; --text-muted: #94A3B8; --accent: #38BDF8;
    --accent-soft: rgba(56,189,248,0.16); --code-bg: #1E293B; --quote-bg: #172136;
    --slide-bg: #111B2E; --slide-shadow: 0 22px 55px rgba(0,0,0,0.65);
  }
  [data-theme="sepia"] {
    --bg: #FBF6EC; --bg-panel: #F2E9D8; --bg-toolbar: #3A3228; --bg-editor: #F7F0E2;
    --border: #DFD3BC; --text: #3B2F23; --text-muted: #7C6B57; --accent: #B45309;
    --accent-soft: rgba(180,83,9,0.14); --code-bg: #EFE5D1; --quote-bg: #F5ECD9;
    --slide-bg: #FFFBF2; --slide-shadow: 0 16px 40px rgba(59,47,35,0.15);
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body { width: 100%; height: 100%; overflow: hidden; font-family: 'Malgun Gothic','Segoe UI',-apple-system,sans-serif; background: var(--bg); color: var(--text); }

  /* LAYOUT: STACKEDIT 3-PANEL SHELL */
  .app { display: flex; flex-direction: column; width: 100%; height: 100%; }

  /* TOP TOOLBAR (STACKEDIT DARK BAR) */
  .toolbar {
    height: 44px; background: var(--bg-toolbar); color: #F1F5F9;
    display: flex; align-items: center; justify-content: space-between; gap: 8px;
    padding: 0 10px; border-bottom: 1px solid rgba(255,255,255,0.08); flex-shrink: 0;
  }
  .tb-group { display: flex; align-items: center; gap: 4px; }
  .tb-btn {
    background: transparent; color: #CBD5E1; border: 1px solid transparent;
    border-radius: 6px; padding: 5px 8px; font-size: 12px; font-weight: 800;
    cursor: pointer; display: inline-flex; align-items: center; gap: 4px; white-space: nowrap;
  }
  .tb-btn:hover { background: rgba(255,255,255,0.11); color: #FFF; }
  .tb-btn.active { background: #2563EB; color: #FFF; }
  .tb-btn.primary { background: linear-gradient(135deg,#0EA5E9,#2563EB); color: #FFF; }
  .tb-btn.save-dirty { background: #F59E0B; color: #180A00; }
  .tb-sep { width: 1px; height: 20px; background: rgba(255,255,255,0.16); margin: 0 3px; }
  .doc-title-wrap { display: flex; align-items: center; gap: 8px; min-width: 0; flex: 1; justify-content: center; }
  .doc-title {
    font-size: 13.5px; font-weight: 900; color: #FFF; max-width: 340px;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }
  .status-pill {
    font-size: 10.5px; font-weight: 800; padding: 2px 8px; border-radius: 999px;
    background: rgba(16,185,129,0.22); color: #6EE7B7; border: 1px solid rgba(16,185,129,0.45);
    white-space: nowrap;
  }
  .status-pill.dirty { background: rgba(245,158,11,0.25); color: #FDE68A; border-color: #F59E0B; }

  /* MAIN 3-COLUMN WORKSPACE */
  .main { display: flex; flex: 1; min-height: 0; position: relative; }

  /* LEFT FILE EXPLORER (STACKEDIT STYLE) */
  .left-bar {
    width: 265px; background: var(--bg-panel); border-right: 1px solid var(--border);
    display: flex; flex-direction: column; flex-shrink: 0; transition: margin-left 0.16s ease;
  }
  .left-bar.hidden { margin-left: -265px; }
  .side-top {
    padding: 8px; border-bottom: 1px solid var(--border); display: flex; flex-direction: column; gap: 6px;
  }
  .side-actions { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 4px; }
  .sbtn {
    background: var(--bg); color: var(--text); border: 1px solid var(--border);
    border-radius: 6px; padding: 5px 4px; font-size: 10.8px; font-weight: 800; cursor: pointer; text-align: center;
  }
  .sbtn:hover { border-color: var(--accent); color: var(--accent); }
  .search-inp {
    width: 100%; background: var(--bg); color: var(--text); border: 1px solid var(--border);
    border-radius: 6px; padding: 5px 8px; font-size: 11.5px; outline: none;
  }
  .search-inp:focus { border-color: var(--accent); }
  .cur-folder {
    font-size: 10px; color: var(--text-muted); font-family: 'Consolas',monospace;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis; padding: 0 2px;
  }
  .tree-wrap { flex: 1; overflow-y: auto; padding: 6px 4px; }
  .tree-dir-hdr {
    display: flex; align-items: center; gap: 5px; padding: 5px 8px; font-size: 11.5px; font-weight: 800;
    color: var(--text-muted); cursor: pointer; border-radius: 6px;
  }
  .tree-dir-hdr:hover { background: var(--accent-soft); color: var(--text); }
  .tree-children { padding-left: 12px; }
  .tree-children.collapsed { display: none; }
  .tree-file {
    display: flex; align-items: center; justify-content: space-between; gap: 6px;
    padding: 6px 9px; border-radius: 6px; font-size: 12px; font-weight: 600;
    color: var(--text); cursor: pointer; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
  }
  .tree-file:hover { background: var(--accent-soft); }
  .tree-file.active { background: var(--accent); color: #FFF; font-weight: 800; }
  .tree-file .fn { overflow: hidden; text-overflow: ellipsis; }

  /* CENTER EDITOR + PREVIEW + MARP SLIDES */
  .center { flex: 1; display: flex; min-width: 0; position: relative; background: var(--bg); }
  .editor-pane {
    flex: 1; display: flex; flex-direction: column; min-width: 0;
    border-right: 1px solid var(--border); background: var(--bg-editor);
  }
  .editor-pane.hide { display: none; }
  #mdEditor {
    flex: 1; width: 100%; border: none; outline: none; resize: none;
    background: transparent; color: var(--text);
    font-family: 'Cascadia Code','Consolas','Malgun Gothic',monospace;
    font-size: 14px; line-height: 1.72; padding: 56px 32px 60px; tab-size: 2;
  }
  .preview-pane {
    flex: 1; overflow-y: auto; padding: 56px 40px 80px; min-width: 0; background: var(--bg);
  }
  .preview-pane.hide { display: none; }
  .preview-inner { max-width: 860px; margin: 0 auto; font-size: var(--md-font, 15.5px); line-height: 1.78; }

  /* FLOATING CENTER VIEW-MODE SWITCHER (EXACT STACKEDIT SIGNATURE!) */
  .mid-pill {
    position: absolute; top: 14px; left: 50%; transform: translateX(-50%); z-index: 20;
    display: flex; gap: 3px; background: var(--bg-panel); border: 1px solid var(--border);
    border-radius: 999px; padding: 3px 5px; box-shadow: 0 6px 20px rgba(0,0,0,0.12);
  }
  .mp-btn {
    border: none; background: transparent; color: var(--text-muted); border-radius: 999px;
    padding: 4px 10px; font-size: 11px; font-weight: 800; cursor: pointer;
  }
  .mp-btn:hover { color: var(--text); }
  .mp-btn.active { background: var(--accent); color: #FFF; }

  /* MARP SLIDE DECK STAGE */
  .marp-stage {
    flex: 1; display: none; flex-direction: column; align-items: center; justify-content: center;
    background: radial-gradient(circle at 50% 25%, rgba(37,99,235,0.08), var(--bg-panel));
    padding: 58px 28px 22px; gap: 14px; overflow: hidden;
  }
  .marp-stage.show { display: flex; }
  .marp-slide {
    width: min(1060px, 92%); aspect-ratio: 16/9; max-height: calc(100vh - 155px);
    background: var(--slide-bg); border: 1px solid var(--border); border-radius: 16px;
    box-shadow: var(--slide-shadow); padding: 44px 56px; overflow-y: auto;
    display: flex; flex-direction: column; justify-content: center; position: relative;
  }
  .marp-slide-num {
    position: absolute; bottom: 16px; right: 24px; font-size: 12px; font-weight: 900;
    color: var(--text-muted); font-family: 'Consolas',monospace;
  }
  .marp-nav { display: flex; align-items: center; gap: 10px; }
  .marp-nav button {
    background: var(--bg); color: var(--text); border: 1px solid var(--border);
    border-radius: 8px; padding: 6px 14px; font-size: 12px; font-weight: 800; cursor: pointer;
  }
  .marp-nav button:hover { border-color: var(--accent); color: var(--accent); }

  /* RIGHT MENU & TOC SIDEBAR (STACKEDIT STYLE) */
  .right-bar {
    width: 268px; background: var(--bg-panel); border-left: 1px solid var(--border);
    display: flex; flex-direction: column; flex-shrink: 0; transition: margin-right 0.16s ease;
    overflow-y: auto; padding: 10px; gap: 10px;
  }
  .right-bar.hidden { margin-right: -268px; }
  .rcard {
    background: var(--bg); border: 1px solid var(--border); border-radius: 10px; padding: 10px;
    display: flex; flex-direction: column; gap: 6px;
  }
  .rcard h4 { font-size: 11px; font-weight: 900; color: var(--accent); text-transform: uppercase; letter-spacing: 0.4px; }
  .toc-list { display: flex; flex-direction: column; gap: 3px; max-height: 290px; overflow-y: auto; }
  .toc-item {
    font-size: 11.8px; color: var(--text); text-decoration: none; padding: 3px 6px; border-radius: 5px;
    white-space: nowrap; overflow: hidden; text-overflow: ellipsis; cursor: pointer;
  }
  .toc-item:hover { background: var(--accent-soft); color: var(--accent); }
  .toc-h2 { padding-left: 14px; font-size: 11.3px; }
  .toc-h3 { padding-left: 24px; font-size: 10.8px; color: var(--text-muted); }
  .drop-box {
    border: 1.8px dashed var(--accent); border-radius: 10px; padding: 12px 8px; text-align: center;
    background: var(--accent-soft); font-size: 11.2px; font-weight: 800; color: var(--accent); cursor: pointer;
  }
  .meta-row { display: flex; justify-content: space-between; font-size: 11px; color: var(--text-muted); }
  .meta-row b { color: var(--text); font-family: 'Consolas',monospace; }

  /* MARKDOWN TYPOGRAPHY */
  .md-body h1 { font-size: 2.0em; font-weight: 900; margin: 0.4em 0 0.55em; padding-bottom: 0.25em; border-bottom: 2px solid var(--border); line-height: 1.28; }
  .md-body h2 { font-size: 1.48em; font-weight: 900; margin: 1.25em 0 0.5em; padding-bottom: 0.2em; border-bottom: 1px solid var(--border); line-height: 1.32; }
  .md-body h3 { font-size: 1.18em; font-weight: 800; margin: 1.05em 0 0.4em; }
  .md-body p { margin: 0.65em 0; }
  .md-body ul, .md-body ol { margin: 0.6em 0 0.6em 1.6em; }
  .md-body li { margin: 0.28em 0; }
  .md-body a { color: var(--accent); text-decoration: none; font-weight: 700; }
  .md-body a:hover { text-decoration: underline; }
  .md-body blockquote {
    border-left: 4px solid var(--accent); background: var(--quote-bg);
    padding: 10px 14px; margin: 0.9em 0; border-radius: 0 8px 8px 0; color: var(--text-muted);
  }
  .md-body blockquote.alert-NOTE { border-color: #2563EB; }
  .md-body blockquote.alert-TIP { border-color: #10B981; }
  .md-body blockquote.alert-IMPORTANT { border-color: #8B5CF6; }
  .md-body blockquote.alert-WARNING { border-color: #F59E0B; }
  .md-body blockquote.alert-CAUTION { border-color: #EF4444; }
  .md-body code {
    font-family: 'Cascadia Code','Consolas',monospace; font-size: 0.88em;
    background: var(--code-bg); padding: 2px 5px; border-radius: 4px;
  }
  .md-body pre {
    background: #0F172A; color: #E2E8F0; padding: 14px 16px; border-radius: 10px;
    overflow-x: auto; margin: 0.9em 0; position: relative; border: 1px solid rgba(148,163,184,0.2);
  }
  .md-body pre code { background: transparent; color: inherit; padding: 0; font-size: 0.88em; line-height: 1.55; }
  .md-body table { width: 100%; border-collapse: collapse; margin: 1em 0; font-size: 0.92em; }
  .md-body th, .md-body td { border: 1px solid var(--border); padding: 8px 11px; text-align: left; }
  .md-body th { background: var(--bg-panel); font-weight: 800; }
  .md-body tr:nth-child(even) td { background: rgba(148,163,184,0.06); }
  .md-body hr { border: none; border-top: 2px solid var(--border); margin: 1.4em 0; }
  .md-body img { max-width: 100%; border-radius: 10px; box-shadow: 0 6px 20px rgba(0,0,0,0.12); margin: 0.6em 0; }
  .md-body .mermaid-box {
    background: var(--bg-panel); border: 1px solid var(--border); border-radius: 10px;
    padding: 12px; margin: 0.9em 0; overflow-x: auto; text-align: center;
  }

  /* GLOBAL DRAG OVERLAY */
  .drag-overlay {
    position: fixed; inset: 0; z-index: 99; display: none; align-items: center; justify-content: center;
    background: rgba(15,23,42,0.78); backdrop-filter: blur(6px);
  }
  .drag-overlay.show { display: flex; }
  .drag-card {
    border: 3px dashed #38BDF8; border-radius: 20px; padding: 48px 64px; text-align: center;
    background: rgba(15,23,42,0.94); color: #FFF;
  }
  .drag-card h2 { font-size: 24px; margin-bottom: 8px; color: #38BDF8; }

  @media print {
    .toolbar, .left-bar, .right-bar, .mid-pill, .editor-pane, .marp-nav { display: none !important; }
    .preview-pane { display: block !important; overflow: visible !important; padding: 0 !important; }
    .marp-stage.show { display: block !important; padding: 0 !important; background: #FFF !important; }
    .marp-slide { box-shadow: none !important; border: none !important; width: 100% !important; max-height: none !important; }
  }
</style>
</head>
<body>
<div class="app">
  <!-- TOP STACKEDIT TOOLBAR -->
  <header class="toolbar">
    <div class="tb-group">
      <button class="tb-btn" id="btnToggleLeft" title="파일 탐색기 열기/닫기">📁</button>
      <div class="tb-sep"></div>
      <button class="tb-btn" onclick="wrapSel('**','**')" title="굵게"><b>B</b></button>
      <button class="tb-btn" onclick="wrapSel('*','*')" title="기울임"><i>I</i></button>
      <button class="tb-btn" onclick="insertLine('## ')" title="제목">H</button>
      <button class="tb-btn" onclick="wrapSel('~~','~~')" title="취소선"><s>S</s></button>
      <button class="tb-btn" onclick="insertLine('- ')" title="목록">• 목록</button>
      <button class="tb-btn" onclick="insertSnippet('\n| 항목 | 내용 |\n|---|---|\n| A | B |\n')" title="표">표</button>
      <button class="tb-btn" onclick="insertSnippet('\n```python\n# code\n```\n')" title="코드">{ }</button>
      <button class="tb-btn" onclick="insertSnippet('\n---\n\n# 새 슬라이드\n')" title="Marp 슬라이드 구분선">--- 슬라이드</button>
    </div>

    <div class="doc-title-wrap">
      <span class="doc-title" id="docTitle">ZZ MD Reader</span>
      <span class="status-pill" id="saveStatus">저장됨</span>
    </div>

    <div class="tb-group">
      <button class="tb-btn primary" id="btnSave" onclick="saveCurrentFile()" title="로컬 원본 파일 저장 (Ctrl+S)">💾 저장</button>
      <button class="tb-btn" onclick="cycleTheme()" id="btnTheme" title="테마 전환">☀️ 라이트</button>
      <button class="tb-btn" onclick="adjustFont(1)" title="글자 크게">A+</button>
      <button class="tb-btn" onclick="adjustFont(-1)" title="글자 작게">A-</button>
      <button class="tb-btn" onclick="exportHtml()" title="단일 HTML 내보내기">📤 HTML</button>
      <button class="tb-btn" onclick="window.print()" title="PDF 인쇄 / 저장">🖨️ PDF</button>
      <button class="tb-btn" id="btnToggleRight" title="목차·메뉴 열기/닫기">☰ MENU</button>
    </div>
  </header>

  <div class="main">
    <!-- LEFT FILE TREE (LOCAL WINDOWS FOLDER!) -->
    <aside class="left-bar" id="leftBar">
      <div class="side-top">
        <div class="side-actions">
          <button class="sbtn" onclick="pickLocalFile()" title="로컬 .md 파일 선택">📂 파일열기</button>
          <button class="sbtn" onclick="pickLocalFolder()" title="로컬 폴더째 열기">📁 폴더열기</button>
          <button class="sbtn" onclick="createNewFile()" title="현재 폴더에 새 .md 생성">➕ 새파일</button>
        </div>
        <input class="search-inp" id="treeSearch" placeholder="🔍 폴더 내 .md 파일 검색..." oninput="renderTree()">
        <div class="cur-folder" id="curFolderLbl">폴더 선택 대기</div>
      </div>
      <div class="tree-wrap" id="treeWrap"></div>
    </aside>

    <!-- CENTER WORKSPACE -->
    <section class="center">
      <!-- STACKEDIT FLOATING MODE SWITCHER -->
      <div class="mid-pill">
        <button class="mp-btn active" id="vmPreview" onclick="setViewMode('preview')">📖 리더</button>
        <button class="mp-btn" id="vmSplit" onclick="setViewMode('split')">◫ 분할편집</button>
        <button class="mp-btn" id="vmEdit" onclick="setViewMode('edit')">✍️ 에디터</button>
        <button class="mp-btn" id="vmMarp" onclick="setViewMode('marp')">🎞️ Marp 슬라이드</button>
      </div>

      <div class="editor-pane hide" id="editorPane">
        <textarea id="mdEditor" spellcheck="false" placeholder="여기에 마크다운을 작성하거나 .md 파일을 창으로 드래그앤드롭하세요..."></textarea>
      </div>

      <div class="preview-pane" id="previewPane">
        <article class="preview-inner md-body" id="mdPreview"></article>
      </div>

      <div class="marp-stage" id="marpStage">
        <div class="marp-slide md-body" id="marpSlide"></div>
        <div class="marp-nav">
          <button onclick="stepSlide(-1)">◀ 이전 (←)</button>
          <span id="marpCounter" style="font-weight:900;font-size:12.5px;font-family:Consolas,monospace;">1 / 1</span>
          <button onclick="stepSlide(1)">다음 (→) ▶</button>
          <button onclick="toggleFullscreen()">⛶ 전체화면 (F11)</button>
        </div>
      </div>
    </section>

    <!-- RIGHT MENU & TOC -->
    <aside class="right-bar" id="rightBar">
      <label class="drop-box">
        📥 .md 파일째 끌어다 놓기 / 클릭 업로드
        <input type="file" id="fileDropInput" accept=".md,.markdown,.txt" multiple style="display:none">
      </label>

      <div class="rcard">
        <h4>📑 목차 (Table of Contents)</h4>
        <div class="toc-list" id="tocList"><span style="font-size:11px;color:var(--text-muted)">헤딩(#)이 여기에 표시됩니다</span></div>
      </div>

      <div class="rcard">
        <h4>📄 로컬 파일 정보</h4>
        <div class="meta-row"><span>단어 / 글자</span><b id="statWords">0 / 0</b></div>
        <div class="meta-row"><span>줄 / 슬라이드</span><b id="statLines">0 / 1장</b></div>
        <div class="meta-row"><span>자동 새로고침</span><b style="color:#10B981">ON (2초)</b></div>
        <div id="fullPathBox" style="font-size:9.8px;color:var(--text-muted);font-family:Consolas,monospace;word-break:break-all;margin-top:2px;"></div>
        <button class="sbtn" onclick="revealInExplorer()" style="margin-top:4px;">🗂️ 탐색기에서 위치 열기</button>
      </div>
    </aside>
  </div>
</div>

<!-- FULL-WINDOW DRAG & DROP OVERLAY -->
<div class="drag-overlay" id="dragOverlay">
  <div class="drag-card">
    <h2>📥 여기에 .md 파일을 놓으세요!</h2>
    <p style="color:#CBD5E1">StackEdit에서 안 되던 로컬 파일째 바로 열기 · 즉시 리더/분할편집/Marp 슬라이드 전환</p>
  </div>
</div>

<script>
const state = {
  viewMode: 'preview', // preview | split | edit | marp
  theme: localStorage.getItem('zzmd_theme') || 'light',
  fontSize: Number(localStorage.getItem('zzmd_font') || 15.5),
  curPath: '',
  curDir: '',
  curMtime: 0,
  dirty: false,
  tree: null,
  slides: [''],
  slideIdx: 0,
};

const editor = document.getElementById('mdEditor');
const preview = document.getElementById('mdPreview');

function applyTheme() {
  document.documentElement.dataset.theme = state.theme;
  const lbl = { light: '☀️ 라이트', dark: '🌙 다크', sepia: '📜 세피아' }[state.theme];
  document.getElementById('btnTheme').textContent = lbl;
  localStorage.setItem('zzmd_theme', state.theme);
}
function cycleTheme() {
  const order = ['light', 'dark', 'sepia'];
  state.theme = order[(order.indexOf(state.theme) + 1) % order.length];
  applyTheme();
}
function adjustFont(d) {
  state.fontSize = Math.max(12, Math.min(24, state.fontSize + d));
  document.documentElement.style.setProperty('--md-font', state.fontSize + 'px');
  localStorage.setItem('zzmd_font', String(state.fontSize));
}
applyTheme(); adjustFont(0);

document.getElementById('btnToggleLeft').onclick = () => document.getElementById('leftBar').classList.toggle('hidden');
document.getElementById('btnToggleRight').onclick = () => document.getElementById('rightBar').classList.toggle('hidden');

function setViewMode(m) {
  state.viewMode = m;
  ['preview','split','edit','marp'].forEach(k => document.getElementById('vm' + k[0].toUpperCase() + k.slice(1)).classList.toggle('active', k === m));
  document.getElementById('editorPane').classList.toggle('hide', m === 'preview' || m === 'marp');
  document.getElementById('previewPane').classList.toggle('hide', m === 'edit' || m === 'marp');
  document.getElementById('marpStage').classList.toggle('show', m === 'marp');
  if (m === 'marp') renderMarpSlide();
}

function setDirty(flag) {
  state.dirty = flag;
  const st = document.getElementById('saveStatus');
  const sb = document.getElementById('btnSave');
  st.textContent = flag ? '● 수정됨' : '저장됨';
  st.classList.toggle('dirty', flag);
  sb.classList.toggle('save-dirty', flag);
}

// =========================================================================
// FAST ZERO-DEPENDENCY GFM + CALLOUT + LOCAL IMAGE + MARP MARKDOWN RENDERER
// =========================================================================
function esc(s) { return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }

function resolveImgSrc(rawUrl) {
  if (!rawUrl) return '';
  if (/^(https?:|data:|blob:)/i.test(rawUrl)) return rawUrl;
  let clean = rawUrl.trim();
  if (/^file:\/\//i.test(clean)) {
    clean = decodeURIComponent(clean.replace(/^file:\/\/\/?/i, '')).replace(/\//g, '\\');
    return '/api/asset?abs=' + encodeURIComponent(clean);
  }
  if (/^[a-zA-Z]:[\\/]/.test(clean)) {
    return '/api/asset?abs=' + encodeURIComponent(clean);
  }
  return '/api/asset?base=' + encodeURIComponent(state.curDir || '') + '&rel=' + encodeURIComponent(clean);
}

function inlineMd(text) {
  let s = esc(text);
  // Inline code first (protect content)
  const codes = [];
  s = s.replace(/`([^`]+)`/g, (_, c) => { codes.push(`<code>${c}</code>`); return `\x00C${codes.length-1}\x00`; });
  // Images
  s = s.replace(/!\[([^\]]*)\]\(([^)]+)\)/g, (_, alt, url) => `<img src="${resolveImgSrc(url)}" alt="${alt}">`);
  // Links (including local file:/// links!)
  s = s.replace(/\[([^\]]+)\]\(([^)]+)\)/g, (_, txt, url) => {
    if (/\.md(#.*)?$/i.test(url) && !/^https?:/i.test(url)) {
      const target = url.replace(/^file:\/\/\/?/i, '');
      return `<a href="#" onclick="openRelativeMd('${encodeURIComponent(target)}');return false;">${txt}</a>`;
    }
    return `<a href="${url}" target="_blank" rel="noopener">${txt}</a>`;
  });
  s = s.replace(/\*\*\*([^*]+)\*\*\*/g, '<strong><em>$1</em></strong>');
  s = s.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>');
  s = s.replace(/__([^_]+)__/g, '<strong>$1</strong>');
  s = s.replace(/\*([^*\n]+)\*/g, '<em>$1</em>');
  s = s.replace(/~~([^~]+)~~/g, '<del>$1</del>');
  s = s.replace(/\x00C(\d+)\x00/g, (_, i) => codes[Number(i)]);
  return s;
}

function renderMarkdown(raw) {
  // Strip optional YAML frontmatter (Marp / Obsidian / Skill SKILL.md)
  let src = raw.replace(/\r\n/g, '\n');
  let frontHtml = '';
  const fm = src.match(/^---\n([\s\S]*?)\n---\n/);
  if (fm) {
    src = src.slice(fm[0].length);
    const kv = fm[1].split('\n').filter(l => l.includes(':')).map(l => `<code>${esc(l.trim())}</code>`).join(' ');
    if (kv) frontHtml = `<div style="margin-bottom:14px;padding:8px 12px;border-radius:8px;background:var(--bg-panel);border:1px solid var(--border);font-size:11.5px;display:flex;flex-wrap:wrap;gap:6px;">${kv}</div>`;
  }

  const lines = src.split('\n');
  let out = frontHtml;
  const toc = [];
  let i = 0;

  while (i < lines.length) {
    const line = lines[i];

    // Fenced code / Mermaid block
    const fence = line.match(/^(`{3,}|~{3,})\s*(\w*)/);
    if (fence) {
      const delim = fence[1], lang = (fence[2] || '').toLowerCase();
      let buf = []; i++;
      while (i < lines.length && !lines[i].startsWith(delim)) { buf.push(lines[i]); i++; }
      i++;
      if (lang === 'mermaid') {
        out += `<div class="mermaid-box"><div style="font-size:10.5px;font-weight:900;color:var(--accent);margin-bottom:6px;">MERMAID DIAGRAM</div><pre style="margin:0;text-align:left"><code>${esc(buf.join('\n'))}</code></pre></div>`;
      } else {
        out += `<pre><code class="lang-${lang}">${esc(buf.join('\n'))}</code></pre>`;
      }
      continue;
    }

    // Horizontal rule
    if (/^\s*(---|\*\*\*|___)\s*$/.test(line)) { out += '<hr>'; i++; continue; }

    // Heading
    const hm = line.match(/^(#{1,6})\s+(.*)$/);
    if (hm) {
      const lvl = hm[1].length, txt = hm[2].trim();
      const id = 'hd_' + toc.length;
      if (lvl <= 3) toc.push({ lvl, txt: txt.replace(/[`*_~]/g, ''), id });
      out += `<h${lvl} id="${id}">${inlineMd(txt)}</h${lvl}>`;
      i++; continue;
    }

    // Table
    if (line.includes('|') && i + 1 < lines.length && /^\s*\|?\s*:?-{1,}:?\s*(\|\s*:?-{1,}:?\s*)+\|?\s*$/.test(lines[i+1])) {
      const parseRow = r => r.trim().replace(/^\||\|$/g, '').split('|').map(c => c.trim());
      const headers = parseRow(line);
      i += 2;
      let rows = [];
      while (i < lines.length && lines[i].includes('|') && lines[i].trim() !== '') { rows.push(parseRow(lines[i])); i++; }
      out += '<table><thead><tr>' + headers.map(h => `<th>${inlineMd(h)}</th>`).join('') + '</tr></thead><tbody>'
          + rows.map(r => '<tr>' + r.map(c => `<td>${inlineMd(c)}</td>`).join('') + '</tr>').join('') + '</tbody></table>';
      continue;
    }

    // Blockquote & GitHub Alert [!NOTE] / [!TIP] / [!WARNING]
    if (/^\s*>\s?/.test(line)) {
      let bq = [];
      while (i < lines.length && /^\s*>\s?/.test(lines[i])) { bq.push(lines[i].replace(/^\s*>\s?/, '')); i++; }
      let cls = '';
      const am = bq[0].match(/^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]/i);
      if (am) { cls = 'alert-' + am[1].toUpperCase(); bq[0] = `**${am[1].toUpperCase()}** ` + bq[0].slice(am[0].length); }
      out += `<blockquote class="${cls}">${bq.map(l => inlineMd(l)).join('<br>')}</blockquote>`;
      continue;
    }

    // Unordered / Task List
    if (/^\s*[-*+]\s+/.test(line)) {
      out += '<ul>';
      while (i < lines.length && /^\s*[-*+]\s+/.test(lines[i])) {
        let item = lines[i].replace(/^\s*[-*+]\s+/, '');
        if (/^\[x\]\s+/i.test(item)) item = '✅ ' + item.slice(4);
        else if (/^\[\s\]\s+/.test(item)) item = '⬜ ' + item.slice(4);
        out += `<li>${inlineMd(item)}</li>`;
        i++;
      }
      out += '</ul>'; continue;
    }

    // Ordered List
    if (/^\s*\d+\.\s+/.test(line)) {
      out += '<ol>';
      while (i < lines.length && /^\s*\d+\.\s+/.test(lines[i])) {
        out += `<li>${inlineMd(lines[i].replace(/^\s*\d+\.\s+/, ''))}</li>`;
        i++;
      }
      out += '</ol>'; continue;
    }

    // Blank line
    if (line.trim() === '') { i++; continue; }

    // Paragraph
    let para = [];
    while (i < lines.length && lines[i].trim() !== '' && !/^(#{1,6}\s|```|~~~|\s*>\s?|\s*[-*+]\s|\s*\d+\.\s|\s*---\s*$)/.test(lines[i])) {
      para.push(lines[i]); i++;
    }
    out += `<p>${para.map(l => inlineMd(l)).join('<br>')}</p>`;
  }
  return { html: out, toc };
}

function splitMarpSlides(raw) {
  let src = raw.replace(/\r\n/g, '\n');
  src = src.replace(/^---\n[\s\S]*?\n---\n/, '');
  const parts = src.split(/\n---+\n/).map(s => s.trim()).filter(Boolean);
  return parts.length ? parts : [raw];
}

function renderAll() {
  const raw = editor.value;
  const { html, toc } = renderMarkdown(raw);
  preview.innerHTML = html;

  // TOC
  const tocEl = document.getElementById('tocList');
  tocEl.innerHTML = toc.length
    ? toc.map(h => `<div class="toc-item toc-h${h.lvl}" onclick="scrollToHeading('${h.id}')">${esc(h.txt)}</div>`).join('')
    : '<span style="font-size:11px;color:var(--text-muted)">목차 없음</span>';

  // Marp slides
  state.slides = splitMarpSlides(raw);
  state.slideIdx = Math.min(state.slideIdx, state.slides.length - 1);
  if (state.viewMode === 'marp') renderMarpSlide();

  // Stats
  const words = raw.trim() ? raw.trim().split(/\s+/).length : 0;
  const lines = raw.split('\n').length;
  document.getElementById('statWords').textContent = `${words} / ${raw.length}`;
  document.getElementById('statLines').textContent = `${lines}줄 / ${state.slides.length}장`;
}

function scrollToHeading(id) {
  if (state.viewMode === 'marp' || state.viewMode === 'edit') setViewMode('preview');
  const el = document.getElementById(id);
  if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function renderMarpSlide() {
  const s = state.slides[state.slideIdx] || '';
  const { html } = renderMarkdown(s);
  document.getElementById('marpSlide').innerHTML = html + `<div class="marp-slide-num">${state.slideIdx + 1} / ${state.slides.length}</div>`;
  document.getElementById('marpCounter').textContent = `${state.slideIdx + 1} / ${state.slides.length}`;
}
function stepSlide(d) {
  state.slideIdx = Math.max(0, Math.min(state.slides.length - 1, state.slideIdx + d));
  renderMarpSlide();
}
function toggleFullscreen() {
  if (!document.fullscreenElement) document.documentElement.requestFullscreen().catch(()=>{});
  else document.exitFullscreen().catch(()=>{});
}

// Formatting helpers
function wrapSel(pre, post) {
  if (state.viewMode === 'preview') setViewMode('split');
  const s = editor.selectionStart, e = editor.selectionEnd;
  const sel = editor.value.slice(s, e) || '텍스트';
  editor.setRangeText(pre + sel + post, s, e, 'select');
  editor.focus(); setDirty(true); renderAll();
}
function insertLine(prefix) {
  if (state.viewMode === 'preview') setViewMode('split');
  const s = editor.selectionStart;
  editor.setRangeText('\n' + prefix, s, s, 'end');
  editor.focus(); setDirty(true); renderAll();
}
function insertSnippet(snip) {
  if (state.viewMode === 'preview') setViewMode('split');
  const s = editor.selectionStart;
  editor.setRangeText(snip, s, s, 'end');
  editor.focus(); setDirty(true); renderAll();
}

editor.addEventListener('input', () => { setDirty(true); renderAll(); });
// Scroll sync in Split mode
editor.addEventListener('scroll', () => {
  if (state.viewMode !== 'split') return;
  const ratio = editor.scrollTop / Math.max(1, editor.scrollHeight - editor.clientHeight);
  const pp = document.getElementById('previewPane');
  pp.scrollTop = ratio * (pp.scrollHeight - pp.clientHeight);
});

// =========================================================================
// LOCAL DISK API (OPEN FILE, OPEN FOLDER, SAVE, NEW, DRAG-DROP, HOT-RELOAD)
// =========================================================================
async function loadTree(dirPath) {
  const r = await fetch('/api/tree?dir=' + encodeURIComponent(dirPath));
  const data = await r.json();
  state.tree = data; state.curDir = data.root;
  document.getElementById('curFolderLbl').textContent = data.root;
  renderTree();
}

function renderTree() {
  const wrap = document.getElementById('treeWrap');
  const q = (document.getElementById('treeSearch').value || '').trim().toLowerCase();
  if (!state.tree || !state.tree.items.length) {
    wrap.innerHTML = '<div style="padding:14px;font-size:11.5px;color:var(--text-muted);text-align:center;">이 폴더에 .md 파일이 없습니다.<br>📂 파일열기 또는 드래그앤드롭!</div>';
    return;
  }
  function buildNodes(items) {
    let html = '';
    for (const it of items) {
      if (it.type === 'dir') {
        const inner = buildNodes(it.children);
        if (q && !inner) continue;
        html += `<div><div class="tree-dir-hdr" onclick="this.nextElementSibling.classList.toggle('collapsed')">▾ 📁 ${esc(it.name)}</div><div class="tree-children">${inner}</div></div>`;
      } else {
        if (q && !it.name.toLowerCase().includes(q)) continue;
        const act = it.path.toLowerCase() === (state.curPath || '').toLowerCase() ? 'active' : '';
        html += `<div class="tree-file ${act}" onclick="openFile('${encodeURIComponent(it.path)}')" title="${esc(it.path)}"><span class="fn">📄 ${esc(it.name)}</span></div>`;
      }
    }
    return html;
  }
  wrap.innerHTML = buildNodes(state.tree.items);
}

async function openFile(encPath) {
  const path = decodeURIComponent(encPath);
  const r = await fetch('/api/file?path=' + encodeURIComponent(path));
  const d = await r.json();
  if (d.error) { alert('파일 열기 실패: ' + d.error); return; }
  state.curPath = d.path; state.curDir = d.dir; state.curMtime = d.mtime;
  editor.value = d.content;
  document.getElementById('docTitle').textContent = d.name;
  document.title = `${d.name} — ZZ MD Reader`;
  document.getElementById('fullPathBox').textContent = d.path;
  setDirty(false); renderAll();
  if (!state.tree || state.tree.root.toLowerCase() !== d.dir.toLowerCase()) await loadTree(d.dir);
  else renderTree();
  // Auto-switch to Marp Slide mode if frontmatter has "marp: true"
  if (/^---\n[\s\S]*?marp\s*:\s*true/i.test(d.content)) setViewMode('marp');
}

async function openRelativeMd(encRel) {
  const rel = decodeURIComponent(encRel).split('#')[0];
  const r = await fetch('/api/resolve?base=' + encodeURIComponent(state.curDir) + '&rel=' + encodeURIComponent(rel));
  const d = await r.json();
  if (d.path) openFile(encodeURIComponent(d.path));
}

async function saveCurrentFile() {
  if (!state.curPath) { alert('먼저 로컬 파일을 열거나 새 파일을 생성하세요.'); return; }
  const r = await fetch('/api/save', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ path: state.curPath, content: editor.value })
  });
  const d = await r.json();
  if (d.ok) { state.curMtime = d.mtime; setDirty(false); }
  else alert('저장 실패: ' + (d.error || 'unknown'));
}

async function pickLocalFile() {
  const r = await fetch('/api/pick?mode=file&dir=' + encodeURIComponent(state.curDir));
  const d = await r.json();
  if (d.path) openFile(encodeURIComponent(d.path));
}
async function pickLocalFolder() {
  const r = await fetch('/api/pick?mode=folder&dir=' + encodeURIComponent(state.curDir));
  const d = await r.json();
  if (d.path) {
    await loadTree(d.path);
    const first = findFirstFile(state.tree.items);
    if (first) openFile(encodeURIComponent(first));
  }
}
function findFirstFile(items) {
  for (const it of items || []) {
    if (it.type === 'file') return it.path;
    const sub = findFirstFile(it.children); if (sub) return sub;
  }
  return null;
}

async function createNewFile() {
  const name = prompt('새 마크다운 파일 이름 (.md 자동 추가):', '새문서.md');
  if (!name) return;
  const r = await fetch('/api/new', {
    method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ dir: state.curDir, name })
  });
  const d = await r.json();
  if (d.path) { await loadTree(state.curDir); openFile(encodeURIComponent(d.path)); setViewMode('split'); }
}

async function revealInExplorer() {
  if (!state.curPath) return;
  await fetch('/api/reveal?path=' + encodeURIComponent(state.curPath));
}

// Drag & Drop whole .md files onto window!
async function handleDroppedFiles(fileList) {
  const files = Array.from(fileList).filter(f => /\.(md|markdown|mkd|txt)$/i.test(f.name));
  if (!files.length) return;
  for (const f of files) {
    const text = await f.text();
    const r = await fetch('/api/drop', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ dir: state.curDir, name: f.name, content: text })
    });
    const d = await r.json();
    if (d.path) {
      await loadTree(d.dir);
      await openFile(encodeURIComponent(d.path));
    }
  }
}
document.getElementById('fileDropInput').addEventListener('change', e => handleDroppedFiles(e.target.files));
const dragOv = document.getElementById('dragOverlay');
window.addEventListener('dragover', e => { e.preventDefault(); dragOv.classList.add('show'); });
window.addEventListener('dragleave', e => { if (e.relatedTarget === null) dragOv.classList.remove('show'); });
window.addEventListener('drop', e => { e.preventDefault(); dragOv.classList.remove('show'); handleDroppedFiles(e.dataTransfer.files); });

function exportHtml() {
  const title = document.getElementById('docTitle').textContent;
  const { html } = renderMarkdown(editor.value);
  const full = `<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><title>${esc(title)}</title><style>body{max-width:860px;margin:40px auto;padding:0 24px;font-family:'Malgun Gothic',sans-serif;line-height:1.78;color:#1E293B}pre{background:#0F172A;color:#E2E8F0;padding:14px;border-radius:8px;overflow-x:auto}table{border-collapse:collapse;width:100%}th,td{border:1px solid #CBD5E1;padding:8px}</style></head><body>${html}</body></html>`;
  const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([full], {type:'text/html;charset=utf-8'}));
  a.download = title.replace(/\.md$/i, '') + '.html'; a.click();
}

// Keyboard shortcuts
window.addEventListener('keydown', e => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 's') { e.preventDefault(); saveCurrentFile(); }
  if (state.viewMode === 'marp') {
    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); stepSlide(1); }
    if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); stepSlide(-1); }
  }
});

// Hot-reload if file modified externally (e.g. edited by Antigravity AI!)
setInterval(async () => {
  if (!state.curPath || state.dirty) return;
  try {
    const r = await fetch('/api/stat?path=' + encodeURIComponent(state.curPath));
    const d = await r.json();
    if (d.mtime && d.mtime > state.curMtime + 0.01) openFile(encodeURIComponent(state.curPath));
  } catch (e) {}
}, 2000);

// Initial Boot
(async function boot() {
  const qp = new URLSearchParams(location.search);
  const f = qp.get('file'), d = qp.get('dir');
  if (f) await openFile(encodeURIComponent(f));
  else if (d) { await loadTree(d); const first = findFirstFile(state.tree.items); if (first) await openFile(encodeURIComponent(first)); }
  else {
    const r = await fetch('/api/init'); const info = await r.json();
    if (info.active_file) await openFile(encodeURIComponent(info.active_file));
    else if (info.active_dir) { await loadTree(info.active_dir); const first = findFirstFile(state.tree.items); if (first) await openFile(encodeURIComponent(first)); }
  }
  if (qp.get('mode')) setViewMode(qp.get('mode'));
})();
</script>
</body>
</html>
'''


class ZZMDHandler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args: Any) -> None:
        pass

    def _json(self, obj: Any, code: int = 200) -> None:
        raw = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _read_body_json(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length) if length > 0 else b"{}"
        return json.loads(raw.decode("utf-8"))

    def do_GET(self) -> None:
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)
        p = parsed.path

        if p == "/" or p == "/index.html":
            raw = UI_HTML.encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        if p == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return

        if p == "/api/ping":
            self._json({"ok": True, "app": "zzmdreader"})
            return

        if p == "/api/init":
            with STATE_LOCK:
                self._json({"active_dir": APP_STATE["active_dir"], "active_file": APP_STATE["active_file"]})
            return

        if p == "/api/tree":
            d = qs.get("dir", [APP_STATE["active_dir"]])[0]
            self._json(scan_folder_tree(d))
            return

        if p == "/api/file":
            fp = Path(qs.get("path", [""])[0])
            if not fp.is_file():
                self._json({"error": f"File not found: {fp}"}, 404)
                return
            try:
                content = fp.read_text(encoding="utf-8", errors="replace")
                st = fp.stat()
                with STATE_LOCK:
                    APP_STATE["active_file"] = str(fp)
                    APP_STATE["active_dir"] = str(fp.parent)
                self._json({"path": str(fp), "dir": str(fp.parent), "name": fp.name, "content": content, "mtime": st.st_mtime})
            except Exception as exc:
                self._json({"error": str(exc)}, 500)
            return

        if p == "/api/stat":
            fp = Path(qs.get("path", [""])[0])
            if fp.is_file():
                self._json({"mtime": fp.stat().st_mtime})
            else:
                self._json({"mtime": 0})
            return

        if p == "/api/resolve":
            base = Path(qs.get("base", [APP_STATE["active_dir"]])[0])
            rel = qs.get("rel", [""])[0]
            cand = Path(rel) if os.path.isabs(rel) else (base / rel).resolve()
            self._json({"path": str(cand) if cand.is_file() else ""})
            return

        if p == "/api/pick":
            mode = qs.get("mode", ["file"])[0]
            d = qs.get("dir", [APP_STATE["active_dir"]])[0]
            chosen = open_native_file_dialog(mode=mode, init_dir=d)
            self._json({"path": chosen})
            return

        if p == "/api/reveal":
            fp = qs.get("path", [""])[0]
            if fp and os.path.exists(fp):
                subprocess.Popen(["explorer", "/select,", os.path.normpath(fp)])
            self._json({"ok": True})
            return

        if p == "/api/asset":
            abs_p = qs.get("abs", [""])[0]
            if abs_p:
                target = Path(abs_p)
            else:
                base = Path(qs.get("base", [APP_STATE["active_dir"]])[0])
                rel = qs.get("rel", [""])[0]
                target = (base / rel).resolve()
            if not target.is_file():
                self.send_error(404)
                return
            ctype, _ = mimetypes.guess_type(str(target))
            data = target.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", ctype or "application/octet-stream")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)
            return

        self.send_error(404)

    def do_POST(self) -> None:
        p = urllib.parse.urlparse(self.path).path
        data = self._read_body_json()

        if p == "/api/save":
            fp = Path(data.get("path", ""))
            content = data.get("content", "")
            try:
                fp.write_text(content, encoding="utf-8")
                self._json({"ok": True, "mtime": fp.stat().st_mtime})
            except Exception as exc:
                self._json({"ok": False, "error": str(exc)}, 500)
            return

        if p == "/api/new":
            d = Path(data.get("dir", APP_STATE["active_dir"]))
            nm = data.get("name", "새문서.md").strip()
            if not nm.lower().endswith(".md"):
                nm += ".md"
            fp = d / nm
            if not fp.exists():
                fp.write_text(f"# {fp.stem}\n\n여기에 마크다운을 작성하세요.\n", encoding="utf-8")
            self._json({"ok": True, "path": str(fp)})
            return

        if p == "/api/drop":
            # Save dropped .md into active folder (or temp inbox if no folder) without overwriting existing files!
            d = Path(data.get("dir") or (Path.home() / "Documents" / "ZZMDReader_Drop"))
            d.mkdir(parents=True, exist_ok=True)
            nm = os.path.basename(data.get("name", "dropped.md"))
            content = data.get("content", "")
            fp = d / nm
            # If identical file already exists in active dir, open it directly!
            if not fp.exists():
                fp.write_text(content, encoding="utf-8")
            elif fp.read_text(encoding="utf-8", errors="replace") != content:
                stem, suf = fp.stem, fp.suffix
                idx = 1
                while (d / f"{stem}_{idx}{suf}").exists():
                    idx += 1
                fp = d / f"{stem}_{idx}{suf}"
                fp.write_text(content, encoding="utf-8")
            self._json({"ok": True, "path": str(fp), "dir": str(d)})
            return

        self.send_error(404)


def run_server(port: int, target_path: str | None, open_window: bool) -> None:
    if target_path:
        tp = Path(target_path).resolve()
        if tp.is_file():
            APP_STATE["active_file"] = str(tp)
            APP_STATE["active_dir"] = str(tp.parent)
        elif tp.is_dir():
            APP_STATE["active_dir"] = str(tp)

    url = f"http://{HOST}:{port}/"
    if target_path:
        tp = Path(target_path).resolve()
        if tp.is_file():
            url += "?file=" + urllib.parse.quote(str(tp))
        elif tp.is_dir():
            url += "?dir=" + urllib.parse.quote(str(tp))

    # If daemon already alive on port, just open the new app window immediately and exit!
    if is_server_alive(port):
        if open_window:
            launch_app_window(url)
        return

    httpd = ThreadingHTTPServer((HOST, port), ZZMDHandler)
    if open_window:
        threading.Timer(0.25, lambda: launch_app_window(url)).start()
    print(f"[ZZMDREADER] Serving at {url}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS Local StackEdit + Marp Markdown Reader")
    ap.add_argument("target", nargs="?", default=None, help="Path to .md file or folder")
    ap.add_argument("--port", type=int, default=DEFAULT_PORT)
    ap.add_argument("--no-browser", action="store_true", help="Serve HTTP only without launching window")
    args = ap.parse_args()
    run_server(args.port, args.target, open_window=not args.no_browser)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
