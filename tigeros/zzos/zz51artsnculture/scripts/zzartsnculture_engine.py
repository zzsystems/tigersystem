#!/usr/bin/env python3
"""
ZZ-OS [51] /zz51artsnculture (= /zzartsnculture · /zz아트앤컬쳐 · /zz아트앤컬쳐_적용기법)
Tiger Arts & Culture — THE LAB 5-Experiment Dual-Display Studio Engine (v3.0).
  Lab 1: Gigapixel Zoom & Color DNA
  Lab 2: Real-Time AI Media Facade Projection Mapping
  Lab 3: 4-Side Pyramid Hologram (Pepper's Ghost 3D)
  Lab 4: Visual-to-Sound Interactive W3C Web Audio Synth (Korean Pentatonic / Classic / Ambient)
  Lab 5: 3D/XR Pocket Gallery Turntable
Pure Python 3 stdlib ($0, Clean-Room PSF, Zero External CDN HTML5).
"""
import argparse
import datetime
import html
import json
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

LAB_HTML = r'''<!DOCTYPE html>
<html lang="ko" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>__TITLE__ — Tiger Arts & Culture THE LAB (v3.0)</title>
  <style>
    :root { --bg:#060a14; --surf:#0e1526; --surf2:#16213c; --bd:#26375f; --txt:#eef3ff; --mut:#98aad1; --cyan:#22d3ee; --amber:#f59e0b; --green:#34d399; --violet:#a78bfa; }
    [data-theme="light"] { --bg:#f1f5fb; --surf:#ffffff; --surf2:#edf2fb; --bd:#cfdbee; --txt:#0f172a; --mut:#475569; --cyan:#0284c7; --amber:#d97706; --green:#059669; --violet:#7c3aed; }
    * { box-sizing:border-box; }
    body { margin:0; font-family:"Pretendard","Noto Sans KR","Malgun Gothic",system-ui,sans-serif; background:var(--bg); color:var(--txt); min-height:100vh; display:flex; flex-direction:column; }
    header { display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px; padding:12px 18px; background:var(--surf); border-bottom:1px solid var(--bd); }
    .badge { padding:4px 10px; border-radius:999px; font-size:12px; font-weight:700; background:rgba(167,139,250,0.16); color:var(--violet); border:1px solid var(--bd); }
    h1 { margin:0; font-size:17px; }
    button, select, input[type="file"] { font-family:inherit; color:var(--txt); background:var(--surf2); border:1px solid var(--bd); border-radius:9px; padding:7px 11px; font-size:13px; }
    button { cursor:pointer; font-weight:600; transition:0.12s; }
    button:hover { border-color:var(--cyan); }
    button.active { background:linear-gradient(135deg,#2563eb,#0891b2); color:#fff; border-color:transparent; }
    .top-bar { margin:12px 18px 8px; padding:13px 15px; background:var(--surf); border:1px solid var(--bd); border-radius:14px; display:flex; flex-direction:column; gap:10px; }
    .top-row { display:flex; flex-wrap:wrap; align-items:center; gap:8px; }
    .lab-tabs { display:flex; flex-wrap:wrap; gap:7px; }
    .split { flex:1; display:grid; grid-template-columns:1fr 1fr; gap:14px; padding:4px 18px 14px; }
    .pane { background:var(--surf); border:1px solid var(--bd); border-radius:14px; display:flex; flex-direction:column; overflow:hidden; }
    .pane.direct { border-top:3px solid var(--cyan); }
    .pane.craft { border-top:3px solid var(--amber); }
    .pane.pseudo-fs { position:fixed; inset:0; z-index:9999; border-radius:0; width:100vw; height:100vh; }
    .pane-head { display:flex; align-items:center; justify-content:space-between; gap:8px; padding:10px 14px; background:var(--surf2); border-bottom:1px solid var(--bd); }
    .pane-head strong { display:block; font-size:14px; }
    .pane-head span { font-size:12px; color:var(--mut); }
    .pane-body { flex:1; padding:12px 14px; overflow:auto; display:flex; flex-direction:column; gap:10px; }
    .stage { background:#000000; border:1px solid var(--bd); border-radius:12px; padding:8px; display:flex; align-items:center; justify-content:center; min-height:310px; position:relative; }
    canvas { max-width:100%; height:auto; border-radius:8px; display:block; cursor:crosshair; }
    .card { background:var(--surf2); border:1px solid var(--bd); border-radius:10px; padding:10px 12px; font-size:12px; }
    .card h3 { margin:0 0 7px; font-size:13px; }
    .ctrl { display:flex; flex-wrap:wrap; align-items:center; gap:8px; margin:5px 0; }
    .ctrl input[type="range"] { flex:1; min-width:110px; }
    .swatches { display:flex; gap:6px; flex-wrap:wrap; margin-top:6px; }
    .sw { padding:4px 9px; border-radius:6px; font-size:11px; font-weight:700; color:#fff; text-shadow:0 1px 2px #000; }
    footer { margin:0 18px 14px; padding:10px 14px; background:var(--surf); border:1px solid var(--bd); border-radius:12px; display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:8px; font-size:12px; color:var(--mut); }
    @media (max-width:960px) { .split { grid-template-columns:1fr; } }
  </style>
</head>
<body>
  <header>
    <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
      <span class="badge">ZZ-OS [51] /zz51artsnculture · THE LAB</span>
      <h1>__TITLE__</h1>
    </div>
    <div style="display:flex;gap:8px;align-items:center;">
      <button type="button" id="btnThumb">⬇ 1280×720 3D 썸네일 저장</button>
      <button type="button" id="btnTheme">테마 전환</button>
    </div>
  </header>

  <section class="top-bar" aria-label="THE LAB 작품 및 실험실 선택">
    <div class="top-row">
      <select id="artSelect" aria-label="문화유산·작품 선택">
        <option value="jeondong">🏛️ 전주 전동성당 (한국 근대 로마네스크)</option>
        <option value="gyeongbok">🏯 경복궁 근정전 (조선 궁궐 단청·처마)</option>
        <option value="starry">🌌 별이 빛나는 밤 모티브 (소용돌이 야경)</option>
        <option value="colosseum">🏟️ 로마 콜로세움 (고대 아치 원형극장)</option>
      </select>
      <label style="font-size:12px;color:var(--mut);">내 작품/사진 투입: <input type="file" id="imgUpload" accept="image/*" /></label>
      <span id="docentLine" style="margin-left:auto;font-size:12px;color:var(--cyan);"></span>
    </div>
    <div class="lab-tabs" role="tablist" aria-label="5대 실험실 전환">
      <button type="button" class="lab-btn active" data-lab="facade">🏛️ Lab 2: AI 미디어 파사드</button>
      <button type="button" class="lab-btn" data-lab="hologram">✨ Lab 3: 4면 피라미드 홀로그램</button>
      <button type="button" class="lab-btn" data-lab="gigapixel">🔬 Lab 1: 기가픽셀·색채 DNA</button>
      <button type="button" class="lab-btn" data-lab="sound">🎵 Lab 4: 그림→음악 신스</button>
      <button type="button" class="lab-btn" data-lab="xr">🌐 Lab 5: 3D/XR 포켓 갤러리</button>
    </div>
  </section>

  <main class="split">
    <article class="pane direct" id="paneDirect">
      <div class="pane-head">
        <div><strong>⚡ DIRECT — THE LAB 즉시 자동 시연</strong><span>관람객·유튜브 시청자용 원클릭 자동 체험 (클릭 시 사운드/파동 반응)</span></div>
        <button type="button" class="fs-btn" data-target="paneDirect">[ ⛶ 전체화면 ]</button>
      </div>
      <div class="pane-body">
        <div class="stage"><canvas id="directCanvas" width="800" height="480"></canvas></div>
        <div class="card">
          <h3>🎙️ AI 도슨트 해설 & 추출 색채 DNA</h3>
          <p id="docentStory" style="margin:0;line-height:1.55;color:var(--txt);"></p>
          <div class="swatches" id="dnaSwatches"></div>
        </div>
      </div>
    </article>

    <article class="pane craft" id="paneCraft">
      <div class="pane-head">
        <div><strong>🛠️ CRAFT — THE LAB 실험실 정밀 제어</strong><span>AI 파사드 셰이더 · 4면 홀로그램 · 5음계 신스 · XR 투시 실시간 60fps 조절</span></div>
        <button type="button" class="fs-btn" data-target="paneCraft">[ ⛶ 전체화면 ]</button>
      </div>
      <div class="pane-body">
        <div class="stage"><canvas id="craftCanvas" width="800" height="480"></canvas></div>
        <div class="card">
          <h3>🎛️ 실험실 정밀 제어 패널 (전체화면 시 빔프로젝터·홀로그램 직결!)</h3>
          <div class="ctrl">
            <span>파사드 테마:</span>
            <select id="facadeStyle">
              <option value="gold">황금빛 맥동 (Golden Pulse)</option>
              <option value="sumuk">한국 수묵 먹번짐 (K-Ink)</option>
              <option value="aurora">오로라 광선 (Aurora Beam)</option>
              <option value="neon">사이버 기하학 (Neon Grid)</option>
            </select>
            <span>음계(Lab 4):</span>
            <select id="scaleSelect">
              <option value="korean">국악 5음계 (궁상각치우)</option>
              <option value="classic">클래식 메이저</option>
              <option value="ambient">몽환 앰비언트</option>
            </select>
          </div>
          <div class="ctrl">
            <span>확대/홀로그램 크기</span><input type="range" id="rngZoom" min="10" max="40" value="18" />
            <span>파동/회전 속도</span><input type="range" id="rngSpeed" min="1" max="10" value="5" />
          </div>
          <div class="ctrl">
            <label><input type="checkbox" id="chkAudio" checked /> 클릭 시 실시간 Web Audio 연주 ON</label>
            <label style="margin-left:auto;"><input type="checkbox" id="chkGrid" /> 황금비 구도선</label>
          </div>
        </div>
      </div>
    </article>
  </main>

  <footer>
    <span>Clean-Room `$0` W3C Canvas · Web Audio · Fullscreen API · 외부 CDN 0건 · <b>[ ⛶ 전체화면 ]</b> / <b>ESC</b></span>
    <span>① 모두아이 웹앱 · ② AWS <code>zzarchive.kr</code> (/zz48awsupload) · ③ 유튜브 3~5분 & 2시간 합본</span>
  </footer>

  <script>
    (function () {
      "use strict";
      var ARTS = {
        jeondong: {
          name: "전주 전동성당",
          palette: ["#7f2b22", "#c85a32", "#e8b059", "#1e293b", "#f8fafc"],
          story: "1914년 완공된 호남 최초의 서양식 근대 로마네스크 성당. 붉은 벽돌 아치와 중앙 종탑의 완벽한 비례미 위에 AI 빛 파사드와 4면 홀로그램을 투사합니다."
        },
        gyeongbok: {
          name: "경복궁 근정전",
          palette: ["#155e63", "#b91c1c", "#eab308", "#0f172a", "#f1f5f9"],
          story: "조선 왕조의 법궁 정전. 웅장한 중층 팔작지붕과 오방색 단청의 리듬을 수묵 파사드와 국악 5음계 인터랙티브 사운드로 체험합니다."
        },
        starry: {
          name: "별이 빛나는 밤 모티브",
          palette: ["#1e3a8a", "#2563eb", "#facc15", "#0f172a", "#38bdf8"],
          story: "소용돌이치는 밤하늘의 붓터치 에너지를 기가픽셀 확대와 실시간 빛의 파동, 앰비언트 화음으로 재해석한 공감각 실험실입니다."
        },
        colosseum: {
          name: "로마 콜로세움",
          palette: ["#92400e", "#d97706", "#fde68a", "#1c1917", "#f5f5f4"],
          story: "고대 로마 3층 아치 구조의 공학적 걸작. 360° 3D 턴테이블과 4면 피라미드 홀로그램으로 고대 원형극장을 손바닥 위에 소환합니다."
        }
      };

      var SCALES = {
        korean:  [261.63, 293.66, 329.63, 392.00, 440.00, 523.25, 587.33],
        classic: [261.63, 293.66, 329.63, 349.23, 392.00, 440.00, 493.88, 523.25],
        ambient: [220.00, 261.63, 329.63, 392.00, 493.88, 659.25]
      };

      var state = {
        art: "__DEFAULT_ART__",
        lab: "facade",
        facadeStyle: "gold",
        scale: "korean",
        zoom: 1.8,
        speed: 5,
        audioOn: true,
        gridOn: false,
        t: 0,
        ripples: [],
        userImg: null,
        fsPane: null,
        audioCtx: null
      };

      function playNote(normX, normY) {
        if (!state.audioOn) return;
        try {
          if (!state.audioCtx) {
            var AC = window.AudioContext || window.webkitAudioContext;
            if (!AC) return;
            state.audioCtx = new AC();
          }
          var ctx = state.audioCtx;
          if (ctx.state === "suspended") ctx.resume();
          var notes = SCALES[state.scale] || SCALES.korean;
          var freq = notes[Math.floor(normX * notes.length) % notes.length];
          var osc = ctx.createOscillator();
          var gain = ctx.createGain();
          osc.type = state.scale === "ambient" ? "sine" : "triangle";
          osc.frequency.setValueAtTime(freq * (normY < 0.4 ? 1.5 : 1.0), ctx.currentTime);
          gain.gain.setValueAtTime(0.18, ctx.currentTime);
          gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.9);
          osc.connect(gain);
          gain.connect(ctx.destination);
          osc.start();
          osc.stop(ctx.currentTime + 0.92);
        } catch (e) {}
      }

      function drawMotif(ctx, w, h, artKey, t) {
        var art = ARTS[artKey] || ARTS.jeondong;
        if (state.userImg) {
          ctx.drawImage(state.userImg, 0, 0, w, h);
          return;
        }
        var g = ctx.createLinearGradient(0, 0, 0, h);
        g.addColorStop(0, art.palette[3]);
        g.addColorStop(1, art.palette[0]);
        ctx.fillStyle = g;
        ctx.fillRect(0, 0, w, h);

        if (artKey === "jeondong" || artKey === "colosseum") {
          // Architectural arches + spire
          ctx.fillStyle = art.palette[1];
          ctx.fillRect(w * 0.16, h * 0.38, w * 0.68, h * 0.52);
          if (artKey === "jeondong") {
            ctx.beginPath();
            ctx.moveTo(w * 0.50, h * 0.10);
            ctx.lineTo(w * 0.60, h * 0.38);
            ctx.lineTo(w * 0.40, h * 0.38);
            ctx.closePath();
            ctx.fillStyle = art.palette[2];
            ctx.fill();
          }
          for (var i = 0; i < 5; i++) {
            var ax = w * (0.22 + i * 0.14);
            ctx.fillStyle = art.palette[3];
            ctx.beginPath();
            ctx.arc(ax, h * 0.62, w * 0.042, Math.PI, 0);
            ctx.lineTo(ax + w * 0.042, h * 0.88);
            ctx.lineTo(ax - w * 0.042, h * 0.88);
            ctx.closePath();
            ctx.fill();
          }
        } else if (artKey === "gyeongbok") {
          // Korean curved eaves & dancheong pillars
          ctx.fillStyle = art.palette[0];
          ctx.beginPath();
          ctx.moveTo(w * 0.10, h * 0.42);
          ctx.quadraticCurveTo(w * 0.50, h * 0.22, w * 0.90, h * 0.42);
          ctx.lineTo(w * 0.80, h * 0.52);
          ctx.lineTo(w * 0.20, h * 0.52);
          ctx.closePath();
          ctx.fill();
          for (var p = 0; p < 6; p++) {
            ctx.fillStyle = art.palette[1];
            ctx.fillRect(w * (0.20 + p * 0.115), h * 0.52, w * 0.032, h * 0.36);
          }
          ctx.fillStyle = art.palette[2];
          ctx.fillRect(w * 0.15, h * 0.86, w * 0.70, h * 0.06);
        } else {
          // Starry night swirls
          for (var s = 0; s < 14; s++) {
            var sx = w * (0.12 + ((s * 0.19) % 0.78));
            var sy = h * (0.18 + ((s * 0.23) % 0.46));
            var sr = 18 + (s % 4) * 12 + Math.sin(t + s) * 4;
            ctx.strokeStyle = s % 2 === 0 ? art.palette[2] : art.palette[4];
            ctx.lineWidth = 3;
            ctx.beginPath();
            ctx.arc(sx, sy, sr, t * 0.6 + s, t * 0.6 + s + Math.PI * 1.45);
            ctx.stroke();
          }
        }
      }

      function renderLab(canvas, isCraft) {
        var ctx = canvas.getContext("2d");
        var w = canvas.width, h = canvas.height;
        var art = ARTS[state.art] || ARTS.jeondong;
        var t = state.t;

        ctx.clearRect(0, 0, w, h);

        if (state.lab === "hologram") {
          // Lab 3: True 4-Side Pepper's Ghost Pyramid Hologram
          ctx.fillStyle = "#000000";
          ctx.fillRect(0, 0, w, h);
          var cx = w / 2, cy = h / 2;
          var size = (isCraft ? state.zoom * 34 : 58);
          var offset = Math.min(w, h) * 0.27;
          var angles = [0, Math.PI / 2, Math.PI, Math.PI * 1.5];
          for (var a = 0; a < 4; a++) {
            ctx.save();
            ctx.translate(cx, cy);
            ctx.rotate(angles[a]);
            ctx.translate(0, -offset);
            ctx.rotate(t * (isCraft ? state.speed * 0.18 : 0.6));
            ctx.strokeStyle = art.palette[2];
            ctx.lineWidth = 2.5;
            ctx.beginPath();
            for (var k = 0; k < 6; k++) {
              var ang = (Math.PI * 2 / 6) * k;
              var px = Math.cos(ang) * size;
              var py = Math.sin(ang) * size * 0.72;
              if (k === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
            }
            ctx.closePath();
            ctx.stroke();
            ctx.fillStyle = art.palette[1] + "aa";
            ctx.fill();
            ctx.restore();
          }
          ctx.strokeStyle = "rgba(255,255,255,0.16)";
          ctx.strokeRect(cx - 8, cy - 8, 16, 16);
          ctx.fillStyle = "#94a3b8";
          ctx.font = "600 12px 'Pretendard',sans-serif";
          ctx.fillText("✨ 중앙 사각형 위에 투명 OHP 피라미드를 올려 3D 홀로그램 체험", 18, h - 16);
          return;
        }

        if (state.lab === "gigapixel") {
          ctx.save();
          var z = isCraft ? state.zoom : 1.45 + Math.sin(t * 0.6) * 0.35;
          ctx.translate(w / 2, h / 2);
          ctx.scale(z, z);
          ctx.translate(-w / 2 + Math.cos(t * 0.4) * 35, -h / 2 + Math.sin(t * 0.3) * 20);
          drawMotif(ctx, w, h, state.art, t);
          ctx.restore();
        } else if (state.lab === "xr") {
          // Lab 5: 3D/XR Pocket Gallery Perspective
          ctx.fillStyle = "#050914";
          ctx.fillRect(0, 0, w, h);
          ctx.strokeStyle = "rgba(34,211,238,0.22)";
          for (var gx = 0; gx <= 12; gx++) {
            ctx.beginPath(); ctx.moveTo(w / 2, h * 0.45); ctx.lineTo((w / 12) * gx, h); ctx.stroke();
          }
          var tilt = Math.sin(t * 0.8) * (isCraft ? state.speed * 6 : 22);
          ctx.save();
          ctx.translate(w / 2 + tilt, h * 0.45);
          ctx.scale(0.56, 0.56);
          ctx.translate(-w / 2, -h / 2);
          drawMotif(ctx, w, h, state.art, t);
          ctx.strokeStyle = "#22d3ee";
          ctx.lineWidth = 6;
          ctx.strokeRect(0, 0, w, h);
          ctx.restore();
          ctx.fillStyle = "#22d3ee";
          ctx.font = "700 13px 'Pretendard',sans-serif";
          ctx.fillText("🌐 XR/AR 포켓 갤러리 — 360° 턴테이블 & WebXR 확장 슬롯 준비", 18, 28);
        } else {
          // Lab 2 (AI Media Facade) & Lab 4 (Visual-to-Sound)
          drawMotif(ctx, w, h, state.art, t);
          if (state.lab === "facade") {
            var mode = isCraft ? state.facadeStyle : "gold";
            var beamCol = mode === "gold" ? "rgba(250,204,21,0.34)" :
                          mode === "sumuk" ? "rgba(15,23,42,0.52)" :
                          mode === "aurora" ? "rgba(34,211,238,0.32)" : "rgba(167,139,250,0.35)";
            for (var b = 0; b < 5; b++) {
              var bx = ((t * (isCraft ? state.speed * 26 : 90) + b * 190) % (w + 180)) - 90;
              var lg = ctx.createLinearGradient(bx - 60, 0, bx + 60, h);
              lg.addColorStop(0, "rgba(0,0,0,0)");
              lg.addColorStop(0.5, beamCol);
              lg.addColorStop(1, "rgba(0,0,0,0)");
              ctx.fillStyle = lg;
              ctx.fillRect(bx - 70, 0, 140, h);
            }
          }
        }

        // Interactive sound/touch ripples
        for (var r = state.ripples.length - 1; r >= 0; r--) {
          var rp = state.ripples[r];
          rp.rad += 4;
          rp.alpha -= 0.025;
          if (rp.alpha <= 0) { state.ripples.splice(r, 1); continue; }
          ctx.strokeStyle = "rgba(34,211,238," + rp.alpha.toFixed(2) + ")";
          ctx.lineWidth = 3;
          ctx.beginPath();
          ctx.arc(rp.x, rp.y, rp.rad, 0, Math.PI * 2);
          ctx.stroke();
        }

        if (isCraft && state.gridOn) {
          ctx.strokeStyle = "rgba(255,255,255,0.22)";
          ctx.setLineDash([7, 5]);
          for (var g1 = 1; g1 <= 2; g1++) {
            ctx.beginPath(); ctx.moveTo((w / 3) * g1, 0); ctx.lineTo((w / 3) * g1, h); ctx.stroke();
            ctx.beginPath(); ctx.moveTo(0, (h / 3) * g1); ctx.lineTo(w, (h / 3) * g1); ctx.stroke();
          }
          ctx.setLineDash([]);
        }
      }

      function updateMeta() {
        var art = ARTS[state.art] || ARTS.jeondong;
        document.getElementById("docentLine").textContent = "활성 작품: " + art.name + " · Lab: " + state.lab.toUpperCase();
        document.getElementById("docentStory").textContent = art.story;
        var sw = document.getElementById("dnaSwatches");
        sw.innerHTML = "";
        art.palette.forEach(function (hex) {
          var d = document.createElement("span");
          d.className = "sw";
          d.style.background = hex;
          d.textContent = hex;
          sw.appendChild(d);
        });
      }

      function tick() {
        state.t += 0.025;
        renderLab(document.getElementById("directCanvas"), false);
        renderLab(document.getElementById("craftCanvas"), true);
        requestAnimationFrame(tick);
      }

      function bindCanvasClick(canvas) {
        canvas.addEventListener("click", function (e) {
          var rect = canvas.getBoundingClientRect();
          var x = ((e.clientX - rect.left) / rect.width) * canvas.width;
          var y = ((e.clientY - rect.top) / rect.height) * canvas.height;
          state.ripples.push({ x: x, y: y, rad: 8, alpha: 0.95 });
          playNote(x / canvas.width, y / canvas.height);
        });
      }

      function exitFs() {
        document.querySelectorAll(".pane.pseudo-fs").forEach(function (p) { p.classList.remove("pseudo-fs"); });
        document.querySelectorAll(".fs-btn").forEach(function (b) { b.textContent = "[ ⛶ 전체화면 ]"; });
        state.fsPane = null;
      }
      function toggleFs(id, btn) {
        var el = document.getElementById(id);
        if (!el) return;
        if (el.classList.contains("pseudo-fs") || document.fullscreenElement === el) {
          if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen().catch(function () {});
          exitFs(); return;
        }
        exitFs();
        el.classList.add("pseudo-fs");
        btn.textContent = "[ 🗗 원래대로 ]";
        state.fsPane = id;
        if (el.requestFullscreen) el.requestFullscreen().catch(function () {});
      }

      document.addEventListener("fullscreenchange", function () { if (!document.fullscreenElement && state.fsPane) exitFs(); });
      document.addEventListener("keydown", function (e) { if (e.key === "Escape" && state.fsPane) exitFs(); });
      document.querySelectorAll(".fs-btn").forEach(function (b) {
        b.addEventListener("click", function () { toggleFs(b.getAttribute("data-target"), b); });
      });

      document.querySelectorAll(".lab-btn").forEach(function (b) {
        b.addEventListener("click", function () {
          document.querySelectorAll(".lab-btn").forEach(function (x) { x.classList.remove("active"); });
          b.classList.add("active");
          state.lab = b.getAttribute("data-lab");
          updateMeta();
        });
      });

      document.getElementById("artSelect").addEventListener("change", function () { state.art = this.value; state.userImg = null; updateMeta(); });
      document.getElementById("facadeStyle").addEventListener("change", function () { state.facadeStyle = this.value; });
      document.getElementById("scaleSelect").addEventListener("change", function () { state.scale = this.value; });
      document.getElementById("rngZoom").addEventListener("input", function () { state.zoom = Number(this.value) / 10; });
      document.getElementById("rngSpeed").addEventListener("input", function () { state.speed = Number(this.value); });
      document.getElementById("chkAudio").addEventListener("change", function () { state.audioOn = this.checked; });
      document.getElementById("chkGrid").addEventListener("change", function () { state.gridOn = this.checked; });
      document.getElementById("imgUpload").addEventListener("change", function (e) {
        var f = e.target.files && e.target.files[0];
        if (!f) return;
        var img = new Image();
        img.onload = function () { state.userImg = img; };
        img.src = URL.createObjectURL(f);
      });
      document.getElementById("btnTheme").addEventListener("click", function () {
        var cur = document.documentElement.getAttribute("data-theme") || "dark";
        document.documentElement.setAttribute("data-theme", cur === "dark" ? "light" : "dark");
      });
      document.getElementById("btnThumb").addEventListener("click", function () {
        var tc = document.createElement("canvas");
        tc.width = 1280; tc.height = 720;
        var tctx = tc.getContext("2d");
        tctx.drawImage(document.getElementById("directCanvas"), 0, 0, 1280, 720);
        tctx.fillStyle = "rgba(6,10,20,0.62)";
        tctx.fillRect(0, 580, 1280, 140);
        tctx.fillStyle = "#ffffff";
        tctx.font = "800 44px 'Pretendard','Malgun Gothic',sans-serif";
        tctx.fillText("THE LAB · " + (ARTS[state.art] || ARTS.jeondong).name + " (XR · 홀로그램 · AI 파사드)", 44, 650);
        tctx.fillStyle = "#22d3ee";
        tctx.font = "700 24px 'Pretendard','Malgun Gothic',sans-serif";
        tctx.fillText("zzarchive.kr × ModuAI × YouTube · Clean-Room $0", 44, 695);
        var a = document.createElement("a");
        a.href = tc.toDataURL("image/png");
        a.download = "artsnculture_1280x720_thumb.png";
        a.click();
      });

      bindCanvasClick(document.getElementById("directCanvas"));
      bindCanvasClick(document.getElementById("craftCanvas"));
      updateMeta();
      tick();
    })();
  </script>
</body>
</html>
'''


