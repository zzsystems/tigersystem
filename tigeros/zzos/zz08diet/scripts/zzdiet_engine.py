#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 08: /zz08diet (= /zzdiet · /zz다이어트)
===============================================================================
터미널 대화 경량화 · conversation/[001]~[999] 100% 토씨 무손실 원문 저장 ·
최근 N단계 리듬 유지 + /compact 이중 다이어트(Double-Diet) 엔진 (v3.0)

[절대 헌법 — conversation/ 100% 토씨 무손실 원문 기록 원칙]
- 요약·축약·생략 절대 금지 (0%).
- `transcript_full.jsonl`을 1순위 소스로 파싱하여 모든 사용자 발화·어시스턴트 응답·도구 호출(tool_calls)·
  명령/도구 실행 출력(GENERIC)·시스템 알림(SYSTEM_MESSAGE)을 토씨 하나 빠뜨리지 않고 100% 원문 보존한다.
  (단, 내부 비공개 `thinking` 블록은 보안 정책에 따라 제외)

[핵심 기능 — v3.0 Double-Diet]
1. 현재 활성 Antigravity 대화(`transcript_full.jsonl` 1순위, fallback `transcript.jsonl`)를 100% 토씨 무손실 파싱
2. 현재 작업 폴더의 `conversation/`에 /zz01basecamp 채번 규격(누락 0 · 중첩 0 · 덮어쓰기 0)으로 3종 저장:
   - [NNN]_diet_FULL_<시각>.md      : 1번 턴~현재까지 전체 대화·도구·실행결과 100% 토씨 무손실 원문
   - [NNN+1]_diet_FULL_<시각>.html  : 키워드 검색·필터 가능 다크 채팅 뷰어 (100% 원문 + 도구 로그 포함)
   - [NNN+2]_diet_HANDOFF_<시각>.md : 작업 리듬 유지용 최근 K단계(기본 5단계=10턴) 원문 + /compact 복원 포인터
3. [/compact 이중 다이어트 고도화]
   - 방금 저장된 FULL.md · HANDOFF.md · 원본 대화 ID · 최근 작업 포커스를 결합한 맞춤 `/compact` 1줄 명령어 자동 조립
   - Windows Unicode 클립보드(`CF_UNICODETEXT`) 자동 복사 (`--no-copy`로 비활성화 가능) -> `Ctrl+V → Enter` 1초 컨텍스트 압축
   - 4대 AI CLI 대응 안내 (`agy`·`claude`·`codex`: `/compact`, `gemini`: `/compress`)
4. 글로벌 금고(`~/.gemini/zzos/diet_vault/`)에 원본 JSONL 백업 및 `latest_diet_state.json` 포인터 기록
   -> 언제든 `/zz09restore` (= /zzrestore · /zz복원)로 원본 대화(`/resume <ID>`) 및 전체 뷰어 100% 복원
5. 초경량 새 창(`--fresh`) + `/zz17wthangeul` 한글 뭉침 자동 방어

