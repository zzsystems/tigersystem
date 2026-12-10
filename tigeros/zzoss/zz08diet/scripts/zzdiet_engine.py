#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS Module 08: /zz08diet (= /zzdiet · /zz다이어트)
===============================================================================
터미널 대화 경량화 · conversation/[001]~[999] 상세 무손실 저장 · 최근 N단계 리듬 유지 엔진 (v2.0)

[핵심 기능]
1. 현재 활성 Antigravity 대화(transcript.jsonl + transcript_full.jsonl)를 100% 무손실 파싱
2. 현재 작업 폴더의 `conversation/`에 /zz01basecamp 채번 규격(누락 0 · 중첩 0 · 덮어쓰기 0)으로 3종 저장:
   - [NNN]_diet_FULL_<시각>.md      : 1번 턴~현재까지 전체 원문
   - [NNN+1]_diet_FULL_<시각>.html  : 키워드 검색·필터 가능 다크 채팅 뷰어
   - [NNN+2]_diet_HANDOFF_<시각>.md : 작업 리듬 유지용 최근 K단계(기본 5단계=10턴) 원문 + 복원 정보
3. 글로벌 금고(`~/.gemini/zzos/diet_vault/`)에 원본 JSONL 백업 및 `latest_diet_state.json` 포인터 기록
   -> 언제든 `/zz09restore` (= /zzrestore · /zz복원)로 원본 대화(`/resume <ID>`) 및 전체 뷰어 100% 복원
4. 실제 화면 길이 축소 지원:
   - 현재 채팅창: 최근 K단계 리듬 요약 출력 + `/compact` 병행 안내
   - 초경량 새 창(`--fresh`): HANDOFF 파일 기반 새 `agy` 창 즉시 진입(스크롤 0줄 · 리듬 100% 승계)