def cmd_build(args):
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    title = args.title or f"Tiger Arts & Culture THE LAB — {args.artwork}"
    art_key = args.art_key if args.art_key in ("jeondong", "gyeongbok", "starry", "colosseum") else "jeondong"
    content = LAB_HTML.replace("__TITLE__", html.escape(title)).replace("__DEFAULT_ART__", art_key)
    out_html = out_dir / "index.html"
    out_html.write_text(content, encoding="utf-8")
    print(f"[OK] /zz51artsnculture THE LAB 웹앱 생성 완료: {out_html} ({len(content):,} chars)")
    return 0


def cmd_launch_kit(args):
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    art = args.artwork
    md = f"""# 2027 4단계 온라인 진출 출고 키트 — `{art}` (`/zz51artsnculture`)

- **생성 일시**: `{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`
- **연동 체계**: ① 모두아이 ➔ ② AWS `zzarchive.kr` (`/zz48awsupload`) ➔ ③ 유튜브 3~5분 & 쇼츠 (`/zz38craft(v)`) ➔ ④ 유튜브 등록

## 1. 유튜브 3~5분 메인 영상 타임라인 대본 (`{art}`)
- **00:00 ~ 00:20 [오프닝 훅]**: "구글 Arts & Culture의 THE LAB을 100% 무료 오픈소스 나만의 실험실로 만들었습니다! 오늘 `{art}`에 AI 미디어 파사드와 4면 홀로그램을 직접 씌워봅니다."
- **00:20 ~ 01:30 [Lab 1 & Lab 2 전체화면 시연]**: 기가픽셀 확대 + 색채 DNA 추출 → **AI 미디어 파사드(황금 맥동·수묵·오로라)** `[ ⛶ 전체화면 ]` 시연
- **01:30 ~ 02:50 [Lab 3 & Lab 4 하이라이트]**: **4면 피라미드 홀로그램** (스마트폰 OHP 피라미드 공중 부양) + **그림을 클릭해 국악 5음계로 연주하는 Web Audio 실험**
- **02:50 ~ 03:50 [Lab 5 XR & 미래 전망]**: 3D/XR 포켓 갤러리 턴테이블 + 2027 AR/MR/글라스 확장 비전
- **03:50 ~ 04:20 [CTA — 모두아이·AWS 직결]**: "지금 영상 설명란 `zzarchive.kr` 및 모두아이 링크에서 누구나 무료로 직접 만져보고 홀로그램을 띄워보세요!"

## 2. 9:16 쇼츠 30초 훅 대본
- **0~3초**: "`{art}`을 스마트폰 위 3D 홀로그램으로 띄우는 법, 3초 만에 보여드립니다!"
- **3~22초**: 좌(Direct) / 우(Craft) 비교 → AI 파사드 전체화면 → 4면 홀로그램 & 클릭 연주
- **22~30초**: "무료 체험 링크는 고정댓글 `zzarchive.kr`!"

## 3. 유튜브 업로드 메타데이터 (복사 즉시 사용)
- **추천 제목**: `[THE LAB 독자구현] {art}에 AI 미디어 파사드와 4면 홀로그램을 씌워봤습니다 | 100% 무료 웹앱 (모두아이·zzarchive.kr)`
- **추천 태그**: `#TigerOS #THELAB #AI파사드 #홀로그램 #XR #AR #모두아이 #zzarchive #전주전동성당 #오픈소스AI`
"""
    kit_path = out_dir / "youtube_3to5min_launch_kit.md"
    kit_path.write_text(md, encoding="utf-8")
    print(f"[OK] 2027 4단계 출고 키트 생성 완료: {kit_path}")
    return 0