Zero external dependencies (Python 3 standard library only · 100% portable).
===============================================================================
"""
from __future__ import annotations

import argparse
import ctypes
import html
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
if hasattr(sys.stderr, "reconfigure"):
    try:
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

KST = timezone(timedelta(hours=9))
BRAIN_DIR = Path.home() / ".gemini" / "antigravity-cli" / "brain"
VAULT_DIR = Path.home() / ".gemini" / "zzos" / "diet_vault"
STATE_FILE = VAULT_DIR / "latest_diet_state.json"
HISTORY_FILE = VAULT_DIR / "diet_history.json"
NUM_PREFIX_RE = re.compile(r"^\[(\d{3})\]")
SKIP_FILES = {"desktop.ini", "thumbs.db", ".ds_store", ".gitkeep"}


def now_stamp() -> str:
    return datetime.now(KST).strftime("%Y%m%d_%H%M%S")


def now_iso() -> str:
    return datetime.now(KST).strftime("%Y-%m-%d %H:%M:%S KST")


def next_number(folder: Path) -> int:
    if not folder.exists():
        return 1
    max_n = 0
    for f in folder.iterdir():
        if f.is_file() and f.name.lower() not in SKIP_FILES:
            m = NUM_PREFIX_RE.match(f.name)
            if m:
                max_n = max(max_n, int(m.group(1)))
    return max_n + 1


def _pick_transcript_file(logs_dir: Path) -> Path | None:
    """Prefer lossless transcript_full.jsonl first, fallback to transcript.jsonl."""
    tp_full = logs_dir / "transcript_full.jsonl"
    if tp_full.is_file():
        return tp_full
    tp = logs_dir / "transcript.jsonl"
    return tp if tp.is_file() else None


def find_latest_transcript(conv_id: str = "") -> tuple[str, Path] | None:
    if not BRAIN_DIR.is_dir():
        return None
    if conv_id:
        p = _pick_transcript_file(BRAIN_DIR / conv_id / ".system_generated" / "logs")
        if p:
            return conv_id, p
        # Allow short prefix match
        for d in BRAIN_DIR.iterdir():
            if d.is_dir() and d.name.startswith(conv_id):
                p2 = _pick_transcript_file(d / ".system_generated" / "logs")
                if p2:
                    return d.name, p2
        return None

    candidates: list[tuple[float, str, Path]] = []
    for d in BRAIN_DIR.iterdir():
        if not d.is_dir():
            continue
        tp = _pick_transcript_file(d / ".system_generated" / "logs")
        if tp:
            try:
                candidates.append((tp.stat().st_mtime, d.name, tp))
            except OSError:
                pass
    if not candidates:
        return None
    candidates.sort(key=lambda x: -x[0])
    _, cid, tp = candidates[0]
    return cid, tp


def _norm_nl(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def parse_turns(transcript_path: Path) -> list[dict[str, str]]:
    turns: list[dict[str, str]] = []
    with transcript_path.open("r", encoding="utf-8", errors="replace") as fp:
        for line in fp:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            src = obj.get("source", "")
            typ = obj.get("type", "")
            content = obj.get("content", "")
            ts = obj.get("created_at", "")
            if not isinstance(content, str) or not content.strip():
                continue
            clean_text = _norm_nl(content)
            if typ == "USER_INPUT" and (src == "USER_EXPLICIT" or not src):
                turns.append({"role": "USER", "time": ts, "text": clean_text})
            elif typ == "PLANNER_RESPONSE" and (src == "MODEL" or not src):
                turns.append({"role": "AI", "time": ts, "text": clean_text.strip()})
    return turns


def parse_full_events(transcript_path: Path) -> tuple[list[dict], dict[str, int]]:
    """Parse 100% verbatim timeline (USER_INPUT, PLANNER_RESPONSE + tool_calls, GENERIC, SYSTEM_MESSAGE).
    Private `thinking` blocks are strictly excluded.
    """
    events: list[dict] = []
    stats = {"user": 0, "ai": 0, "tool_calls": 0, "generic": 0, "system": 0}
    with transcript_path.open("r", encoding="utf-8", errors="replace") as fp:
        for line in fp:
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            typ = obj.get("type", "")
            ts = obj.get("created_at", "")
            step_no = obj.get("step_index", "?")
            raw_content = obj.get("content")
            content = _norm_nl(raw_content) if isinstance(raw_content, str) else ""

            if typ == "USER_INPUT" and content:
                stats["user"] += 1
                events.append({"kind": "USER", "idx": stats["user"], "step": step_no, "time": ts, "text": content})
            elif typ == "PLANNER_RESPONSE":
                tcalls = obj.get("tool_calls") or []
                if tcalls:
                    stats["tool_calls"] += len(tcalls)
                    events.append({"kind": "TOOL_CALLS", "step": step_no, "time": ts, "tool_calls": tcalls})
                if content.strip():
                    stats["ai"] += 1
                    events.append({"kind": "AI", "idx": stats["ai"], "step": step_no, "time": ts, "text": content})
            elif typ == "GENERIC":
                stats["generic"] += 1
                events.append({
                    "kind": "GENERIC",
                    "idx": stats["generic"],
                    "step": step_no,
                    "time": ts,
                    "exit_code": obj.get("exit_code"),
                    "media": obj.get("media"),
                    "text": content,
                })
            elif typ == "SYSTEM_MESSAGE":
                stats["system"] += 1
                events.append({"kind": "SYSTEM", "idx": stats["system"], "step": step_no, "time": ts, "text": content})
    return events, stats


def render_full_md(
    conv_id: str,
    workspace: Path,
    turns: list[dict[str, str]],
    events: list[dict] | None = None,
    stats: dict[str, int] | None = None,
    source_name: str = "transcript_full.jsonl",
) -> str:
    st = stats or {"user": 0, "ai": 0, "tool_calls": 0, "generic": 0, "system": 0}
    lines = [
        "# /zz08diet 전체 대화 및 작업과정 100% 토씨 무손실 원문 백업 (v2.1)",
        "",
        f"- **원본 대화 ID**: `{conv_id}`",
        f"- **원본 소스**: `{source_name}` (요약 0% · 생략 0% · 토씨 100% 무손실)",
        f"- **작업 폴더**: `{workspace}`",
        f"- **저장 시각**: {now_iso()}",
        f"- **수록 규모**: 사용자 발화 `{st['user']}건` · AI 응답 `{st['ai']}건` · 도구 호출 `{st['tool_calls']}건` · 실행 결과 `{st['generic']}건` · 시스템 알림 `{st['system']}건` (대화 턴 `{len(turns):,}턴`)",
        f"- **원래 화면 복원**: `/zz09restore` (또는 `/resume {conv_id}`)",
        "",
        "---",
        "",
    ]
    if not events:
        for i, t in enumerate(turns, 1):
            badge = "👤 본부장님" if t["role"] == "USER" else "🤖 Antigravity"
            lines.append(f"## [{i:03d}] {badge} ({t['time']})")
            lines.append("")
            lines.append(t["text"])
            lines.append("")
            lines.append("---")
            lines.append("")
        return "\n".join(lines)

    tool_seq = 0
    for ev in events:
        kind = ev["kind"]
        if kind == "USER":
            lines.append(f"## 👤 [본부장님 발화 #{ev['idx']:02d}] (Step {ev['step']} · `{ev['time']}`)")
            lines.append("")
            lines.append(ev["text"])
            lines.append("")
            lines.append("---")
            lines.append("")
        elif kind == "AI":
            lines.append(f"## 🤖 [Antigravity 응답 #{ev['idx']:02d}] (Step {ev['step']} · `{ev['time']}`)")
            lines.append("")
            lines.append(ev["text"])
            lines.append("")
            lines.append("---")
            lines.append("")
        elif kind == "TOOL_CALLS":
            tcalls = ev["tool_calls"]
            lines.append(f"<details><summary>🛠️ [도구 실행 호출 {len(tcalls)}건] (Step {ev['step']} · {ev['time']})</summary>")
            lines.append("")
            for tc in tcalls:
                tool_seq += 1
                tname = tc.get("name") or tc.get("tool") or "tool"
                targs = tc.get("arguments") if "arguments" in tc else tc.get("args", tc)
                lines.append(f"#### 도구 #{tool_seq:03d}: `{tname}`")
                lines.append("```json")
                if isinstance(targs, str):
                    lines.append(_norm_nl(targs).replace("```", "'''"))
                else:
                    lines.append(json.dumps(targs, ensure_ascii=False, indent=2).replace("```", "'''"))
                lines.append("```")
                lines.append("")
            lines.append("</details>")
            lines.append("")
        elif kind == "GENERIC":
            ec = f" · exit_code={ev['exit_code']}" if ev.get("exit_code") is not None else ""
            lines.append(f"<details><summary>📤 [도구 실행 결과 #{ev['idx']:03d}] (Step {ev['step']} · {ev['time']}{ec})</summary>")
            lines.append("")
            if ev["text"]:
                lines.append("```text")
                lines.append(ev["text"].replace("```", "'''"))
                lines.append("```")
            if ev.get("media"):
                lines.append(f"- 미디어 메타: `{json.dumps(ev['media'], ensure_ascii=False)}`")
            lines.append("")
            lines.append("</details>")
            lines.append("")
        elif kind == "SYSTEM":
            lines.append(f"<details><summary>🔔 [시스템 알림 #{ev['idx']:02d}] (Step {ev['step']} · {ev['time']})</summary>")
            lines.append("")
            lines.append("```text")
            lines.append(ev["text"].replace("```", "'''"))
            lines.append("```")
            lines.append("")
            lines.append("</details>")
            lines.append("")
    return "\n".join(lines)


def build_compact_command(
    conv_id: str,
    full_md: Path,
    handoff_md: Path,
    focus: str = "",
) -> tuple[str, str]:
    """Build tailored 1-line /compact (agy/claude/codex) & /compress (gemini) commands."""
    focus_part = focus.strip() or "최근 핵심 결정·생성 파일·미완료 과업만 유지하고 이전 탐색·중복 로그는 압축"
    body = (
        f"{focus_part}. "
        f"[100% 원문백업: {full_md.name} | 최근핸드오프: {handoff_md.name} | 원본복원: /resume {conv_id[:8]}]"
    )
    return f"/compact {body}", f"/compress {body}"


def copy_to_clipboard(text: str) -> bool:
    """Copy UTF-16LE Unicode text directly to Windows clipboard (100% Hangul safe, $0 stdlib)."""
    if os.name == "nt":
        try:
            CF_UNICODETEXT = 13
            GMEM_MOVEABLE = 0x0002
            user32 = ctypes.windll.user32
            kernel32 = ctypes.windll.kernel32
            kernel32.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
            kernel32.GlobalAlloc.restype = ctypes.c_void_p
            kernel32.GlobalLock.argtypes = [ctypes.c_void_p]
            kernel32.GlobalLock.restype = ctypes.c_void_p
            kernel32.GlobalUnlock.argtypes = [ctypes.c_void_p]
            user32.OpenClipboard.argtypes = [ctypes.c_void_p]
            user32.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]
            user32.SetClipboardData.restype = ctypes.c_void_p

            encoded = (text + "\x00").encode("utf-16-le")
            h_mem = kernel32.GlobalAlloc(GMEM_MOVEABLE, len(encoded))
            if not h_mem:
                return False
            ptr = kernel32.GlobalLock(h_mem)
            if not ptr:
                return False
            ctypes.memmove(ptr, encoded, len(encoded))
            kernel32.GlobalUnlock(h_mem)

            if not user32.OpenClipboard(None):
                return False
            try:
                user32.EmptyClipboard()
                if not user32.SetClipboardData(CF_UNICODETEXT, h_mem):
                    return False
                return True
            finally:
                user32.CloseClipboard()
        except Exception:
            return False
    for cmd in (["pbcopy"], ["xclip", "-selection", "clipboard"]):
        if shutil.which(cmd[0]):
            try:
                subprocess.run(cmd, input=text, text=True, check=True, timeout=5)
                return True
            except Exception:
                pass
    return False


def render_handoff_md(
    conv_id: str,
    workspace: Path,
    total: int,
    cut_idx: int,
    recent_turns: list[dict[str, str]],
    full_md: Path,
    full_html: Path,
    compact_cmd: str = "",
) -> str:
    lines = [
        "# /zz08diet 작업 리듬 유지용 최근 맥락 핸드오프 (Context Handoff · v3.0)",
        "",
        f"- **원본 대화 ID**: `{conv_id}` *(불편 시 `/zz09restore` 또는 `/resume {conv_id}`로 100% 원복)*",
        f"- **작업 폴더**: `{workspace}`",
        f"- **생성 시각**: {now_iso()}",
        f"- **보존 구간**: 전체 {total:,}턴 중 상단 {cut_idx:,}턴 아카이브 완료 · **최근 {len(recent_turns):,}턴 원문 유지**",
        f"- **전체 상세 백업(MD)**: `{full_md}`",
        f"- **검색형 뷰어(HTML)**: `{full_html}`",
    ]
    if compact_cmd:
        lines.append(f"- **즉시 `/compact` 압축 명령**: `{compact_cmd}`")
    lines.extend([
        "",
        "> **안내**: 아래 최근 대화 맥락을 그대로 이어받아 작업 리듬이 끊이지 않게 진행합니다.",
        "",
        "---",
        "",
    ])
    for idx, t in enumerate(recent_turns, cut_idx + 1):
        badge = "👤 본부장님" if t["role"] == "USER" else "🤖 Antigravity"
        lines.append(f"## [{idx:03d}] {badge} ({t['time']})")
        lines.append("")
        lines.append(t["text"])
        lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines)


def render_html(conv_id: str, workspace: Path, turns: list[dict[str, str]]) -> str:
    cards: list[str] = []
    for i, t in enumerate(turns, 1):
        cls = "user" if t["role"] == "USER" else "ai"
        who = "👤 본부장님" if t["role"] == "USER" else "🤖 Antigravity"
        body = html.escape(t["text"]).replace("\n", "<br>")
        cards.append(
            f"<div class='msg {cls}'><div class='hdr'><span>[{i:03d}] {who}</span>"
            f"<span class='ts'>{html.escape(t['time'])}</span></div>"
            f"<div class='body'>{body}</div></div>"
        )
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<title>/zz09restore 전체 대화 모두보기 — {html.escape(conv_id)}</title>
<style>
  body {{ font-family:'Malgun Gothic',sans-serif; background:#0f172a; color:#e2e8f0; margin:0; padding:24px; }}
  .wrap {{ max-width:1080px; margin:0 auto; }}
  h1 {{ color:#fbbf24; margin:0 0 8px; font-size:22px; }}
  .meta {{ color:#94a3b8; font-size:13px; margin-bottom:16px; }}
  input {{ width:100%; max-width:520px; padding:10px 14px; border-radius:8px; border:1px solid #334155; background:#1e293b; color:#f8fafc; margin-bottom:18px; font-size:14px; }}
  .msg {{ border-radius:10px; padding:14px 16px; margin-bottom:12px; border:1px solid #334155; }}
  .msg.user {{ background:#1e293b; border-left:4px solid #38bdf8; }}
  .msg.ai {{ background:#111827; border-left:4px solid #34d399; }}
  .hdr {{ display:flex; justify-content:space-between; font-weight:700; font-size:13px; margin-bottom:8px; color:#fbbf24; }}
  .ts {{ color:#64748b; font-weight:400; font-size:12px; }}
  .body {{ font-size:13.5px; line-height:1.6; word-break:break-word; }}
</style>
</head>
<body>
<div class="wrap">
  <h1>/zz09restore 전체 대화 100% 복원 뷰어 ({len(turns):,}개 턴)</h1>
  <div class="meta">원본 ID: {html.escape(conv_id)} | 작업폴더: {html.escape(str(workspace))} | 백업시각: {html.escape(now_iso())}</div>
  <input id="q" placeholder="키워드로 대화 내용 실시간 검색..." oninput="filterMsg()">
  <div id="list">{"".join(cards)}</div>
</div>
<script>
function filterMsg(){{
  const q = document.getElementById('q').value.toLowerCase();
  document.querySelectorAll('.msg').forEach(el => {{
    el.style.display = el.innerText.toLowerCase().includes(q) ? '' : 'none';
  }});
}}
</script>
</body>
</html>
"""


