# -*- coding: utf-8 -*-
"""
/zz통합피드백 v1.1 핵심 실행 엔진 (zz_unified_feedback_engine.py — 독립 레드팀 감사 반영판)
- 제로 의존성 (Python 표준 라이브러리 전용, 유료 API $0.00)
- 전일(어제) 기준 일일 / 오늘 / 주간 / 월간 / 전월 / 분기 / 연간 / 사용자지정 구간 지원
- v1.1 레드팀 수정 반영:
  1) PII 민감정보 차단 게이트 (통장·신분증·이력서·결제 등 원문 마스킹 및 하네스 오권고 차단)
  2) BFS(deque.popleft) 탐색 + 정적 에셋 폴더(icons/templates/images/fonts) 가지치기로 스캔 절단 최소화
  3) SQL WHERE 절 AI 도메인 사전 필터(LIMIT 20000 사전 절단 제거) + 일반 웹 랜딩 타이틀 필터
  4) Antigravity transcript.jsonl 개별 턴 created_at 기준 정밀 기간 집계 + Codex CLI 수집기 실구현
  5) CAD/Physical AI 유형 A(웹 휘발) 포함 + 로그 정규화 점수(100점 동점 포화 해소)
  6) 90일 브라우저 삭제 절벽 방어 영구 원장(data/daily_metrics_ledger.jsonl) + 원클릭 결재(--decide)
"""

import argparse
import json
import math
import os
import re
import shutil
import sqlite3
import sys
import tempfile
from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlparse

BASE_DIR = Path(__file__).resolve().parent.parent
TIGERZZOS_ROOT = BASE_DIR.parent
ENGINE_DIR = TIGERZZOS_ROOT / "zz_lib"
if str(ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(ENGINE_DIR))
from tiger_case_norm import canonical_division, same_division

MANIFEST_PATH = BASE_DIR / "manifest.json"
SOURCES_PATH = BASE_DIR / "config" / "ai_sources.json"
DECISIONS_PATH = BASE_DIR / "config" / "asset_decisions.json"
MANUAL_INBOX_PATH = BASE_DIR / "config" / "manual_ai_inbox.jsonl"
DAILY_LEDGER_PATH = BASE_DIR / "data" / "daily_metrics_ledger.jsonl"
REPORTS_DIR = BASE_DIR / "reports"
RESULT_ROOT_DIR = TIGERZZOS_ROOT / "zz_result" / "zz통합피드백"
SHARED_TELEMETRY_PATH = TIGERZZOS_ROOT / "zz_우리팀" / "config" / "usage_telemetry.jsonl"

WEBKIT_EPOCH_OFFSET_SEC = 11644473600

PERIOD_ALIASES = {
    "daily": "daily", "일일": "daily", "전일": "daily", "어제": "daily",
    "today": "today", "오늘": "today", "금일": "today",
    "weekly": "weekly", "주간": "weekly", "주": "weekly",
    "monthly": "monthly", "월간": "monthly", "월": "monthly",
    "last-month": "last-month", "전월": "last-month",
    "quarterly": "quarterly", "분기": "quarterly",
    "yearly": "yearly", "연간": "yearly", "년": "yearly"
}

PERIOD_LABELS = {
    "daily": "일일 (전일 기준)",
    "today": "금일 실시간",
    "weekly": "주간 (전일 기준 최근 7일)",
    "monthly": "월간 (전일 기준 최근 30일)",
    "last-month": "전월 전체",
    "quarterly": "분기 (전일 기준 최근 90일)",
    "yearly": "연간 (전일 기준 최근 365일)",
    "custom": "사용자 지정 구간"
}

PERIOD_RESULT_MAP = {
    "daily": ("일일", "일일"),
    "today": ("일일", "오늘"),
    "weekly": ("주간", "주간"),
    "monthly": ("월간", "월간"),
    "last-month": ("월간", "전월"),
    "quarterly": ("분기", "분기"),
    "yearly": ("연간", "연간"),
    "custom": ("지정", "지정")
}

PRUNE_DIRS = {
    "node_modules", "__pycache__", ".git", ".venv", "venv",
    ".system_generated", "zzarchive", "reports", ".pytest_cache",
    ".mypy_cache", "dist", "build", ".next", "tmp", "temp",
    "site-packages", "lib", "libs", "packages", "frames",
    "clips", "chunks", "cache", ".cache", "ffmpeg", "models",
    "weights", "checkpoints", "assets_raw", "backup", "backups",
    "logs", "objects", "refs", "blobs", "crops",
    "icons", "templates", "images", "fonts", "tabler-filled", "tabler-outline",
    "phosphor", "static", "public", "media_cache"
}

IGNORE_DOWNLOAD_EXTS = {".exe", ".msi", ".msix", ".crdownload", ".tmp", ".lnk", ".ini", ".part"}
AI_DOWNLOAD_CANDIDATE_EXTS = {".py", ".ps1", ".ipynb", ".html", ".md", ".pdf", ".docx", ".hwpx", ".pptx", ".stl", ".step", ".dwg", ".dxf", ".3dm", ".gh", ".kicad_pcb", ".json", ".svg", ".mp4", ".mp3", ".wav", ".zip"}