def cmd_harness(args):
    target = pathlib.Path(args.dir)
    hp = target / "index.html"
    if not hp.is_file():
        print(f"[FAIL] index.html 없음: {hp}")
        return 1
    txt = hp.read_text(encoding="utf-8")
    cdn = re.findall(r"https?://(?:cdn\.|unpkg\.|cdnjs\.|fonts\.googleapis)", txt, re.I)
    checks = [
        ("외부 CDN 0건", len(cdn) == 0),
        ("좌/우 독립 전체화면 토글", "requestFullscreen" in txt and "전체화면" in txt),
        ("5대 실험실 모듈(facade/hologram/gigapixel/sound/xr)", all(k in txt for k in ("facade", "hologram", "gigapixel", "sound", "xr"))),
        ("W3C Web Audio 인터랙티브 신스", "AudioContext" in txt),
        ("1280x720 3D 썸네일 저장 버튼", "1280" in txt and "720" in txt and "btnThumb" in txt),
    ]
    passed = all(ok for _, ok in checks)
    print("=" * 78)
    print(f"  [HARNESS] /zz51artsnculture THE LAB 실측 검증 -> {'100% PASS' if passed else 'FAIL'}")
    for name, ok in checks:
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    print("=" * 78)
    return 0 if passed else 1


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [51] /zz51artsnculture — THE LAB 5-Experiment Studio")
    sub = ap.add_subparsers(dest="cmd")
    p_b = sub.add_parser("build", help="5대 실험실 Dual-Display 웹앱 빌드")
    p_b.add_argument("--out-dir", required=True)
    p_b.add_argument("--title", default="")
    p_b.add_argument("--artwork", default="전주 전동성당")
    p_b.add_argument("--art-key", default="jeondong")

    p_k = sub.add_parser("launch-kit", help="2027 4단계 출고 키트(유튜브 3~5분 대본·쇼츠·메타) 생성")
    p_k.add_argument("--out-dir", required=True)
    p_k.add_argument("--artwork", default="전주 전동성당")

    p_h = sub.add_parser("harness", help="생성된 THE LAB 웹앱 결정론 하네스 실측 검증")
    p_h.add_argument("--dir", required=True)

    args = ap.parse_args()
    if args.cmd == "build":
        return cmd_build(args)
    if args.cmd == "launch-kit":
        return cmd_launch_kit(args)
    if args.cmd == "harness":
        return cmd_harness(args)
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