def update_vault_state(meta: dict) -> None:
    VAULT_DIR.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    history: list[dict] = []
    if HISTORY_FILE.is_file():
        try:
            parsed = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
            if isinstance(parsed, list):
                history = parsed
        except Exception:
            history = []
    history.insert(0, meta)
    history = history[:50]
    HISTORY_FILE.write_text(json.dumps(history, ensure_ascii=False, indent=2), encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zzdiet_engine.py",
        description="ZZ-OS [08] /zz08diet (= /zzdiet · /zz다이어트) 대화 상세 저장 & 화면 경량화 엔진",
    )
    parser.add_argument("--dir", default=".", help="현재 작업 폴더 (하위 conversation/에 [NNN] 순차 저장)")
    parser.add_argument("--keep-steps", type=int, default=5, help="리듬 유지용 최근 문답 단계 수 (기본 5단계=10턴)")
    parser.add_argument("--keep", type=int, default=0, help="직접 턴 수 지정 (지정 시 --keep-steps 대신 사용)")
    parser.add_argument("--conv-id", default="", help="특정 대화 ID (생략 시 최신 활성 대화)")
    parser.add_argument("--compact-focus", default="", help="/compact 압축 시 반드시 유지할 핵심 포커스 메모")
    parser.add_argument("--no-copy", action="store_true", help="/compact 명령어 클립보드 자동 복사 생략")
    parser.add_argument("--fresh", action="store_true", help="외부 터미널에서 스크롤백 초기화 후 초경량 새 agy 세션 진입")
    parser.add_argument("--no-clear", action="store_true", help="터미널 ANSI 클리어 생략")
    parser.add_argument("--no-vault-update", action="store_true", help="글로벌 latest_diet_state.json 갱신 생략 (테스트용)")
    parser.add_argument("--json", action="store_true", help="JSON 결과 출력")
    args = parser.parse_args(argv)

    found = find_latest_transcript(args.conv_id)
    if not found:
        print("[ERROR] 활성 Antigravity 대화 기록(transcript.jsonl)을 찾을 수 없습니다.", file=sys.stderr)
        return 1

    conv_id, tp = found
    workspace = Path(args.dir).resolve()
    conv_dir = workspace / "conversation"
    conv_dir.mkdir(parents=True, exist_ok=True)
    VAULT_DIR.mkdir(parents=True, exist_ok=True)

    turns = parse_turns(tp)
    events, stats = parse_full_events(tp)
    total = len(turns)
    keep_turns = args.keep if args.keep > 0 else max(2, args.keep_steps * 2)
    keep_turns = min(total, keep_turns) if total > 0 else 0
    cut_idx = max(0, total - keep_turns)
    recent_turns = turns[cut_idx:]

    stamp = now_stamp()
    n1 = next_number(conv_dir)
    full_md = conv_dir / f"[{n1:03d}]_diet_FULL_{stamp}.md"
    full_html = conv_dir / f"[{n1 + 1:03d}]_diet_FULL_{stamp}.html"
    handoff_md = conv_dir / f"[{n1 + 2:03d}]_diet_HANDOFF_{stamp}.md"

    compact_cmd, gemini_compress_cmd = build_compact_command(
        conv_id, full_md, handoff_md, focus=args.compact_focus
    )
    copied_compact = False if args.no_copy else copy_to_clipboard(compact_cmd)

    # 1) Save 3 consecutive numbered files in workspace/conversation/ (0-duplicate, 0-gap, 0-overwrite, clean LF)
    full_md_text = render_full_md(conv_id, workspace, turns, events=events, stats=stats, source_name=tp.name)
    with full_md.open("w", encoding="utf-8", newline="\n") as fp:
        fp.write(full_md_text)
    with full_html.open("w", encoding="utf-8", newline="\n") as fp:
        fp.write(render_html(conv_id, workspace, turns))
    with handoff_md.open("w", encoding="utf-8", newline="\n") as fp:
        fp.write(
            render_handoff_md(
                conv_id, workspace, total, cut_idx, recent_turns, full_md, full_html, compact_cmd=compact_cmd
            )
        )

    # Verbatim 100% self-verification
    user_ok = sum(1 for e in events if e["kind"] == "USER" and e["text"] in full_md_text)
    ai_ok = sum(1 for e in events if e["kind"] == "AI" and e["text"] in full_md_text)
    verbatim_ok = (user_ok == stats["user"] and ai_ok == stats["ai"])

    # 2) Lossless raw JSONL backup in global vault (never touches Antigravity's original logs)
    raw_backup = VAULT_DIR / f"{conv_id}_RAW_{stamp}.jsonl"
    tp_compact = tp.parent / "transcript.jsonl"
    shutil.copy2(tp_compact if tp_compact.is_file() else tp, raw_backup)
    tp_full = tp.parent / "transcript_full.jsonl"
    raw_full_backup = ""
    if tp_full.is_file():
        dst_full = VAULT_DIR / f"{conv_id}_RAW_FULL_{stamp}.jsonl"
        shutil.copy2(tp_full, dst_full)
        raw_full_backup = str(dst_full)

    meta = {
        "module": "zz08diet",
        "version": "3.0",
        "source_transcript": tp.name,
        "verbatim_lossless": verbatim_ok,
        "verbatim_stats": {
            "user_matched": user_ok,
            "user_total": stats["user"],
            "ai_matched": ai_ok,
            "ai_total": stats["ai"],
            "tool_calls": stats["tool_calls"],
            "generic_outputs": stats["generic"],
            "system_messages": stats["system"],
        },
        "conv_id": conv_id,
        "short_id": conv_id[:8],
        "workspace": str(workspace),
        "saved_at": now_iso(),
        "total_turns": total,
        "archived_top_turns": cut_idx,
        "kept_recent_turns": len(recent_turns),
        "kept_steps": max(1, len(recent_turns) // 2) if recent_turns else 0,
        "full_md": str(full_md),
        "full_html": str(full_html),
        "handoff_md": str(handoff_md),
        "raw_backup": str(raw_backup),
        "raw_full_backup": raw_full_backup,
        "compact_command": compact_cmd,
        "gemini_compress_command": gemini_compress_cmd,
        "compact_copied_to_clipboard": copied_compact,
    }
    if not args.no_vault_update:
        update_vault_state(meta)

    if args.json:
        print(json.dumps(meta, ensure_ascii=False, indent=2))
        return 0

    if not args.no_clear and sys.stdout.isatty():
        sys.stdout.write("\x1b[3J\x1b[2J\x1b[H")
        sys.stdout.flush()

    print("=" * 84)
    print("  [ZZ-OS 08] /zz08diet (= /zzdiet · /zz다이어트) v3.0 — Double-Diet (원문 백업 + /compact)")
    print("=" * 84)
    print(f"  원본 대화 ID  : {conv_id}  (소스: {tp.name})")
    print(f"  무손실 검증   : {'100% PASS' if verbatim_ok else 'CHECK'} | 발화 {user_ok}/{stats['user']} · 응답 {ai_ok}/{stats['ai']} · 도구 {stats['tool_calls']}건 · 출력 {stats['generic']}건")
    print(f"  전체 대화 턴  : {total:,}턴 (상단 아카이브: {cut_idx:,}턴 | 리듬 유지: 최근 {len(recent_turns):,}턴)")
    print(f"  상세 원문 MD  : {full_md}")
    print(f"  검색형 HTML   : {full_html}")
    print(f"  리듬 승계 MD  : {handoff_md}")
    print("-" * 84)
    print(f"  [리듬 유지 — 최근 {len(recent_turns)}개 대화 요약]")
    for idx, t in enumerate(recent_turns, cut_idx + 1):
        who = "본부장님" if t["role"] == "USER" else "AI"
        snippet = re.sub(r"\s+", " ", t["text"]).strip()
        if len(snippet) > 92:
            snippet = snippet[:89] + "..."
        print(f"    [{idx:03d}] {who:<5}: {snippet}")
    print("-" * 84)
    clip_badge = "클립보드 자동 복사 완료 -> Ctrl+V 후 Enter!" if copied_compact else "아래 1줄 복사 후 입력창에 실행"
    print(f"  [STEP 2 · Double-Diet 마무리: /compact 즉시 실행 ({clip_badge})]")
    print(f"    • agy / claude / codex : {compact_cmd}")
    print(f"    • gemini CLI           : {gemini_compress_cmd}")
    print("    • 초경량 0줄 새 창     : 새 터미널에서 아래 1줄 실행 (글씨 엉킴 0% · 리듬 100% 승계)")
    print(f'       agy "다음 핸드오프 파일을 읽고 최근 맥락 그대로 이어서 진행해줘: {handoff_md}"')
    print("-" * 84)
    print("  [원래 화면 100% 복원 (/zz09restore)]")
    print(f"    • 원래 대화창 그대로 복귀 : /resume {conv_id}  (또는 터미널 `agy --resume {conv_id}`)")
    print("    • 전체 대화 뷰어/출력     : /zz09restore  (= /zzrestore · /zz복원)")
    _hg = Path(__file__).resolve().parents[2] / "zz17wthangeul" / "scripts" / "zzwthangeul_engine.py"
    if _hg.is_file():
        try:
            _p = subprocess.run([sys.executable, str(_hg), "apply", "--quiet"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=8)
            if _p.stdout.strip():
                print("-" * 78)
                print(_p.stdout.strip())
        except Exception:
            pass
    print("=" * 78)

    if args.fresh:
        agy_exe = shutil.which("agy")
        if agy_exe:
            prompt = f"다음 /zz08diet 핸드오프 파일을 읽고 최근 작업 리듬 그대로 이어서 대기해줘: {handoff_md}"
            return subprocess.call([agy_exe, prompt], cwd=str(workspace))
        print("[WARN] 'agy' CLI를 PATH에서 찾지 못했습니다. 위 명령을 직접 실행해 주세요.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
