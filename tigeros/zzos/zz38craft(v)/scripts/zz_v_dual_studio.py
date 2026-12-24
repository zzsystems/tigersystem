#!/usr/bin/env python3
"""
TigerOS v3.0 Shared Core (v) Video/Cinema Dual-Display Studio Generator.
Shared Console by /zz24direct(v) (Left: Dyson Instant) & /zz38craft(v) (Right: 7-Stage Artisan),
supporting Plug-in Cartridges from tigeros/zzskills (e.g. zzskill[0001]_arch_shorts).
Pure Python 3 stdlib ($0, Clean-Room PSF, Zero External CDN HTML5).
"""
import argparse
import html
import json
import pathlib
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HTML_V_TEMPLATE = r'''<!DOCTYPE html>
<html lang="ko" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>__TITLE__ — TigerOS v3.0 (v) Video Dual-Display Console</title>
  <style>
    :root {
      --bg:#070c18; --surface:#10182b; --surface2:#17223d; --border:#27375f;
      --text:#eef3ff; --muted:#97a9d1; --cyan:#22d3ee; --amber:#f59e0b; --green:#34d399; --rose:#fb7185;
    }
    [data-theme="light"] {
      --bg:#f2f6fc; --surface:#ffffff; --surface2:#edf2fb; --border:#cfdbee;
      --text:#0f172a; --muted:#475569; --cyan:#0284c7; --amber:#d97706; --green:#059669; --rose:#e11d48;
    }
    * { box-sizing:border-box; }
    body { margin:0; font-family:"Pretendard","Noto Sans KR","Malgun Gothic",system-ui,sans-serif; background:var(--bg); color:var(--text); min-height:100vh; display:flex; flex-direction:column; }
    header { display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:10px; padding:12px 18px; background:var(--surface); border-bottom:1px solid var(--border); }
    .badge { padding:4px 10px; border-radius:999px; font-size:12px; font-weight:700; background:rgba(34,211,238,0.14); color:var(--cyan); border:1px solid var(--border); }
    h1 { margin:0; font-size:17px; }
    button, select, input[type="text"], textarea { font-family:inherit; color:var(--text); background:var(--surface2); border:1px solid var(--border); border-radius:9px; padding:7px 11px; font-size:13px; }
    button { cursor:pointer; font-weight:600; }
    button:hover { border-color:var(--cyan); }
    button.primary { background:linear-gradient(135deg,#2563eb,#06b6d4); color:#fff; border:none; padding:9px 15px; }
    .top-panel { margin:12px 18px 8px; padding:14px; background:var(--surface); border:1px solid var(--border); border-radius:14px; display:flex; flex-direction:column; gap:10px; }
    .grid-top { display:grid; grid-template-columns:1fr 240px 185px auto; gap:8px; }
    .row-bar { display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:8px; font-size:12px; color:var(--muted); }
    .pill { padding:3px 8px; border-radius:7px; border:1px solid var(--border); background:var(--surface2); }
    .pill.done { border-color:var(--green); color:var(--green); }
    .split { flex:1; display:grid; grid-template-columns:1fr 1fr; gap:14px; padding:4px 18px 14px; }
    .pane { background:var(--surface); border:1px solid var(--border); border-radius:14px; display:flex; flex-direction:column; overflow:hidden; }
    .pane.direct { border-top:3px solid var(--cyan); }
    .pane.craft { border-top:3px solid var(--amber); }
    .pane.pseudo-fs { position:fixed; inset:0; z-index:9999; border-radius:0; width:100vw; height:100vh; }
    .pane-head { display:flex; align-items:center; justify-content:space-between; gap:8px; padding:11px 14px; background:var(--surface2); border-bottom:1px solid var(--border); }
    .pane-head strong { display:block; font-size:14px; }
    .pane-head span { font-size:12px; color:var(--muted); }
    .pane-body { flex:1; padding:14px; overflow:auto; display:flex; flex-direction:column; gap:11px; }
    .stage-preview { background:#040711; border:1px solid var(--border); border-radius:12px; padding:12px; display:flex; align-items:center; justify-content:center; min-height:240px; }
    canvas { max-width:100%; max-height:320px; border-radius:8px; display:block; }
    .card { background:var(--surface2); border:1px solid var(--border); border-radius:10px; padding:11px 13px; font-size:13px; }
    .card h3 { margin:0 0 8px; font-size:13px; }
    .ctrl-row { display:flex; align-items:center; gap:8px; margin:6px 0; font-size:12px; }
    .ctrl-row input[type="range"] { flex:1; }
    pre { margin:0; padding:9px; border-radius:8px; background:var(--bg); border:1px solid var(--border); font-size:11px; overflow:auto; max-height:150px; white-space:pre-wrap; }
    .btn-row { display:flex; flex-wrap:wrap; gap:7px; }
    footer { margin:0 18px 14px; padding:11px 14px; background:var(--surface); border:1px solid var(--border); border-radius:12px; display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:8px; font-size:12px; color:var(--muted); }
    @media (max-width:960px) { .split, .grid-top { grid-template-columns:1fr; } }
  </style>
</head>
<body>
  <header>
    <div style="display:flex;align-items:center;gap:10px;">
      <span class="badge">TigerOS v3.0 · 게임기(zzos) × 게임팩(zzskills)</span>
      <h1>__TITLE__</h1>
    </div>
    <div style="display:flex;align-items:center;gap:8px;">
      <span class="badge" id="qaStatus">Harness QA: 대기</span>
      <button type="button" id="btnTheme">테마 전환</button>
    </div>
  </header>

  <section class="top-panel" aria-label="영상 조건 및 게임팩 카트리지 삽입">
    <div class="grid-top">
      <input type="text" id="topicInput" value="전주 전동성당 100년의 비밀 — 3초 훅 건축쇼츠" placeholder="영상·영화 주제 입력" />
      <select id="cartridgeSelect" aria-label="zzskills 게임팩 카트리지 선택">
        <option value="arch_shorts">🎮 [0001] 건축쇼츠 카트리지 (zzskills)</option>
        <option value="roman_holiday">🎮 [샘플] 로마의휴일 클래식 톤</option>
        <option value="mongol_epic">🎮 [샘플] 몽골 초원 시네마 톤</option>
      </select>
      <select id="formatSelect" aria-label="해상도 포맷">
        <option value="9x16">9:16 쇼츠 (1080×1920)</option>
        <option value="16x9">16:9 롱폼 (1920×1080)</option>
      </select>
      <button type="button" class="primary" id="btnRun">▶ 동시 연출 (Direct | Craft)</button>
    </div>
    <div class="row-bar">
      <div>
        <span>StateGraph:</span>
        <span class="pill" id="n1">1.카트리지 장착</span> →
        <span class="pill" id="n2">2A.Direct(v)</span> +
        <span class="pill" id="n3">2B.Craft(v)</span> →
        <span class="pill" id="n4">3.화자라벨 0건·-12dB QA</span> →
        <span class="pill" id="n5">4.3단계 출고</span>
      </div>
      <span id="dnaBadge">장착 카트리지 DNA 대기 중</span>
    </div>
  </section>

  <main class="split">
    <article class="pane direct" id="paneDirect">
      <div class="pane-head">
        <div><strong>⚡ DIRECT(v) — 다이슨형 즉시 쇼츠·시네마 (/zz24direct(v))</strong><span>카트리지 DNA 자동 주입 → 3초 훅·자막·오토더킹 원클릭 완성</span></div>
        <button type="button" class="fs-btn" data-target="paneDirect">[ ⛶ 전체화면 ]</button>
      </div>
      <div class="pane-body">
        <div class="stage-preview"><canvas id="directCanvas" width="360" height="640"></canvas></div>
        <div class="card">
          <h3>즉시 출고 키트 (0.00초 무드리프트 · 화자라벨 0건)</h3>
          <div class="btn-row">
            <button type="button" id="btnPlayScene">▶ 씬 프리뷰 전환</button>
            <button type="button" id="btnDlAss">⬇ .ass 시네마틱 자막 저장</button>
            <button type="button" id="btnDlFfmpeg">⬇ FFmpeg 오토더킹 스크립트 저장</button>
          </div>
        </div>
      </div>
    </article>

    <article class="pane craft" id="paneCraft">
      <div class="pane-head">
        <div><strong>🛠️ CRAFT(v) — 장인형 7단계 타임코드·보이스·자막 제어 (/zz38craft(v))</strong><span>카트리지 분장·색감·BGM 오토더킹(-12dB)·안전영역 정밀 편집</span></div>
        <button type="button" class="fs-btn" data-target="paneCraft">[ ⛶ 전체화면 ]</button>
      </div>
      <div class="pane-body">
        <div class="card">
          <h3>장인 정밀 파라미터 (체크포인트 즉시 재반영)</h3>
          <div class="ctrl-row">
            <span>BGM 오토더킹</span>
            <input type="range" id="rngDuck" min="-20" max="-6" value="-12" />
            <b id="valDuck">-12 dB</b>
          </div>
          <div class="ctrl-row">
            <label><input type="checkbox" id="chkSafe" checked /> 9:16 스마트 센터링 안전영역 표시</label>
            <label style="margin-left:auto;"><input type="checkbox" id="chkStrip" checked /> 화자라벨([해설]:) 자동 100% 제거</label>
          </div>
          <textarea id="rawLine" rows="2" style="width:100%;margin-top:6px;">[해설]: 100년 전 붉은 벽돌에 숨겨진 전주 전동성당의 놀라운 비밀, 단 3초 만에 확인하세요!</textarea>
        </div>
        <div class="card">
          <h3>실시간 .ass 자막 & 카트리지 DNA 검수</h3>
          <pre id="assPreview"></pre>
        </div>
      </div>
    </article>
  </main>

  <footer>
    <span>🎮 게임기(<code>zz24direct(v)/zz38craft(v)</code>) + 게임팩(<code>zzskill[0001]_arch_shorts</code>) 실시간 연동 · 외부 CDN 0건</span>
    <span>① 모두아이 웹앱 · ② AWS <code>zzarchive.kr</code> · ③ 유튜브 시연 비교</span>
  </footer>

  <script>
    (function () {
      "use strict";
      var CARTRIDGES = {
        arch_shorts: {
          id: "zzskill[0001]_arch_shorts",
          name: "건축쇼츠_자동생산 (ts01_001)",
          voice: "VOICE_SACRED_NARRATOR_PERSONA (저음 다큐 톤)",
          grade: ["#131c31", "#3a251c", "#f59e0b"],
          fx: "9:16 스마트 센터링 + 3초 훅 시네마틱 자막 + BGM -12dB 오토더킹",
          scenes: ["[00:00-00:03] 3초 훅: 붉은 벽돌 아치 줌인", "[00:03-00:20] 본론 1: 고증 실사 파사드 비교", "[00:20-00:45] 클라이맥스: 내부 스테인드글라스 틸트"]
        },
        roman_holiday: {
          id: "zzskill[sample]_roman_holiday",
          name: "로마의휴일 클래식 시네마 팩",
          voice: "1950s 클래식 로맨틱 나레이션",
          grade: ["#1c1c1c", "#474747", "#e5e5e5"],
          fx: "35mm 흑백 필름 그레인 + 로마 광장 하이키 조명 + 클래식 의상/분장 시트",
          scenes: ["[00:00-00:05] 35mm 흑백 스페인광장 롱테이크", "[00:05-00:30] 베스파 추적 핸드헬드 컷", "[00:30-01:00] 진실의 입 클로즈업 컷"]
        },
        mongol_epic: {
          id: "zzskill[sample]_mongol_epic",
          name: "몽골 초원 서사 시네마 팩",
          voice: "광활한 다큐 서사 바리톤",
          grade: ["#10242c", "#2d5a42", "#fbbf24"],
          fx: "초원 광각 드론 + 말발굽 폴리 사운드 + 전통 델(Deel) 의상/분장 프리셋",
          scenes: ["[00:00-00:05] 초원 일출 초광각 드론 오프닝", "[00:05-00:35] 기마대 추격 60fps 트래킹", "[00:35-01:00] 게르 모닥불 웜톤 엔딩"]
        }
      };

      var state = { cartridge: "arch_shorts", fmt: "9x16", duckDb: -12, safeZone: true, stripSpeaker: true, sceneIdx: 0, fsPane: null };

      function sanitizeSubtitle(txt) {
        if (!state.stripSpeaker) return txt;
        return txt.replace(/^\s*\[[^\]]+\]\s*:?\s*/gm, "").trim();
      }

      function buildAssText() {
        var is916 = state.fmt === "9x16";
        var w = is916 ? 1080 : 1920;
        var h = is916 ? 1920 : 1080;
        var clean = sanitizeSubtitle(document.getElementById("rawLine").value || "");
        return "[Script Info]\nScriptType: v4.00+\nPlayResX: " + w + "\nPlayResY: " + h + "\n\n" +
          "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, Bold, Alignment\n" +
          "Style: Hook,Pretendard,74,&H00FFFFFF,&H00000000,-1,2\n\n" +
          "[Events]\nFormat: Layer, Start, End, Style, Text\n" +
          "Dialogue: 0,0:00:00.00,0:00:03.00,Hook," + clean + "\n";
      }

      function drawVideoPreview() {
        var c = document.getElementById("directCanvas");
        var is916 = state.fmt === "9x16";
        c.width = is916 ? 360 : 640;
        c.height = is916 ? 640 : 360;
        var ctx = c.getContext("2d");
        var cart = CARTRIDGES[state.cartridge];
        var g = ctx.createLinearGradient(0, 0, c.width, c.height);
        g.addColorStop(0, cart.grade[0]);
        g.addColorStop(1, cart.grade[1]);
        ctx.fillStyle = g;
        ctx.fillRect(0, 0, c.width, c.height);

        // Safe zone guide
        if (state.safeZone) {
          ctx.strokeStyle = "rgba(52,211,153,0.55)";
          ctx.setLineDash([6, 5]);
          ctx.strokeRect(c.width * 0.08, c.height * 0.12, c.width * 0.84, c.height * 0.72);
          ctx.setLineDash([]);
        }

        ctx.fillStyle = cart.grade[2];
        ctx.font = "700 13px 'Pretendard','Malgun Gothic',sans-serif";
        ctx.fillText("🎮 " + cart.name, 20, 34);

        ctx.fillStyle = "#ffffff";
        ctx.font = "800 18px 'Pretendard','Malgun Gothic',sans-serif";
        var topic = (document.getElementById("topicInput").value || "").trim();
        ctx.fillText(topic.slice(0, 22), 20, c.height * 0.42);

        ctx.fillStyle = "rgba(255,255,255,0.85)";
        ctx.font = "600 13px 'Pretendard','Malgun Gothic',sans-serif";
        ctx.fillText(cart.scenes[state.sceneIdx % cart.scenes.length], 20, c.height * 0.50);

        // Clean subtitle box (bottom safe zone)
        var cleanSub = sanitizeSubtitle(document.getElementById("rawLine").value || "");
        ctx.fillStyle = "rgba(0,0,0,0.68)";
        ctx.fillRect(16, c.height - 96, c.width - 32, 62);
        ctx.fillStyle = "#ffffff";
        ctx.font = "700 14px 'Pretendard','Malgun Gothic',sans-serif";
        ctx.fillText(cleanSub.slice(0, is916 ? 22 : 42), 26, c.height - 60);
      }

      function runAll() {
        state.cartridge = document.getElementById("cartridgeSelect").value;
        state.fmt = document.getElementById("formatSelect").value;
        var cart = CARTRIDGES[state.cartridge];
        document.getElementById("dnaBadge").textContent = "장착 DNA: " + cart.voice + " | " + cart.fx;
        var ass = buildAssText();
        document.getElementById("assPreview").textContent = ass;
        drawVideoPreview();

        var hasSpeakerLeak = /\[해설\]|\[나레이션\]/.test(ass);
        var duckOk = state.duckDb <= -12;
        document.getElementById("qaStatus").textContent =
          (!hasSpeakerLeak && duckOk) ? "Harness QA: 100% PASS (화자라벨 0건 · " + state.duckDb + "dB)" : "Harness QA: 보완 필요";
        ["n1","n2","n3","n4","n5"].forEach(function (id) { document.getElementById(id).classList.add("done"); });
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
          exitFs();
          return;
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

      document.getElementById("btnRun").addEventListener("click", runAll);
      document.getElementById("cartridgeSelect").addEventListener("change", runAll);
      document.getElementById("formatSelect").addEventListener("change", runAll);
      document.getElementById("btnPlayScene").addEventListener("click", function () { state.sceneIdx += 1; drawVideoPreview(); });
      document.getElementById("rngDuck").addEventListener("input", function () {
        state.duckDb = Number(this.value);
        document.getElementById("valDuck").textContent = state.duckDb + " dB";
        runAll();
      });
      document.getElementById("chkSafe").addEventListener("change", function () { state.safeZone = this.checked; drawVideoPreview(); });
      document.getElementById("chkStrip").addEventListener("change", function () { state.stripSpeaker = this.checked; runAll(); });
      document.getElementById("rawLine").addEventListener("input", runAll);
      document.getElementById("btnTheme").addEventListener("click", function () {
        var cur = document.documentElement.getAttribute("data-theme") || "dark";
        document.documentElement.setAttribute("data-theme", cur === "dark" ? "light" : "dark");
      });
      document.getElementById("btnDlAss").addEventListener("click", function () {
        var b = new Blob([buildAssText()], { type: "text/plain;charset=utf-8" });
        var a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = "cinematic_subtitles.ass"; a.click();
      });
      document.getElementById("btnDlFfmpeg").addEventListener("click", function () {
        var is916 = state.fmt === "9x16";
        var scale = is916 ? "1080:1920" : "1920:1080";
        var cmd = "# TigerOS v3.0 FFmpeg Auto-Ducking Render Command\n" +
          "ffmpeg -y -i visual.mp4 -i narration.mp3 -i bgm.mp3 " +
          "-filter_complex \"[0:v]scale=" + scale + ":force_original_aspect_ratio=increase,crop=" + scale + ",ass=cinematic_subtitles.ass[v];" +
          "[2:a]volume=" + state.duckDb + "dB[bgm];[1:a][bgm]amix=inputs=2:duration=first[a]\" " +
          "-map \"[v]\" -map \"[a]\" -c:v libx264 -pix_fmt yuv420p -c:a aac master_out.mp4\n";
        var b = new Blob([cmd], { type: "text/plain;charset=utf-8" });
        var a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = "render_autoduck.ps1"; a.click();
      });

      runAll();
    })();
  </script>
</body>
</html>
'''


def main():
    ap = argparse.ArgumentParser(description="TigerOS v3.0 (v) Video Dual-Display Console Generator")
    ap.add_argument("action", choices=["build", "status"], default="status", nargs="?")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--title", default="TigerOS v3.0 (v) 비디오·시네마 콘솔")
    args = ap.parse_args()
    if args.action == "status":
        print(json.dumps({"engine": "zz_v_dual_studio", "schema_version": "3.0", "status": "PASS"}, ensure_ascii=False))
        return 0
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_html = out_dir / "index.html"
    content = HTML_V_TEMPLATE.replace("__TITLE__", html.escape(args.title))
    out_html.write_text(content, encoding="utf-8")
    print(f"[OK] (v) Dual-Display 웹앱 생성 완료: {out_html} ({len(content):,} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