def load_json(path: Path, default: dict | None = None) -> dict:
    if not path.exists():
        return default if default is not None else {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(path.suffix + f".{os.getpid()}.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)


def save_json(path: Path, data: dict) -> None:
    atomic_write_text(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def record_telemetry(action: str, detail: str = "") -> None:
    rec = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "module_id": "zz_통합피드백",
        "action": action,
        "status": "OK",
        "detail": detail
    }
    try:
        SHARED_TELEMETRY_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(SHARED_TELEMETRY_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except OSError:
        pass


def append_daily_ledger(period_key: str, start_dt: datetime, end_dt: datetime, summary: dict) -> None:
    """Chrome 90일 자동 삭제 절벽 방어용 영구 실적 요약 원장 축적."""
    DAILY_LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
    entry = {
        "recorded_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "period": period_key,
        "start": start_dt.strftime("%Y-%m-%d"),
        "end": end_dt.strftime("%Y-%m-%d"),
        "summary": summary
    }
    try:
        with open(DAILY_LEDGER_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    except OSError:
        pass


def is_privacy_sensitive(text: str, privacy_keywords: list[str]) -> bool:
    tl = text.lower()
    return any(k.lower() in tl for k in privacy_keywords)


def compute_period_window(period_raw: str, start_str: str | None, end_str: str | None) -> tuple[str, datetime, datetime]:
    now = datetime.now()
    today_start = now.replace(hour=0, minute=0, second=0, microsecond=0)
    yesterday_start = today_start - timedelta(days=1)
    yesterday_end = today_start - timedelta(seconds=1)

    if start_str and end_str:
        s = datetime.strptime(start_str, "%Y-%m-%d").replace(hour=0, minute=0, second=0)
        e = datetime.strptime(end_str, "%Y-%m-%d").replace(hour=23, minute=59, second=59)
        return "custom", s, e

    p = PERIOD_ALIASES.get(period_raw.strip().lower(), "daily")
    if p == "daily":
        return p, yesterday_start, yesterday_end
    if p == "today":
        return p, today_start, now
    if p == "weekly":
        return p, yesterday_start - timedelta(days=6), yesterday_end
    if p == "monthly":
        return p, yesterday_start - timedelta(days=29), yesterday_end
    if p == "last-month":
        first_this_month = today_start.replace(day=1)
        last_prev_month_end = first_this_month - timedelta(seconds=1)
        first_prev_month = last_prev_month_end.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
        return p, first_prev_month, last_prev_month_end
    if p == "quarterly":
        return p, yesterday_start - timedelta(days=89), yesterday_end
    if p == "yearly":
        return p, yesterday_start - timedelta(days=364), yesterday_end
    return "daily", yesterday_start, yesterday_end


def parse_iso_ts(val: str) -> float | None:
    if not val:
        return None
    try:
        s = val.replace("Z", "+00:00")
        dt = datetime.fromisoformat(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.timestamp()
    except Exception:
        return None


def collect_antigravity(brain_dir_str: str, start_ts: float, end_ts: float, privacy_keywords: list[str]) -> dict:
    """Antigravity brain/ 대화 세션을 개별 턴 created_at 타임스탬프 기준으로 정밀 집계."""
    brain_dir = Path(brain_dir_str)
    sessions = []
    parse_errors = 0
    if not brain_dir.exists():
        return {"channel": "Antigravity", "available": False, "sessions": [], "count": 0, "total_user_turns": 0, "parse_errors": 0}

    for conv_dir in brain_dir.iterdir():
        if not conv_dir.is_dir():
            continue
        transcript = conv_dir / ".system_generated" / "logs" / "transcript.jsonl"
        try:
            st = (transcript if transcript.exists() else conv_dir).stat()
        except OSError:
            continue
        # 파일 최종 수정일이 조회 시작일보다 이전이면 스킵 (고속 가지치기)
        if st.st_mtime < start_ts:
            continue

        turns_in_window = 0
        latest_turn_ts = 0.0
        topic = ""
        if transcript.exists():
            try:
                with open(transcript, "r", encoding="utf-8", errors="ignore") as f:
                    for line in f:
                        if '"USER_INPUT"' not in line and '"USER_EXPLICIT"' not in line:
                            continue
                        obj = json.loads(line)
                        t_ts = parse_iso_ts(str(obj.get("created_at", "")))
                        if t_ts is None:
                            t_ts = st.st_mtime
                        if start_ts <= t_ts <= end_ts:
                            turns_in_window += 1
                            if t_ts > latest_turn_ts:
                                latest_turn_ts = t_ts
                            if not topic:
                                raw = str(obj.get("content", ""))
                                m = re.search(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", raw, re.S)
                                text = m.group(1) if m else raw
                                clean = re.sub(r"\s+", " ", text).strip()
                                if clean:
                                    topic = "[민감 내용 마스킹]" if is_privacy_sensitive(clean, privacy_keywords) else (clean[:75] + ("..." if len(clean) > 75 else ""))
            except Exception:
                parse_errors += 1

        if turns_in_window > 0:
            sessions.append({
                "id": conv_dir.name[:8],
                "last_active": datetime.fromtimestamp(latest_turn_ts).strftime("%Y-%m-%d %H:%M"),
                "mtime_ts": latest_turn_ts,
                "user_turns": turns_in_window,
                "topic": topic or "(대화 세션)"
            })

    sessions.sort(key=lambda x: x["mtime_ts"], reverse=True)
    return {
        "channel": "Antigravity",
        "available": True,
        "count": len(sessions),
        "total_user_turns": sum(s["user_turns"] for s in sessions),
        "parse_errors": parse_errors,
        "sessions": sessions
    }


def match_web_ai_channel(host: str, domain_map: dict[str, list[str]]) -> str | None:
    host_l = host.lower().strip()
    if host_l.startswith("www."):
        host_l = host_l[4:]
    for channel, domains in domain_map.items():
        for d in domains:
            dl = d.lower()
            if host_l == dl or host_l.endswith("." + dl):
                return channel
    return None


def collect_browser_ai_history(
    browser_roots: list[str],
    domain_map: dict[str, list[str]],
    ignore_titles: set[str],
    privacy_keywords: list[str],
    start_ts: float,
    end_ts: float
) -> dict:
    """SQL WHERE 절에서 AI 도메인 사전 매칭(LIMIT 사전 절단 제거) + 일반 랜딩·민감 타이틀 필터."""
    start_webkit = int((start_ts + WEBKIT_EPOCH_OFFSET_SEC) * 1_000_000)
    end_webkit = int((end_ts + WEBKIT_EPOCH_OFFSET_SEC) * 1_000_000)

    all_domains = [d.lower() for doms in domain_map.values() for d in doms]
    like_clauses = " OR ".join("u.url LIKE ?" for _ in all_domains)
    like_params = [f"%{d}%" for d in all_domains]

    channel_data = {
        ch: {"visits": 0, "meaningful_visits": 0, "unique_titles": {}, "domains": defaultdict(int), "latest_ts": 0.0}
        for ch in domain_map
    }
    profiles_scanned = 0
    errors = []

    for root_str in browser_roots:
        root = Path(root_str)
        if not root.exists():
            continue
        browser_name = "Chrome" if "chrome" in root_str.lower() else "Edge"
        for prof in root.iterdir():
            if not prof.is_dir():
                continue
            hist_path = prof / "History"
            if not hist_path.exists():
                continue
            profiles_scanned += 1
            tmp_fd, tmp_name = tempfile.mkstemp(prefix="zz_hist_", suffix=".sqlite")
            os.close(tmp_fd)
            try:
                shutil.copy2(hist_path, tmp_name)
                conn = sqlite3.connect(f"file:{tmp_name}?mode=ro", uri=True)
                cur = conn.cursor()
                sql = f"""
                    SELECT u.url, u.title, v.visit_time
                    FROM visits v
                    JOIN urls u ON v.url = u.id
                    WHERE v.visit_time BETWEEN ? AND ?
                      AND ({like_clauses})
                    ORDER BY v.visit_time DESC
                """
                cur.execute(sql, [start_webkit, end_webkit] + like_params)
                for url, title, vtime in cur.fetchall():
                    try:
                        host = urlparse(url or "").netloc
                    except Exception:
                        continue
                    ch = match_web_ai_channel(host, domain_map)
                    if not ch:
                        continue
                    unix_ts = (vtime / 1_000_000.0) - WEBKIT_EPOCH_OFFSET_SEC
                    cd = channel_data[ch]
                    cd["visits"] += 1
                    cd["domains"][host] += 1
                    if unix_ts > cd["latest_ts"]:
                        cd["latest_ts"] = unix_ts

                    raw_title = re.sub(r"\s+", " ", (title or host)).strip()[:70]
                    tl = raw_title.lower()
                    if tl in ignore_titles or is_privacy_sensitive(raw_title, privacy_keywords):
                        continue

                    cd["meaningful_visits"] += 1
                    if raw_title not in cd["unique_titles"]:
                        cd["unique_titles"][raw_title] = {
                            "title": raw_title,
                            "host": host,
                            "browser": f"{browser_name}/{prof.name}",
                            "last_seen": datetime.fromtimestamp(unix_ts).strftime("%Y-%m-%d %H:%M"),
                            "ts": unix_ts,
                            "hits": 1
                        }
                    else:
                        cd["unique_titles"][raw_title]["hits"] += 1
                conn.close()
            except Exception as exc:
                errors.append(f"{browser_name}/{prof.name}: {exc}")
            finally:
                try:
                    os.remove(tmp_name)
                except OSError:
                    pass

    formatted = {}
    for ch, cd in channel_data.items():
        items = sorted(cd["unique_titles"].values(), key=lambda x: x["ts"], reverse=True)
        formatted[ch] = {
            "visits": cd["visits"],
            "meaningful_visits": cd["meaningful_visits"],
            "unique_session_count": len(items),
            "domains": dict(cd["domains"]),
            "latest_seen": datetime.fromtimestamp(cd["latest_ts"]).strftime("%Y-%m-%d %H:%M") if cd["latest_ts"] else "-",
            "top_items": items[:8]
        }

    return {
        "profiles_scanned": profiles_scanned,
        "errors": errors,
        "channels": formatted
    }


def collect_cli_jsonl(cli_dir_str: str, label: str, start_ts: float, end_ts: float, privacy_keywords: list[str]) -> dict:
    """Claude Code (~/.claude) 및 Codex CLI (~/.codex) 로컬 history.jsonl 공통 수집기."""
    cdir = Path(cli_dir_str)
    if not cdir.exists():
        return {"available": False, "count": 0, "entries": []}
    hist_candidates = [cdir / "history.jsonl", cdir / "sessions" / "history.jsonl"]
    entries = []
    for hist in hist_candidates:
        if not hist.exists():
            continue
        try:
            with open(hist, "r", encoding="utf-8", errors="ignore") as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        obj = json.loads(line)
                    except Exception:
                        continue
                    ts_val = obj.get("timestamp", obj.get("ts"))
                    ts_sec = None
                    if isinstance(ts_val, (int, float)):
                        ts_sec = ts_val / 1000.0 if ts_val > 1e12 else float(ts_val)
                    elif isinstance(ts_val, str):
                        ts_sec = parse_iso_ts(ts_val)
                    if ts_sec is None or not (start_ts <= ts_sec <= end_ts):
                        continue
                    disp = re.sub(r"\s+", " ", str(obj.get("display", obj.get("prompt", obj.get("text", ""))))).strip()[:70]
                    if is_privacy_sensitive(disp, privacy_keywords):
                        disp = "[민감 내용 마스킹]"
                    entries.append({
                        "time": datetime.fromtimestamp(ts_sec).strftime("%Y-%m-%d %H:%M"),
                        "summary": disp or f"({label})"
                    })
        except OSError:
            pass
    return {"available": True, "count": len(entries), "entries": entries[-10:]}


def collect_downloads(downloads_dir_str: str, privacy_keywords: list[str], start_ts: float, end_ts: float) -> dict:
    """Downloads 폴더 내 기간 내 AI/업무 산출물 수집 (민감 개인정보 파일 원문 전면 마스킹)."""
    ddir = Path(downloads_dir_str)
    files = []
    masked_count = 0
    if not ddir.exists():
        return {"count": 0, "masked_count": 0, "files": []}
    try:
        with os.scandir(ddir) as it:
            for entry in it:
                if not entry.is_file(follow_symlinks=False):
                    continue
                _, ext = os.path.splitext(entry.name.lower())
                if ext in IGNORE_DOWNLOAD_EXTS or ext not in AI_DOWNLOAD_CANDIDATE_EXTS:
                    continue
                try:
                    st = entry.stat(follow_symlinks=False)
                except OSError:
                    continue
                if not (start_ts <= st.st_mtime <= end_ts):
                    continue
                if is_privacy_sensitive(entry.name, privacy_keywords):
                    masked_count += 1
                    continue
                files.append({
                    "name": entry.name,
                    "path": entry.path,
                    "ext": ext,
                    "mtime": datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M"),
                    "mtime_ts": st.st_mtime,
                    "size_kb": round(st.st_size / 1024, 1)
                })
    except OSError:
        pass
    files.sort(key=lambda x: x["mtime_ts"], reverse=True)
    return {"count": len(files), "masked_count": masked_count, "files": files}


def collect_manual_inbox(start_ts: float, end_ts: float) -> list[dict]:
    items = []
    if not MANUAL_INBOX_PATH.exists():
        return items
    try:
        with open(MANUAL_INBOX_PATH, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                obj = json.loads(line)
                try:
                    dt = datetime.strptime(obj.get("timestamp", ""), "%Y-%m-%d %H:%M:%S")
                except ValueError:
                    continue
                if start_ts <= dt.timestamp() <= end_ts:
                    items.append(obj)
    except Exception:
        pass
    return items


def append_manual_log(tool: str, title: str, note: str, date_str: str | None) -> dict:
    ts = f"{date_str} 12:00:00" if date_str else datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    rec = {"timestamp": ts, "tool": tool, "title": title, "note": note, "assetized": False}
    MANUAL_INBOX_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(MANUAL_INBOX_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    return rec


def handle_decision(project_key: str, decision: str, reason: str) -> dict:
    doc = load_json(DECISIONS_PATH, {"schema_version": "1.0", "owner": "이한규 본부장", "decisions": {}})
    doc.setdefault("decisions", {})[project_key] = {
        "decision": decision.upper(),
        "reason": reason or "본부장님 결재 처리",
        "decided_at": datetime.now().strftime("%Y-%m-%d")
    }
    doc["updated_at"] = datetime.now().strftime("%Y-%m-%d")
    save_json(DECISIONS_PATH, doc)
    return doc["decisions"][project_key]


def collect_workspaces_and_cad(sources: dict, decisions_map: dict, privacy_keywords: list[str], start_ts: float, end_ts: float, max_depth: int = 4) -> dict:
    """BFS(deque.popleft) 공정 탐색 + 정적 에셋 가지치기 + 민감 파일 비공개 처리."""
    local_cfg = sources["local_sources"]
    cad_exts = set(sources["cad_extensions"])
    nb_exts = set(sources["notebook_extensions"])
    code_exts = set(sources["code_extensions"])
    deliv_exts = set(sources["deliverable_extensions"])
    all_exts = cad_exts | nb_exts | code_exts | deliv_exts | {".json", ".yaml", ".yml"}

    official_roots = [Path(p).resolve() for p in local_cfg.get("official_harness_roots", []) if Path(p).exists()]

    projects = defaultdict(lambda: {
        "files": [], "code": 0, "docs": 0, "cad": 0, "notebooks": 0,
        "official_files": 0, "latest_ts": 0.0, "has_manifest": False, "has_skill": False
    })
    cad_files = []
    notebook_files = []
    truncations = []

    for root_str in local_cfg.get("workspace_roots", []):
        scan_root = Path(root_str)
        if not scan_root.exists():
            continue
        # BFS 큐 사용: 모든 상위 프로젝트를 고르게 탐색하여 특정 거대 서브트리 독식 방지
        q = deque([(scan_root, 0)])
        dirs_visited = 0
        while q:
            if dirs_visited >= 2500:
                truncations.append(f"{scan_root}: BFS 탐색 폴더 상한(2500) 도달")
                break
            cur_dir, depth = q.popleft()
            dirs_visited += 1
            try:
                with os.scandir(cur_dir) as it:
                    cnt = 0
                    for entry in it:
                        cnt += 1
                        if cnt > 600:
                            truncations.append(f"{cur_dir}: 항목 상한(600) 초과")
                            break
                        name = entry.name
                        nl = name.lower()
                        if entry.is_dir(follow_symlinks=False):
                            if depth < max_depth and nl not in PRUNE_DIRS and not name.startswith("."):
                                q.append((Path(entry.path), depth + 1))
                        elif entry.is_file(follow_symlinks=False):
                            _, ext = os.path.splitext(nl)
                            if ext not in all_exts:
                                continue
                            try:
                                st = entry.stat(follow_symlinks=False)
                            except OSError:
                                continue
                            if not (start_ts <= st.st_mtime <= end_ts):
                                continue
                            fpath = Path(entry.path)
                            try:
                                rel_parts = fpath.relative_to(scan_root).parts
                            except ValueError:
                                rel_parts = ()
                            if scan_root.name in ("TigerSYSTEM", "TigerGROUP") and len(rel_parts) >= 2:
                                pkey = f"{scan_root.name}/{rel_parts[0]}"
                            elif ".gemini" in root_str.lower():
                                idx = root_str.lower().find(".gemini")
                                pkey = root_str[idx:].replace("\\", "/")
                            else:
                                pkey = scan_root.name

                            p = projects[pkey]
                            safe_name = "[민감파일 마스킹]" if is_privacy_sensitive(name, privacy_keywords) else name
                            rec = {
                                "name": safe_name,
                                "path": str(fpath),
                                "ext": ext,
                                "mtime": datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M"),
                                "mtime_ts": st.st_mtime
                            }
                            p["files"].append(rec)
                            if st.st_mtime > p["latest_ts"]:
                                p["latest_ts"] = st.st_mtime
                            if ext in code_exts:
                                p["code"] += 1
                            if ext in deliv_exts:
                                p["docs"] += 1
                            if ext in cad_exts:
                                p["cad"] += 1
                                cad_files.append({**rec, "project": pkey})
                            if ext in nb_exts:
                                p["notebooks"] += 1
                                notebook_files.append({**rec, "project": pkey})
                            if nl == "manifest.json":
                                p["has_manifest"] = True
                            if nl == "skill.md":
                                p["has_skill"] = True
                            try:
                                rp = fpath.resolve()
                                if any(rp.is_relative_to(oroot) for oroot in official_roots):
                                    p["official_files"] += 1
                            except Exception:
                                pass
            except OSError:
                continue

    system_basenames = {canonical_division(k.split("/", 1)[1]) for k in projects if k.lower().startswith("tigersystem/")}
    decisions_ci = {k.lower(): v for k, v in decisions_map.items()}
    summaries = []
    for pkey, info in projects.items():
        info["files"].sort(key=lambda x: x["mtime_ts"], reverse=True)
        bname_raw = pkey.split("/", 1)[1] if "/" in pkey else pkey
        bname = canonical_division(bname_raw)
        is_mirror = pkey.lower().startswith("tigergroup/") and (bname in system_basenames or bname == "tigerzzos")
        decision = decisions_ci.get(pkey.lower(), {}).get("decision")
        is_official = info["official_files"] > 0 or (pkey.lower().startswith("tigersystem/") and same_division(bname_raw, "tigerzzos"))
        top_names = ["(비공개 개인자료)"] if decision == "PERSONAL_ARCHIVE" else [f["name"] for f in info["files"][:4]]
        summaries.append({
            "project": pkey,
            "total": len(info["files"]),
            "code": info["code"],
            "docs": info["docs"],
            "cad": info["cad"],
            "notebooks": info["notebooks"],
            "is_official": is_official,
            "is_mirror": is_mirror,
            "decision": decision,
            "has_cartridge": info["has_manifest"] and info["has_skill"],
            "latest_mtime": datetime.fromtimestamp(info["latest_ts"]).strftime("%Y-%m-%d %H:%M"),
            "latest_ts": info["latest_ts"],
            "top_files": top_names
        })

    summaries.sort(key=lambda x: x["latest_ts"], reverse=True)
    cad_files.sort(key=lambda x: x["mtime_ts"], reverse=True)
    notebook_files.sort(key=lambda x: x["mtime_ts"], reverse=True)

    return {
        "projects": summaries,
        "total_files": sum(s["total"] for s in summaries),
        "cad_files": cad_files,
        "notebook_files": notebook_files,
        "truncations": truncations
    }


def build_missed_assetization_advisory(ag: dict, browser: dict, downloads: dict, ws: dict, manual: list[dict]) -> list[dict]:
    """4대 아쉬움 시그널 + 로그 정규화 점수(100점 동점 포화 해소) 특별 건의 생성."""
    advisories = []

    # 유형 A: 웹 AI 세션 휘발 위험 (CAD/Physical AI 포함 + 의미 있는 타이틀 기준)
    for ch_name in ("Gemini", "Google Stitch", "Gemini Notebook / NotebookLM", "Google AI Studio", "Claude", "GPT / ChatGPT", "CAD / Physical AI", "Other AI"):
        ch = browser["channels"].get(ch_name, {})
        m_visits = ch.get("meaningful_visits", 0)
        uniq = ch.get("unique_session_count", 0)
        if m_visits >= 3 or uniq >= 2:
            top_titles = [item["title"] for item in ch.get("top_items", [])[:3]]
            score = min(96, int(45 + 14 * math.log2(m_visits + 1) + uniq * 3))
            advisories.append({
                "type": "유형 A · 웹 세션 휘발 위험",
                "score": score,
                "source": ch_name,
                "evidence": f"유의미 활동 {m_visits}회 · 고유 작업 {uniq}건 (예: {' / '.join(top_titles[:2])})",
                "action": f"{ch_name} 핵심 결과를 Markdown/코드로 추출해 `TigerZZOS` 또는 프로젝트 `result/`에 영구 자산화"
            })

    # 유형 B: Downloads 폴더 방치형 (민감파일 제외, 업무/AI 산출물만)
    if downloads["count"] >= 1:
        sample = [f["name"] for f in downloads["files"][:3]]
        score = min(92, int(48 + 12 * math.log2(downloads["count"] + 1)))
        advisories.append({
            "type": "유형 B · 다운로드 폴더 방치",
            "score": score,
            "source": "Downloads (AI/업무 산출물)",
            "evidence": f"미정리 산출물 {downloads['count']}건 (예: {', '.join(sample)})",
            "action": "유효 산출물만 선별해 해당 프로젝트 `result/` 또는 표준 하네스 `assets/`로 이관"
        })

    # 유형 C: 로컬 엔진 / CAD / 완제품 미표준화형 (로그 정규화로 변별력 확보)
    for p in ws["projects"]:
        if p["is_official"] or p["is_mirror"] or p["decision"] or p["has_cartridge"]:
            continue
        if p["code"] >= 1 or p["cad"] >= 1 or p["notebooks"] >= 1:
            raw_score = (
                35
                + 12 * math.log2(p["code"] + 1)
                + 15 * math.log2(p["cad"] + 1)
                + 10 * math.log2(p["notebooks"] + 1)
                + 5 * math.log2(p["docs"] + 1)
                + (8 if ".gemini" in p["project"].lower() else 0)
            )
            score = min(99, int(round(raw_score)))
            kind_note = []
            if p["code"]:
                kind_note.append(f"코드 {p['code']}개")
            if p["cad"]:
                kind_note.append(f"CAD/3D/PCB {p['cad']}개")
            if p["notebooks"]:
                kind_note.append(f"노트북 {p['notebooks']}개")
            if p["docs"]:
                kind_note.append(f"문서 {p['docs']}개")
            advisories.append({
                "type": "유형 C · 우수 산출물 미자산화",
                "score": score,
                "source": p["project"],
                "evidence": f"{' · '.join(kind_note)} (주요: {', '.join(p['top_files'][:3])})",
                "action": f"`{p['project']}` 핵심 엔진을 표준 하네스 카트리지(2군 입단) 승격 또는 `--decide`로 보류/제외 처리"
            })

    # 유형 D: 안티그래비티 심층 대화 노하우 미추출
    heavy_ag = [s for s in ag.get("sessions", []) if s.get("user_turns", 0) >= 6]
    if heavy_ag:
        top_ag = heavy_ag[0]
        score = min(88, int(50 + 10 * math.log2(len(heavy_ag) + 1) + min(12, top_ag["user_turns"] // 3)))
        advisories.append({
            "type": "유형 D · 심층 대화 노하우 미추출",
            "score": score,
            "source": "Antigravity 심층 세션",
            "evidence": f"6턴 이상 심층 대화 {len(heavy_ag)}건 (대표: `{top_ag['id']}` {top_ag['user_turns']}턴 — {top_ag['topic']})",
            "action": "핵심 절차 1페이지로 압축해 `/zz*` 표준 하네스 또는 `zzrules/` 원칙으로 자산화"
        })

    unasset_manual = [m for m in manual if not m.get("assetized")]
    if unasset_manual:
        advisories.append({
            "type": "유형 E · 모바일/외부 AI 수동 기록",
            "score": 65,
            "source": "수동 인박스",
            "evidence": f"미자산화 외부 AI 기록 {len(unasset_manual)}건",
            "action": "핵심 항목을 `TigerZZOS` 또는 프로젝트 폴더로 이관"
        })

    advisories.sort(key=lambda x: x["score"], reverse=True)
    return advisories


def render_report(
    period_key: str,
    start_dt: datetime,
    end_dt: datetime,
    ag: dict,
    browser: dict,
    claude_local: dict,
    codex_local: dict,
    downloads: dict,
    ws: dict,
    manual: list[dict],
    advisories: list[dict]
) -> tuple[str, dict]:
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    label = PERIOD_LABELS.get(period_key, period_key)

    ch_rows = [
        ("안티그래비티 (Antigravity)", f"세션 {ag['count']}건 (질의 {ag['total_user_turns']}턴)", ag["sessions"][0]["topic"] if ag["sessions"] else "-"),
        ("제미나이 (Gemini)", f"웹 {browser['channels']['Gemini']['visits']}회 (유의미 {browser['channels']['Gemini']['meaningful_visits']}회)", browser["channels"]["Gemini"]["top_items"][0]["title"] if browser["channels"]["Gemini"]["top_items"] else "-"),
        ("스티치 (Google Stitch)", f"웹 {browser['channels']['Google Stitch']['visits']}회 (유의미 {browser['channels']['Google Stitch']['meaningful_visits']}회)", browser["channels"]["Google Stitch"]["top_items"][0]["title"] if browser["channels"]["Google Stitch"]["top_items"] else "-"),
        ("제미나이노트북 (NotebookLM/Colab)", f"웹 {browser['channels']['Gemini Notebook / NotebookLM']['visits']}회 · 로컬 `.ipynb` {len(ws['notebook_files'])}건", browser["channels"]["Gemini Notebook / NotebookLM"]["top_items"][0]["title"] if browser["channels"]["Gemini Notebook / NotebookLM"]["top_items"] else (ws["notebook_files"][0]["name"] if ws["notebook_files"] else "-")),
        ("AI 스튜디오 (Google AI Studio)", f"웹 {browser['channels']['Google AI Studio']['visits']}회 (유의미 {browser['channels']['Google AI Studio']['meaningful_visits']}회)", browser["channels"]["Google AI Studio"]["top_items"][0]["title"] if browser["channels"]["Google AI Studio"]["top_items"] else "-"),
        ("클로드 (Claude Web + Code)", f"웹 {browser['channels']['Claude']['visits']}회 · CLI {claude_local['count']}건", browser["channels"]["Claude"]["top_items"][0]["title"] if browser["channels"]["Claude"]["top_items"] else (claude_local["entries"][-1]["summary"] if claude_local["entries"] else "-")),
        ("GPT (ChatGPT / Codex)", f"웹 {browser['channels']['GPT / ChatGPT']['visits']}회 · Codex {codex_local['count']}건", browser["channels"]["GPT / ChatGPT"]["top_items"][0]["title"] if browser["channels"]["GPT / ChatGPT"]["top_items"] else (codex_local["entries"][-1]["summary"] if codex_local["entries"] else "-")),
        ("CAD & 피지컬 AI", f"로컬 CAD/PCB {len(ws['cad_files'])}건 · 웹 {browser['channels']['CAD / Physical AI']['visits']}회", ws["cad_files"][0]["name"] if ws["cad_files"] else (browser["channels"]["CAD / Physical AI"]["top_items"][0]["title"] if browser["channels"]["CAD / Physical AI"]["top_items"] else "-")),
        ("기타 AI (Flow/Perplexity/Suno 등)", f"웹 {browser['channels']['Other AI']['visits']}회 · 수동인박스 {len(manual)}건", browser["channels"]["Other AI"]["top_items"][0]["title"] if browser["channels"]["Other AI"]["top_items"] else "-")
    ]

    active_count = sum([
        1 if ag["count"] > 0 else 0,
        1 if browser["channels"]["Gemini"]["visits"] > 0 else 0,
        1 if browser["channels"]["Google Stitch"]["visits"] > 0 else 0,
        1 if (browser["channels"]["Gemini Notebook / NotebookLM"]["visits"] > 0 or len(ws["notebook_files"]) > 0) else 0,
        1 if browser["channels"]["Google AI Studio"]["visits"] > 0 else 0,
        1 if (browser["channels"]["Claude"]["visits"] > 0 or claude_local["count"] > 0) else 0,
        1 if (browser["channels"]["GPT / ChatGPT"]["visits"] > 0 or codex_local["count"] > 0) else 0,
        1 if (len(ws["cad_files"]) > 0 or browser["channels"]["CAD / Physical AI"]["visits"] > 0) else 0,
        1 if (browser["channels"]["Other AI"]["visits"] > 0 or len(manual) > 0) else 0
    ])

    lines = [
        f"# 📊 `/zz통합피드백` v1.1 — 전(全) AI 통합 실적 및 미자산화 특별 건의 보고서",
        f"",
        f"> **집계 유형**: `{label}` · **기준 구간**: `{start_dt.strftime('%Y-%m-%d %H:%M')} ~ {end_dt.strftime('%Y-%m-%d %H:%M')}`  ",
        f"> **생성 일시**: `{now_str}` · **활성 AI 채널**: **{active_count} / 9개** · **브라우저 프로필**: {browser['profiles_scanned']}개 · **민감파일 마스킹**: {downloads['masked_count']}건 · **유료 API**: `$0.00`",
        f"",
        f"---",
        f"",
        f"## 1. 전(全) AI 채널별 활용 실적 대시보드",
        f"| AI 채널 | 기간 내 실측 활동량 | 대표 작업 / 최신 주제 |",
        f"| :--- | :--- | :--- |"
    ]

    for cname, stat, sample in ch_rows:
        lines.append(f"| **{cname}** | {stat} | {sample} |")

    lines.extend([
        f"",
        f"---",
        f"",
        f"## 2. 🚨 자산화가 안 되어 아쉬운 성과물 특별 건의 ({len(advisories)}건)",
    ])
    if advisories:
        lines.append("| 순위 | 아쉬움 유형 | 점수 | 출처 / 구역 | 실측 근거 | 특별 자산화 건의 |")
        lines.append("| :---: | :--- | :---: | :--- | :--- | :--- |")
        for idx, adv in enumerate(advisories[:10], 1):
            lines.append(f"| **건의 {idx}** | {adv['type']} | **{adv['score']}점** | `{adv['source']}` | {adv['evidence']} | {adv['action']} |")
    else:
        lines.append("- 해당 기간 내 자산화 누락으로 방치된 항목이 감지되지 않았습니다.")

    lines.extend([
        f"",
        f"---",
        f"",
        f"## 3. 채널별 상세 실측 이력",
        f"### ① 안티그래비티 대화 세션 ({ag['count']}건 · {ag['total_user_turns']}턴)"
    ])
    if ag["sessions"]:
        for s in ag["sessions"][:10]:
            lines.append(f"- `{s['last_active']}` · `{s['id']}` ({s['user_turns']}턴) — {s['topic']}")
    else:
        lines.append("- 해당 기간 내 안티그래비티 대화 없음.")

    lines.append("")
    lines.append("### ② 웹 AI 유의미 활동 (일반 랜딩·결제 화면 자동 제외)")
    web_any = False
    for ch_name, ch_info in browser["channels"].items():
        if ch_info["top_items"]:
            web_any = True
            top_str = " / ".join(f"{it['title']}({it['hits']}회)" for it in ch_info["top_items"][:4])
            lines.append(f"- **{ch_name}** (총 {ch_info['visits']}회 / 유의미 {ch_info['meaningful_visits']}회): {top_str}")
    if not web_any:
        lines.append("- 해당 기간 내 유의미 웹 AI 활동 없음.")

    lines.append("")
    lines.append(f"### ③ 로컬 워크스페이스 & CAD/노트북 산출물 (총 {ws['total_files']}개 파일 · 프로젝트 {len(ws['projects'])}개)")
    if ws["projects"]:
        lines.append("| 프로젝트 | 총 파일 (코드/문서/CAD/NB) | 상태 | 최근 수정 | 주요 파일 |")
        lines.append("| :--- | :---: | :---: | :---: | :--- |")
        for p in ws["projects"][:10]:
            st_badge = "✅ 표준 하네스" if p["is_official"] else (f"📌 {p['decision']}" if p["decision"] else ("🔁 미러" if p["is_mirror"] else "⚠️ 미자산화"))
            lines.append(f"| `{p['project']}` | {p['total']} ({p['code']}/{p['docs']}/{p['cad']}/{p['notebooks']}) | {st_badge} | {p['latest_mtime']} | {', '.join(p['top_files'][:3])} |")
    else:
        lines.append("- 해당 기간 내 수정된 로컬 워크스페이스 파일 없음.")

    lines.append("")
    lines.append(f"### ④ Downloads 폴더 업무/AI 산출물 ({downloads['count']}건 · 민감파일 {downloads['masked_count']}건 비공개 마스킹)")
    if downloads["files"]:
        for df in downloads["files"][:8]:
            lines.append(f"- `{df['mtime']}` · `{df['name']}` ({df['size_kb']} KB)")
    else:
        lines.append("- 해당 기간 내 업무/AI 다운로드 산출물 없음.")

    lines.extend([
        f"",
        f"---",
        f"",
        f"## ⚖️ 레드팀 1차 자동 점검 (기계 감사)",
    ])
    if ws["truncations"]:
        lines.append(f"- [⚠️ 스캔 절단 경고] {' / '.join(ws['truncations'][:3])}")
    else:
        lines.append("- [✅ 완전 스캔] BFS 탐색 기준 폴더/항목 절단 0건 달성.")
    if browser["errors"]:
        lines.append(f"- [⚠️ 브라우저 이력 참고] {' / '.join(browser['errors'][:2])}")
    if ag.get("parse_errors", 0) > 0:
        lines.append(f"- [⚠️ 로그 파싱 참고] Antigravity 로그 파싱 오류 {ag['parse_errors']}건")
    lines.append("- [원클릭 결재] 반복 건의 제외/보류: `python zz_unified_feedback_engine.py --decide <구역명> --status HOLD --reason \"사유\"`")
    lines.append("- *(※ 공식 보고 시 독립 레드팀의 심층 의견 및 전원합의체 소수의견이 의무 첨부됩니다.)*")

    ledger_summary = {
        "active_channels": active_count,
        "antigravity_sessions": ag["count"],
        "antigravity_turns": ag["total_user_turns"],
        "web_visits_total": sum(c["visits"] for c in browser["channels"].values()),
        "workspace_files": ws["total_files"],
        "cad_files": len(ws["cad_files"]),
        "downloads_files": downloads["count"],
        "advisories_count": len(advisories)
    }
    return "\n".join(lines) + "\n", ledger_summary


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="/zz통합피드백 v1.1 — 전 AI 통합 실적 & 미자산화 특별 건의 엔진")
    parser.add_argument("--period", type=str, default="daily", help="daily(일일)/today(오늘)/weekly(주간)/monthly(월간)/last-month(전월)/quarterly(분기)/yearly(연간)")
    parser.add_argument("--start", type=str, default=None, help="시작일 YYYY-MM-DD")
    parser.add_argument("--end", type=str, default=None, help="종료일 YYYY-MM-DD")
    parser.add_argument("--save", action="store_true", help="reports/ 폴더에 원자적 저장")
    parser.add_argument("--json", action="store_true", help="JSON 출력")
    parser.add_argument("--log-manual", action="store_true", help="모바일/외부 AI 실적 수동 추가")
    parser.add_argument("--tool", type=str, default="", help="수동 기록 AI 도구명")
    parser.add_argument("--title", type=str, default="", help="수동 기록 주제")
    parser.add_argument("--note", type=str, default="", help="수동 기록 요약")
    parser.add_argument("--date", type=str, default=None, help="수동 기록 날짜 YYYY-MM-DD")
    parser.add_argument("--decide", type=str, default=None, help="특정 구역 원클릭 결재 (예: TigerSYSTEM/TigerSTUDIO)")
    parser.add_argument("--status", type=str, default="HOLD", choices=["ASSETIZED", "HOLD", "IGNORE", "PERSONAL_ARCHIVE"], help="결재 상태")
    parser.add_argument("--reason", type=str, default="", help="결재 사유")
    args = parser.parse_args()

    if args.decide:
        res = handle_decision(args.decide, args.status, args.reason)
        record_telemetry("decide_asset", f"{args.decide}={args.status}")
        print(json.dumps({"action": "decision_recorded", "target": args.decide, "decision": res}, ensure_ascii=False, indent=2))
        return

    if args.log_manual:
        rec = append_manual_log(args.tool or "기타AI", args.title or "(제목없음)", args.note, args.date)
        record_telemetry("log_manual", rec["tool"])
        print(json.dumps({"action": "manual_logged", "record": rec}, ensure_ascii=False, indent=2))
        return

    sources = load_json(SOURCES_PATH)
    decisions_map = load_json(DECISIONS_PATH, {"decisions": {}}).get("decisions", {})
    privacy_keywords = sources.get("privacy_block_keywords", [])
    ignore_titles = {t.lower() for t in sources.get("ignore_web_titles", [])}

    period_key, start_dt, end_dt = compute_period_window(args.period, args.start, args.end)
    start_ts, end_ts = start_dt.timestamp(), end_dt.timestamp()

    ag = collect_antigravity(sources["local_sources"]["antigravity_brain"], start_ts, end_ts, privacy_keywords)
    browser = collect_browser_ai_history(sources["browser_history_roots"], sources["web_ai_domains"], ignore_titles, privacy_keywords, start_ts, end_ts)
    claude_local = collect_cli_jsonl(sources["local_sources"]["claude_dir"], "Claude CLI", start_ts, end_ts, privacy_keywords)
    codex_local = collect_cli_jsonl(sources["local_sources"]["codex_dir"], "Codex CLI", start_ts, end_ts, privacy_keywords)
    downloads = collect_downloads(sources["local_sources"]["downloads_dir"], privacy_keywords, start_ts, end_ts)
    ws = collect_workspaces_and_cad(sources, decisions_map, privacy_keywords, start_ts, end_ts)
    manual = collect_manual_inbox(start_ts, end_ts)

    advisories = build_missed_assetization_advisory(ag, browser, downloads, ws, manual)
    report_md, ledger_summary = render_report(period_key, start_dt, end_dt, ag, browser, claude_local, codex_local, downloads, ws, manual, advisories)

    saved_path = None
    result_saved_path = None
    if args.save:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
        tag = period_key.upper().replace("-", "_")
        saved_path = REPORTS_DIR / f"{stamp}_{tag}_zz통합피드백.md"
        atomic_write_text(saved_path, report_md)
        atomic_write_text(REPORTS_DIR / f"LATEST_{tag}.md", report_md)

        # 공식 result/zz통합피드백/<기간폴더>/[YYYYMMDD]-<기간>-통합피드백.md 저장
        sub_folder, ko_label = PERIOD_RESULT_MAP.get(period_key, ("일일", "일일"))
        date_key = end_dt.strftime("%Y%m%d")
        result_dir = RESULT_ROOT_DIR / sub_folder
        result_saved_path = result_dir / f"[{date_key}]-{ko_label}-통합피드백.md"
        atomic_write_text(result_saved_path, report_md)

        append_daily_ledger(period_key, start_dt, end_dt, ledger_summary)

    record_telemetry(f"feedback_{period_key}", f"advisories={len(advisories)}")

    if args.json:
        payload = {
            "period": period_key,
            "start": start_dt.isoformat(),
            "end": end_dt.isoformat(),
            "summary": ledger_summary,
            "advisories": advisories,
            "saved_report": str(saved_path) if saved_path else None,
            "result_report": str(result_saved_path) if result_saved_path else None
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        if result_saved_path:
            print(f"[RESULT_SAVED] {result_saved_path}")
        if saved_path:
            print(f"[ARCHIVE_SAVED] {saved_path}\n")
        print(report_md)


if __name__ == "__main__":
    main()