Zero external dependencies (Python 3 standard library only · 100% portable).
===============================================================================
"""
from __future__ import annotations

import argparse
import html
import json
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


def find_latest_transcript(conv_id: str = "") -> tuple[str, Path] | None:
    if not BRAIN_DIR.is_dir():
        return None
    if conv_id:
        p = BRAIN_DIR / conv_id / ".system_generated" / "logs" / "transcript.jsonl"
        if p.is_file():
            return conv_id, p
        # Allow short prefix match
        for d in BRAIN_DIR.iterdir():
            if d.is_dir() and d.name.startswith(conv_id):
                p2 = d / ".system_generated" / "logs" / "transcript.jsonl"
                if p2.is_file():
                    return d.name, p2
        return None

    candidates: list[tuple[float, str, Path]] = []
    for d in BRAIN_DIR.iterdir():
        if not d.is_dir():
            continue
        tp = d / ".system_generated" / "logs" / "transcript.jsonl"
        if tp.is_file():
            try:
                candidates.append((tp.stat().st_mtime, d.name, tp))
            except OSError:
                pass
    if not candidates:
        return None
    candidates.sort(key=lambda x: -x[0])
    _, cid, tp = candidates[0]
    return cid, tp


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
            if src == "USER_EXPLICIT" and typ == "USER_INPUT":
                text = content
                if "<USER_REQUEST>" in text and "</USER_REQUEST>" in text:
                    text = text.split("<USER_REQUEST>", 1)[1].split("</USER_REQUEST>", 1)[0].strip()
                turns.append({"role": "USER", "time": ts, "text": text})
            elif src == "MODEL" and typ == "PLANNER_RESPONSE":
                turns.append({"role": "AI", "time": ts, "text": content.strip()})
    return turns


def render_full_md(conv_id: str, workspace: Path, turns: list[dict[str, str]]) -> str:
    lines = [
        "# /zz08diet 전체 대화 100% 상세 무손실 백업",
        "",
        f"- **원본 대화 ID**: `{conv_id}`",
        f"- **작업 폴더**: `{workspace}`",
        f"- **저장 시각**: {now_iso()}",
        f"- **총 대화 턴**: {len(turns):,}턴",
        f"- **원래 화면 복원**: `/zz09restore` (또는 `/resume {conv_id}`)",
        "",
        "---",
        "",
    ]
    for i, t in enumerate(turns, 1):
        badge = "👤 본부장님" if t["role"] == "USER" else "🤖 Antigravity"
        lines.append(f"## [{i:03d}] {badge} ({t['time']})")
        lines.append("")
        lines.append(t["text"])
        lines.append("")
        lines.append("---")
        lines.append("")
    return "\n".join(lines)


def render_handoff_md(
    conv_id: str,
    workspace: Path,
    total: int,
    cut_idx: int,
    recent_turns: list[dict[str, str]],
    full_md: Path,
    full_html: Path,
) -> str:
    lines = [
        "# /zz08diet 작업 리듬 유지용 최근 맥락 핸드오프 (Context Handoff)",
        "",
        f"- **원본 대화 ID**: `{conv_id}` *(불편 시 `/zz09restore` 또는 `/resume {conv_id}`로 100% 원복)*",
        f"- **작업 폴더**: `{workspace}`",
        f"- **생성 시각**: {now_iso()}",
        f"- **보존 구간**: 전체 {total:,}턴 중 상단 {cut_idx:,}턴 아카이브 완료 · **최근 {len(recent_turns):,}턴 원문 유지**",
        f"- **전체 상세 백업(MD)**: `{full_md}`",
        f"- **검색형 뷰어(HTML)**: `{full_html}`",
        "",
        "> **안내**: 아래 최근 대화 맥락을 그대로 이어받아 작업 리듬이 끊이지 않게 진행합니다.",
        "",
        "---",
        "",
    ]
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

    # 1) Save 3 consecutive numbered files in workspace/conversation/ (0-duplicate, 0-gap, 0-overwrite)
    full_md.write_text(render_full_md(conv_id, workspace, turns), encoding="utf-8")
    full_html.write_text(render_html(conv_id, workspace, turns), encoding="utf-8")
    handoff_md.write_text(
        render_handoff_md(conv_id, workspace, total, cut_idx, recent_turns, full_md, full_html),
        encoding="utf-8",
    )

    # 2) Lossless raw JSONL backup in global vault (never touches Antigravity's original logs)
    raw_backup = VAULT_DIR / f"{conv_id}_RAW_{stamp}.jsonl"
    shutil.copy2(tp, raw_backup)
    tp_full = tp.parent / "transcript_full.jsonl"
    raw_full_backup = ""
    if tp_full.is_file():
        dst_full = VAULT_DIR / f"{conv_id}_RAW_FULL_{stamp}.jsonl"
        shutil.copy2(tp_full, dst_full)
        raw_full_backup = str(dst_full)

    meta = {
        "module": "zz08diet",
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
    }
    if not args.no_vault_update:
        update_vault_state(meta)

    if args.json:
        print(json.dumps(meta, ensure_ascii=False, indent=2))
        return 0

    if not args.no_clear and sys.stdout.isatty():
        sys.stdout.write("\x1b[3J\x1b[2J\x1b[H")
        sys.stdout.flush()

    print("=" * 78)
    print("  [ZZ-OS 08] /zz08diet (= /zzdiet · /zz다이어트) — 상세 저장 & 화면 경량화 완료")
    print("=" * 78)
    print(f"  원본 대화 ID  : {conv_id}")
    print(f"  전체 대화 턴  : {total:,}턴 (상단 아카이브: {cut_idx:,}턴 | 리듬 유지: 최근 {len(recent_turns):,}턴)")
    print(f"  상세 원문 MD  : {full_md}")
    print(f"  검색형 HTML   : {full_html}")
    print(f"  리듬 승계 MD  : {handoff_md}")
    print("-" * 78)
    print(f"  [리듬 유지 — 최근 {len(recent_turns)}개 대화 요약]")
    for idx, t in enumerate(recent_turns, cut_idx + 1):
        who = "본부장님" if t["role"] == "USER" else "AI"
        snippet = re.sub(r"\s+", " ", t["text"]).strip()
        if len(snippet) > 92:
            snippet = snippet[:89] + "..."
        print(f"    [{idx:03d}] {who:<5}: {snippet}")
    print("-" * 78)
    print("  [화면 길이 줄이기 2가지 방법]")
    print("    1) 현재 창 유지 경량화 : 입력창에 `/compact` 실행 (AI 문맥 즉시 압축)")
    print("    2) 완전 0줄 새 창 진입 : 새 터미널에서 아래 1줄 실행 (글씨 엉킴 0% · 리듬 100% 승계)")
    print(f'       agy "다음 핸드오프 파일을 읽고 최근 맥락 그대로 이어서 진행해줘: {handoff_md}"')
    print("-" * 78)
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
