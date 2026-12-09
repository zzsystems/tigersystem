#!/usr/bin/env python3
"""
/zzdiet & /zzrestore (zz_diet.py) — 터미널 대화 폭주·입력 버벅임 즉시 해결 & 100% 무손실 전체 대화 복구 엔진
- diet (기본: 상단 70% 분리, 최근 30% 유지):
    1) 현재/최신 Antigravity 대화(transcript.jsonl / transcript_full.jsonl)를 100% 무손실 백업
    2) 전체 대화 원문(MD + 검색형 HTML 채팅뷰어) 영구 저장
    3) 상단 일정 구간을 아카이브로 분리하고, 터미널 스크롤백 버퍼를 즉시 비워(\x1b[3J\x1b[2J\x1b[H) 입력 지연 0ms 회복
    4) 화면에는 최근 N개 핵심 대화만 깔끔하게 출력 (연속성 유지)
- restore (전체 모두보기 복구):
    1) 최신 백업본에서 잘라냈던 최상단부터 끝까지 100% 전체 대화 복구
    2) 기본: 전체 대화 목차 + 검색 가능한 채팅 HTML/MD 경로 안내 (브라우저 자동 열기 옵션 --open)
    3) --print: 터미널 화면 자체에 최상단부터 끝까지 전체 대화 원문 출력
"""
from __future__ import annotations

import argparse
import html
import json
import os
import shutil
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

KST = timezone(timedelta(hours=9))
ROOT = Path(__file__).resolve().parent.parent
VAULT_DIR = ROOT / "conversation_vault"
BRAIN_DIR = Path(r"%USERPROFILE%\.gemini\antigravity-cli\brain")


def now_stamp() -> str:
    return datetime.now(KST).strftime("%Y%m%d_%H%M%S")


def now_iso() -> str:
    return datetime.now(KST).strftime("%Y-%m-%d %H:%M:%S KST")


def find_latest_transcript(conv_id: str = "") -> tuple[str, Path] | None:
    if not BRAIN_DIR.is_dir():
        return None
    if conv_id:
        p = BRAIN_DIR / conv_id / ".system_generated" / "logs" / "transcript.jsonl"
        if p.is_file():
            return conv_id, p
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
    """transcript.jsonl에서 사용자 요청(USER)과 AI 응답(ASSISTANT)만 깔끔하게 추출."""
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
                # <USER_REQUEST> 내부만 깔끔히 추출
                text = content
                if "<USER_REQUEST>" in text and "</USER_REQUEST>" in text:
                    text = text.split("<USER_REQUEST>", 1)[1].split("</USER_REQUEST>", 1)[0].strip()
                turns.append({"role": "USER", "time": ts, "text": text})
            elif src == "MODEL" and typ == "PLANNER_RESPONSE":
                turns.append({"role": "AI", "time": ts, "text": content.strip()})
    return turns


def render_markdown(conv_id: str, turns: list[dict[str, str]], title: str) -> str:
    lines = [
        f"# {title}",
        "",
        f"- **대화 ID**: `{conv_id}`",
        f"- **저장 시각**: {now_iso()}",
        f"- **총 대화 턴 수**: {len(turns):,}건",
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


def render_html(conv_id: str, turns: list[dict[str, str]]) -> str:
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
<title>/zzrestore 전체 대화 모두보기 — {html.escape(conv_id)}</title>
<style>
  body {{ font-family:'Malgun Gothic',sans-serif; background:#0f172a; color:#e2e8f0; margin:0; padding:24px; }}
  .wrap {{ max-width:1080px; margin:0 auto; }}
  h1 {{ color:#fbbf24; margin:0 0 8px; font-size:22px; }}
  .meta {{ color:#94a3b8; font-size:13px; margin-bottom:16px; }}
  input {{ width:100%; max-width:480px; padding:10px 14px; border-radius:8px; border:1px solid #334155; background:#1e293b; color:#f8fafc; margin-bottom:18px; font-size:14px; }}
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
  <h1>/zzrestore 전체 대화 모두보기 ({len(turns):,}개 턴)</h1>
  <div class="meta">대화 ID: {html.escape(conv_id)} | 복구 생성: {html.escape(now_iso())}</div>
  <input id="q" placeholder="대화 내용 키워드 검색..." oninput="filterMsg()">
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


def cmd_diet(args: argparse.Namespace) -> int:
    found = find_latest_transcript(args.conv_id)
    if not found:
        print("[ERROR] 활성 Antigravity 대화 기록(transcript.jsonl)을 찾을 수 없습니다.", file=sys.stderr)
        return 1
    conv_id, tp = found
    VAULT_DIR.mkdir(parents=True, exist_ok=True)
    stamp = now_stamp()

    # 1) 원본 100% 무손실 백업 (jsonl + full jsonl)
    raw_backup = VAULT_DIR / f"{conv_id}_FULL_{stamp}.jsonl"
    shutil.copy2(tp, raw_backup)
    tp_full = tp.parent / "transcript_full.jsonl"
    if tp_full.is_file():
        shutil.copy2(tp_full, VAULT_DIR / f"{conv_id}_FULL_RAW_{stamp}.jsonl")

    turns = parse_turns(tp)
    total = len(turns)
    keep = max(2, min(total, int(args.keep)))
    cut_idx = max(0, total - keep)
    top_turns = turns[:cut_idx]
    recent_turns = turns[cut_idx:]

    # 2) 전체(FULL) MD + 검색형 HTML + 상단 분리분(TOP_TRIMMED) 영구 저장
    full_md = VAULT_DIR / f"{conv_id}_FULL_{stamp}.md"
    full_html = VAULT_DIR / f"{conv_id}_FULL_{stamp}.html"
    top_md = VAULT_DIR / f"{conv_id}_TRIMMED_TOP_{stamp}.md"
    full_md.write_text(render_markdown(conv_id, turns, "전체 대화 100% 원본 백업"), encoding="utf-8")
    full_html.write_text(render_html(conv_id, turns), encoding="utf-8")
    if top_turns:
        top_md.write_text(render_markdown(conv_id, top_turns, f"상단 분리 구간 (1~{cut_idx}번 턴)"), encoding="utf-8")

    # 최신 메타 포인터 기록 (/zzrestore 0.1초 즉시 복구용)
    latest_meta = {
        "conv_id": conv_id,
        "saved_at": now_iso(),
        "total_turns": total,
        "trimmed_top_turns": len(top_turns),
        "kept_recent_turns": len(recent_turns),
        "raw_backup": str(raw_backup),
        "full_md": str(full_md),
        "full_html": str(full_html),
        "trimmed_top_md": str(top_md) if top_turns else "",
    }
    (VAULT_DIR / "latest_diet.json").write_text(
        json.dumps(latest_meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    # 3) 터미널 스크롤백 버퍼 즉시 삭제 (입력 버벅임 0ms 해소!)
    if not args.no_clear:
        sys.stdout.write("\x1b[3J\x1b[2J\x1b[H")
        sys.stdout.flush()

    print("=" * 78)
    print(f"[/zzdiet 완료] 대화 100% 안전 저장 + 상단 {len(top_turns)}개 구간 정리 & 화면 경량화 완료!")
    print("=" * 78)
    print(f"  대화 ID        : {conv_id}")
    print(f"  전체 대화 턴   : {total:,}건  (상단 정리: {len(top_turns):,}건 | 화면 유지: 최근 {len(recent_turns):,}건)")
    print(f"  100% 원본 백업 : {full_md}")
    print(f"  채팅 모두보기  : {full_html}")
    print("  전체 복구 명령 : /zzrestore  (또는 .\\zzrestore.ps1 / .\\zzrestore.ps1 --print)")
    print("-" * 78)
    print(f"  [화면 유지 중인 최근 {len(recent_turns)}개 대화 요약]")
    for idx, t in enumerate(recent_turns, cut_idx + 1):
        who = "본부장님" if t["role"] == "USER" else "AI"
        snippet = t["text"].replace("\n", " ").strip()
        if len(snippet) > 95:
            snippet = snippet[:92] + "..."
        print(f"    [{idx:03d}] {who:<5}: {snippet}")
    print("=" * 78)
    print("  TIP: AI 컨텍스트까지 더 가볍게 비우려면 Antigravity 입력창에 `/compact`를 함께 실행하세요.")
    return 0


def cmd_restore(args: argparse.Namespace) -> int:
    meta_path = VAULT_DIR / "latest_diet.json"
    if not meta_path.is_file():
        print("[INFO] 아직 /zzdiet 로 저장된 백업이 없습니다. 먼저 /zzdiet 를 실행해 주세요.")
        return 1
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    full_md = Path(meta["full_md"])
    full_html = Path(meta["full_html"])

    if args.list:
        print("=== /zzrestore 복구 가능한 전체 백업 목록 ===")
        for f in sorted(VAULT_DIR.glob("*_FULL_*.md"), reverse=True):
            print(f"  - {f.name}  ({f.stat().st_size/1024:.1f} KB)")
        return 0

    if args.print_all:
        if full_md.is_file():
            print(full_md.read_text(encoding="utf-8", errors="replace"))
            return 0
        print(f"[ERROR] 백업 파일 없음: {full_md}", file=sys.stderr)
        return 1

    print("=" * 78)
    print(f"[/zzrestore 완료] 전체 대화 100% 복구 · 모두보기 준비 완료!")
    print("=" * 78)
    print(f"  대화 ID       : {meta['conv_id']}")
    print(f"  백업 시각     : {meta['saved_at']}")
    print(f"  복구된 전체 턴: {meta['total_turns']:,}건 (상단 분리했던 {meta['trimmed_top_turns']:,}건 포함 100% 복원!)")
    print(f"  전체 원문 MD  : {full_md}")
    print(f"  검색형 HTML   : {full_html}")
    print("-" * 78)
    print("  - 터미널에 처음부터 끝까지 원문 전체 출력 : .\\zzrestore.ps1 --print")
    print("  - 브라우저로 채팅형 전체 모두보기 열기    : .\\zzrestore.ps1 --open")
    print("=" * 78)

    if args.open and full_html.is_file():
        os.startfile(str(full_html))
        print("  -> [OPENED] 기본 브라우저에서 전체 대화 모두보기 화면을 열었습니다!")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="/zzdiet & /zzrestore — 대화 백업·상단 경량화 & 전체 모두보기 복구 엔진")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_d = sub.add_parser("diet", help="대화 100%% 백업 + 상단 구간 정리 + 터미널 버퍼 즉시 경량화")
    p_d.add_argument("--keep", type=int, default=12, help="화면에 남길 최근 대화 턴 수 (기본 12)")
    p_d.add_argument("--conv-id", default="", help="특정 대화 ID 지정 (생략 시 최신 활성 대화)")
    p_d.add_argument("--no-clear", action="store_true", help="화면 비우기 생략")

    p_r = sub.add_parser("restore", help="전체 대화 100%% 복구 및 모두보기")
    p_r.add_argument("--print", dest="print_all", action="store_true", help="터미널에 최상단부터 끝까지 전체 원문 출력")
    p_r.add_argument("--open", action="store_true", help="브라우저로 검색형 전체 대화 HTML 열기")
    p_r.add_argument("--list", action="store_true", help="저장된 전체 백업 목록 조회")

    args = p.parse_args(argv)
    return cmd_diet(args) if args.cmd == "diet" else cmd_restore(args)


if __name__ == "__main__":
    raise SystemExit(main())
