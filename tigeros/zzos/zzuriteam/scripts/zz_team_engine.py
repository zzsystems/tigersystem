# -*- coding: utf-8 -*-
"""
/zz우리팀 v2.1 핵심 실행 엔진 (zz_team_engine.py — 독립 레드팀 1차 감사 반영판)
- 제로 의존성 (Python 표준 라이브러리 전용, 유료 API $0.00)
- 주요 기능:
  1) 우리팀 조직/역할(manifest.json) 로드 + 호출 텔레메트리(usage_telemetry.jsonl) 자동 기록
  2) RPA 활성 잡 순회 실행 (RPA-001: 최근 N일 AI 작업 전수 정리 + 미자산화 방치물 자동 탐지·유형분류·중복제거·역제안)
  3) 공식 하네스 본진(zzkernel/zzskills/zzrules) 전용 깊이 무제한 인덱싱 + 기각/보류 원장(asset_decisions.json) 연동
  4) 특별업무 진척현황(missions_tracker.json) 원자적 조회·추가·갱신
  5) 주간/일일 무충돌 보고서 원자적 저장(LATEST_WEEKLY.md / LATEST_DAILY.md) + 기계적 레드팀 감사
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
TIGERZZOS_ROOT = BASE_DIR.parent
ENGINE_DIR = TIGERZZOS_ROOT / "zz_lib"
if str(ENGINE_DIR) not in sys.path:
    sys.path.insert(0, str(ENGINE_DIR))
from tiger_case_norm import canonical_division, same_division

MANIFEST_PATH = BASE_DIR / "manifest.json"
RPA_REG_PATH = BASE_DIR / "config" / "rpa_registry.json"
MISSIONS_PATH = BASE_DIR / "config" / "missions_tracker.json"
DECISIONS_PATH = BASE_DIR / "config" / "asset_decisions.json"
TELEMETRY_PATH = BASE_DIR / "config" / "usage_telemetry.jsonl"
REPORTS_DIR = BASE_DIR / "reports"

HIGH_VALUE_EXTS = {
    ".py", ".ps1", ".bat", ".sh",
    ".md", ".html", ".pdf", ".docx", ".hwpx", ".pptx", ".xlsx",
    ".json", ".yaml", ".yml", ".mp4", ".stl"
}
CODE_EXTS = {".py", ".ps1", ".bat", ".sh"}
DOC_EXTS = {".md", ".html", ".pdf", ".docx", ".hwpx", ".pptx"}

PRUNE_DIRS = {
    "node_modules", "__pycache__", ".git", ".venv", "venv",
    ".system_generated", "zzarchive", "reports", ".pytest_cache",
    ".mypy_cache", "dist", "build", ".next", "tmp", "temp",
    "site-packages", "lib", "libs", "packages", "frames",
    "clips", "chunks", "cache", ".cache", "ffmpeg", "models",
    "weights", "checkpoints", "assets_raw", "backup", "backups",
    "logs", "objects", "refs", "blobs"
}


def load_json(path: Path, default: dict | None = None) -> dict:
    if not path.exists():
        return default if default is not None else {}
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def atomic_write_text(path: Path, content: str) -> None:
    """임시 파일 기록 후 os.replace()로 원자적 교체 (0바이트 손상 방지)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = path.with_suffix(path.suffix + f".{os.getpid()}.tmp")
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, path)


def save_json(path: Path, data: dict) -> None:
    atomic_write_text(path, json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def record_telemetry(module_id: str, action: str, status: str = "OK", detail: str = "") -> None:
    """100슬롯 승강제 실측 근거 축적용 사용 텔레메트리 기록."""
    TELEMETRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    rec = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "module_id": module_id,
        "action": action,
        "status": status,
        "detail": detail
    }
    try:
        with open(TELEMETRY_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    except OSError:
        pass


def scan_official_harnesses(official_roots: list[str]) -> dict:
    """공식 하네스 본진(zzkernel/zzskills/zzrules)을 깊이 제한 없이 전수 인덱싱."""
    harnesses = []
    rules = []
    resolved_roots = []

    for root_str in official_roots:
        root = Path(root_str)
        if not root.exists():
            continue
        r_res = root.resolve()
        resolved_roots.append(r_res)

        if root.name.lower() in ("zzrules", "zz_rules", "tz00_rules"):
            for f in root.glob("*.md"):
                rules.append({"name": f.name, "path": str(f)})
        else:
            for item in root.iterdir():
                if item.is_dir() and ((item / "manifest.json").exists() or (item / "meta.json").exists()):
                    m = load_json(item / "manifest.json", {}) if (item / "manifest.json").exists() else load_json(item / "meta.json", {})
                    harnesses.append({
                        "id": m.get("id", m.get("tiger_id", item.name)),
                        "version": m.get("version", "?"),
                        "category": m.get("category", root.name),
                        "path": str(item.resolve()),
                        "has_skill": (item / "SKILL.md").exists()
                    })

    return {
        "roots": resolved_roots,
        "harnesses": harnesses,
        "rules": rules,
        "harness_ids": {h["id"].lower() for h in harnesses}
    }


def fast_walk_recent(
    scan_root: Path,
    cutoff_ts: float,
    exclude_tokens: list[str],
    max_depth: int = 4,
    max_dirs: int = 1500,
    max_entries_per_dir: int = 600
):
    """Windows 고속 os.scandir 탐색 + 절단(Truncation) 발생 여부 명시 추적."""
    stack = [(scan_root, 0)]
    dirs_visited = 0
    truncations = []

    while stack:
        if dirs_visited >= max_dirs:
            truncations.append(f"{scan_root}: 탐색 디렉토리 상한({max_dirs}) 도달로 일부 하위 폴더 생략")
            break
        cur_dir, depth = stack.pop()
        dirs_visited += 1
        try:
            with os.scandir(cur_dir) as it:
                entry_count = 0
                for entry in it:
                    entry_count += 1
                    if entry_count > max_entries_per_dir:
                        truncations.append(f"{cur_dir}: 단일 폴더 항목 상한({max_entries_per_dir}) 초과로 일부 생략")
                        break
                    name = entry.name
                    name_lower = name.lower()
                    if entry.is_dir(follow_symlinks=False):
                        if depth < max_depth and name_lower not in PRUNE_DIRS and not name.startswith("."):
                            full_lower = entry.path.lower()
                            if not any(tok in full_lower for tok in exclude_tokens):
                                stack.append((Path(entry.path), depth + 1))
                    elif entry.is_file(follow_symlinks=False):
                        _, ext = os.path.splitext(name_lower)
                        if ext not in HIGH_VALUE_EXTS:
                            continue
                        try:
                            st = entry.stat(follow_symlinks=False)
                        except OSError:
                            continue
                        if st.st_mtime >= cutoff_ts:
                            yield Path(entry.path), name, ext, st.st_mtime, st.st_size
        except OSError:
            continue

    return truncations


def classify_project(file_path: Path, scan_root: Path) -> str:
    """실제 경로를 왜곡하지 않고 의미 있는 프로젝트 키 추출."""
    try:
        rel = file_path.relative_to(scan_root)
        parts = rel.parts
    except ValueError:
        return scan_root.name

    root_name = scan_root.name
    if root_name in ("TigerSYSTEM", "TigerGROUP") and len(parts) >= 2:
        return f"{root_name}/{parts[0]}"

    # .gemini 하위 경로 보존 (예: .gemini/config/skills)
    s_lower = str(scan_root).lower()
    idx = s_lower.find(".gemini")
    if idx != -1:
        sub = str(scan_root)[idx:].replace("\\", "/")
        return sub

    return root_name


def classify_asset_type(proj_key: str, code_count: int, doc_count: int, sample_names: list[str]) -> str:
    """하네스 후보 vs 현장·하드웨어 프로젝트 vs 문서/개인자료 3분류."""
    low = proj_key.lower()
    joined = " ".join(sample_names).lower()
    if any(k in low for k in ("보물창고", "개인", "resume", "이력서")) or "이력서" in joined:
        return "문서·개인자료"
    if any(k in low for k in ("mother402", "아두이노", "도어락", "전동자동차", "esp32")):
        return "현장·하드웨어 프로젝트"
    if code_count >= 1:
        return "하네스 후보 (엔진 보유)"
    return "지식·문서 자산"


def is_path_under_any(path: Path, roots: list[Path]) -> bool:
    try:
        rp = path.resolve()
    except OSError:
        return False
    for r in roots:
        try:
            rp.relative_to(r)
            return True
        except ValueError:
            continue
    return False


def scan_recent_work(rpa_job: dict, decisions_map: dict, days: int = 7, max_depth: int = 4) -> dict:
    """최근 N일간 수정/생성된 작업 파일 + 공식 하네스 현황 + 미자산화 역제안 탐지."""
    now = datetime.now()
    cutoff = now - timedelta(days=days)
    cutoff_ts = cutoff.timestamp()

    official_info = scan_official_harnesses(rpa_job.get("official_asset_roots", []))
    official_roots = official_info["roots"]
    exclude_tokens = [t.lower() for t in rpa_job.get("exclude_patterns", [])]

    projects = defaultdict(lambda: {
        "files": [],
        "code_files": [],
        "doc_files": [],
        "official_files": 0,
        "latest_mtime": 0.0,
        "total_bytes": 0,
        "has_manifest": False,
        "has_skill_md": False,
        "root_path": ""
    })

    total_files_found = 0
    all_truncations = []

    for root_str in rpa_job.get("scan_targets", []):
        scan_root = Path(root_str)
        if not scan_root.exists():
            continue

        gen = fast_walk_recent(scan_root, cutoff_ts, exclude_tokens, max_depth=max_depth)
        try:
            while True:
                fpath, fname, ext, mtime_ts, fsize = next(gen)
                total_files_found += 1
                proj_key = classify_project(fpath, scan_root)
                proj = projects[proj_key]
                if not proj["root_path"]:
                    if scan_root.name in ("TigerSYSTEM", "TigerGROUP"):
                        rel_parts = fpath.relative_to(scan_root).parts
                        proj["root_path"] = str(scan_root / rel_parts[0]) if len(rel_parts) >= 2 else str(scan_root)
                    else:
                        proj["root_path"] = str(scan_root)

                in_official = is_path_under_any(fpath, official_roots)
                if in_official:
                    proj["official_files"] += 1

                rec = {
                    "path": str(fpath),
                    "name": fname,
                    "ext": ext,
                    "mtime": datetime.fromtimestamp(mtime_ts).strftime("%Y-%m-%d %H:%M"),
                    "mtime_ts": mtime_ts,
                    "size": fsize,
                    "in_official": in_official
                }
                proj["files"].append(rec)
                proj["total_bytes"] += fsize
                if mtime_ts > proj["latest_mtime"]:
                    proj["latest_mtime"] = mtime_ts
                if ext in CODE_EXTS:
                    proj["code_files"].append(rec)
                if ext in DOC_EXTS:
                    proj["doc_files"].append(rec)
                if fname.lower() == "manifest.json":
                    proj["has_manifest"] = True
                if fname.lower() == "skill.md":
                    proj["has_skill_md"] = True
        except StopIteration as stop:
            if stop.value:
                all_truncations.extend(stop.value)

    # TigerSYSTEM vs TigerGROUP 동일 이름 미러 프로젝트 탐지 (대소문자 혼용 완전 지원)
    system_basenames = {
        canonical_division(k.split("/", 1)[1])
        for k in projects
        if k.lower().startswith("tigersystem/")
    }
    decisions_ci = {k.lower(): v for k, v in decisions_map.items()}

    project_summaries = []
    unassetized_candidates = []
    skipped_by_decision = []

    for proj_key, info in projects.items():
        info["files"].sort(key=lambda x: x["mtime_ts"], reverse=True)
        info["code_files"].sort(key=lambda x: x["mtime_ts"], reverse=True)
        info["doc_files"].sort(key=lambda x: x["mtime_ts"], reverse=True)

        bname_raw = proj_key.split("/", 1)[1] if "/" in proj_key else proj_key
        # 공식 본진(tigerzzos / TigerZZOS)에 공식 하네스 또는 헌법이 포함되어 있는지 대소문자 무관 정확 판정
        is_official_harness = info["official_files"] > 0 or (
            proj_key.lower().startswith("tigersystem/") and same_division(bname_raw, "tigerzzos") and len(official_info["harnesses"]) > 0
        )

        # TigerGROUP 측 미러 중복 여부 (대소문자 무관)
        is_group_mirror = False
        if proj_key.lower().startswith("tigergroup/"):
            bname = canonical_division(bname_raw)
            if bname in system_basenames or bname == "tigerzzos":
                is_group_mirror = True

        flagship_files = [
            f for f in info["files"]
            if f["ext"] in CODE_EXTS
            or re.search(r"(FINAL|CERT|INDEX|REPORT|MASTER|ENGINE|CATALOG|ARCHIVE|CLEANUP|README)", f["name"], re.I)
        ]
        sample_names = [f["name"] for f in flagship_files[:5]] or [f["name"] for f in info["files"][:5]]
        asset_type = classify_asset_type(proj_key, len(info["code_files"]), len(info["doc_files"]), sample_names)

        decision_entry = decisions_ci.get(proj_key.lower())

        summary = {
            "project": proj_key,
            "root_path": info["root_path"],
            "asset_type": asset_type,
            "file_count": len(info["files"]),
            "code_count": len(info["code_files"]),
            "doc_count": len(info["doc_files"]),
            "official_files": info["official_files"],
            "latest_mtime": datetime.fromtimestamp(info["latest_mtime"]).strftime("%Y-%m-%d %H:%M"),
            "latest_mtime_ts": info["latest_mtime"],
            "has_manifest": info["has_manifest"],
            "has_skill_md": info["has_skill_md"],
            "is_official_harness": is_official_harness,
            "is_group_mirror": is_group_mirror,
            "decision": decision_entry["decision"] if decision_entry else None,
            "top_files": [f["name"] for f in info["files"][:5]],
        }
        project_summaries.append(summary)

        # 기각/개인자료 원장에 등재된 항목은 역제안 스팸에서 제외
        if decision_entry:
            skipped_by_decision.append({
                "project": proj_key,
                "decision": decision_entry["decision"],
                "reason": decision_entry.get("reason", "")
            })
            continue

        # TigerGROUP 미러 중복 항목은 역제안 중복 랭킹에서 제외 (TigerSYSTEM 기준 1건만 상정)
        if is_group_mirror:
            continue

        is_already_standard_cartridge = is_official_harness or (info["has_manifest"] and info["has_skill_md"])
        if not is_already_standard_cartridge and (len(info["code_files"]) >= 1 or len(flagship_files) >= 2):
            score = 0
            reasons = []
            if len(info["code_files"]) >= 1:
                score += min(45, len(info["code_files"]) * 12)
                reasons.append(f"실행 스크립트 {len(info['code_files'])}개")
            if len(info["doc_files"]) >= 1:
                score += min(30, len(info["doc_files"]) * 5)
                reasons.append(f"문서/산출물 {len(info['doc_files'])}개")
            if flagship_files:
                score += 15
                reasons.append("핵심 완제품/엔진 키워드")
            if ".gemini" in proj_key.lower():
                score += 10
                reasons.append("레거시 .gemini 구역 잔존")

            missing = []
            if not info["has_manifest"]:
                missing.append("manifest.json")
            if not info["has_skill_md"]:
                missing.append("SKILL.md")
            if not is_official_harness:
                missing.append("TigerZZOS 표준 편입")

            unassetized_candidates.append({
                "project": proj_key,
                "asset_type": asset_type,
                "root_path": info["root_path"],
                "priority_score": min(100, score),
                "latest_mtime": summary["latest_mtime"],
                "code_count": len(info["code_files"]),
                "doc_count": len(info["doc_files"]),
                "reasons": reasons,
                "missing_items": missing,
                "sample_assets": sample_names[:4],
                "recommendation": (
                    "표준 하네스 카트리지 패키징(2군 후보 입단)"
                    if "하네스" in asset_type
                    else "프로젝트 결과물 3중 백업 및 지식 인덱스 등재"
                )
            })

    project_summaries.sort(key=lambda x: x["latest_mtime_ts"], reverse=True)
    unassetized_candidates.sort(key=lambda x: x["priority_score"], reverse=True)

    # 최근 N일간 안티그래비티 대화 세션 스캔 (실제 transcript.jsonl USER_INPUT 스키마 파싱)
    conversations = []
    brain_dir = Path(rpa_job.get("conversation_brain_dir", ""))
    if brain_dir.exists():
        for conv_dir in brain_dir.iterdir():
            if not conv_dir.is_dir():
                continue
            try:
                st = conv_dir.stat()
            except OSError:
                continue
            if st.st_mtime < cutoff_ts:
                continue
            topic = extract_conversation_topic(conv_dir)
            conversations.append({
                "conversation_id": conv_dir.name,
                "last_active": datetime.fromtimestamp(st.st_mtime).strftime("%Y-%m-%d %H:%M"),
                "mtime_ts": st.st_mtime,
                "topic_preview": topic
            })
        conversations.sort(key=lambda x: x["mtime_ts"], reverse=True)

    return {
        "rpa_id": rpa_job.get("rpa_id", "RPA-001"),
        "window_days": days,
        "period_start": cutoff.strftime("%Y-%m-%d %H:%M"),
        "period_end": now.strftime("%Y-%m-%d %H:%M"),
        "total_files_found": total_files_found,
        "project_count": len(project_summaries),
        "conversation_count": len(conversations),
        "official_harnesses": official_info["harnesses"],
        "official_rules": official_info["rules"],
        "projects": project_summaries,
        "conversations": conversations[:15],
        "unassetized_candidates": unassetized_candidates,
        "skipped_by_decision": skipped_by_decision,
        "truncation_warnings": all_truncations
    }


def extract_conversation_topic(conv_dir: Path) -> str:
    """Antigravity transcript.jsonl 실제 스키마(type=USER_INPUT, <USER_REQUEST>)에서 첫 질문 추출."""
    transcript = conv_dir / ".system_generated" / "logs" / "transcript.jsonl"
    if not transcript.exists():
        return "(로그 파일 없음)"
    try:
        with open(transcript, "r", encoding="utf-8", errors="ignore") as f:
            for _ in range(40):
                line = f.readline()
                if not line:
                    break
                if '"USER_INPUT"' not in line and '"USER_EXPLICIT"' not in line:
                    continue
                obj = json.loads(line)
                raw = str(obj.get("content", ""))
                m = re.search(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", raw, re.S)
                text = m.group(1) if m else raw
                clean = re.sub(r"\s+", " ", text).strip()
                if clean:
                    return clean[:75] + ("..." if len(clean) > 75 else "")
    except Exception:
        pass
    return "(사용자 입력 미검출)"


def run_mechanical_red_team_checks(rpa_result: dict, missions: dict) -> list[str]:
    """무인 크론 실행 시에도 작동하는 엔진 기계적 레드팀 1차 경고."""
    alerts = []
    if rpa_result["truncation_warnings"]:
        alerts.append(
            f"[⚠️ 스캔 절단 경고] {len(rpa_result['truncation_warnings'])}개 구역에서 탐색 상한 도달: "
            + " / ".join(rpa_result["truncation_warnings"][:2])
        )
    if len(rpa_result["unassetized_candidates"]) >= 3:
        alerts.append(
            f"[미자산화 누적 경고] 최근 {rpa_result['window_days']}일간 미자산화 고가치 성과 그룹 "
            f"{len(rpa_result['unassetized_candidates'])}건 감지 — 선별 편입 또는 asset_decisions.json 보류/제외 결정 필요."
        )
    stale_missions = [
        m for m in missions.get("missions", [])
        if m.get("status") not in ("COMPLETED", "DONE") and m.get("progress_pct", 0) < 50
    ]
    if stale_missions:
        names = ", ".join(f"{m['mission_id']}({m['progress_pct']}%)" for m in stale_missions)
        alerts.append(f"[특별업무 진척 점검] 진척률 50% 미만 활성 과업 존재: {names}")
    if rpa_result["total_files_found"] == 0:
        alerts.append("[스캔 공백 경고] 최근 기간 내 감지된 작업 파일이 0건입니다.")
    return alerts


def render_markdown_report(manifest: dict, active_rpa_results: list[dict], missions: dict) -> str:
    """3대 기둥 + 기계 레드팀 1차 감사 통합 Markdown 보고서 렌더링."""
    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
    org = manifest["three_pillars"]["1_organization"]
    rpa_result = active_rpa_results[0]
    mech_alerts = run_mechanical_red_team_checks(rpa_result, missions)

    harness_list = ", ".join(f"`{h['id']} v{str(h['version']).lstrip('v')}`" for h in rpa_result["official_harnesses"]) or "없음"
    rule_list = ", ".join(f"`{r['name']}`" for r in rpa_result["official_rules"]) or "없음"

    lines = [
        f"# 🏛️ `/zz우리팀` 정기·수시 통합 사령부 보고서",
        f"",
        f"> **보고 일시**: `{now_str}` · **점검 기간**: `{rpa_result['period_start']} ~ {rpa_result['period_end']}` (최근 {rpa_result['window_days']}일)  ",
        f"> **최고 지휘권자**: {org['commander']} · **하네스 버전**: `v{manifest['version']}`  ",
        f"> **공식 등록 하네스**: {harness_list} · **헌법**: {rule_list}",
        f"",
        f"---",
        f"",
        f"## (1) 우리팀 조직 및 탄력 편제 현황",
        f"- **최고 주권자**: {org['commander']}",
        f"- **총괄팀장**: {org['chief_strategist']} (작전 기획 · 전결권 · 통합 보고)",
        f"- **대장장이(공장장)**: {org['factory_commander']} — **기본 팀원 {org['workers_default']}명** (과업 규모에 따라 대장장이 직권 **무한 확장/축소**)",
        f"- **레드팀(독립 검증단)**: **최소 {org['red_team_min']}명 ~ 최대 {org['red_team_max']}명** (A등급 1명 / B등급 3~5명 / C등급 본부장 승인 후 10~100명 분할 패널)",
        f"",
        f"---",
        f"",
        f"## (2) 우리팀 반복업무 (RPA) 수행 결과 (활성 잡 {len(active_rpa_results)}건)",
        f"### ▶ `RPA-001`: 최근 {rpa_result['window_days']}일 AI 작업 결산 및 미자산화 방치물 자산화 역제안",
        f"- **실측 요약**: 작업 프로젝트 **{rpa_result['project_count']}개** · 핵심 파일 **{rpa_result['total_files_found']}건** · 안티그래비티 대화 **{rpa_result['conversation_count']}건** · 미자산화 역제안 **{len(rpa_result['unassetized_candidates'])}건** · 원장 제외 **{len(rpa_result['skipped_by_decision'])}건**",
        f"",
        f"#### ① 최근 {rpa_result['window_days']}일 주요 작업 프로젝트 목록",
        f"| 순번 | 프로젝트 / 작업구역 | 유형 | 최근 수정 | 파일(코드/문서) | 자산화 상태 | 주요 파일 |",
        f"| :---: | :--- | :---: | :---: | :---: | :---: | :--- |"
    ]

    for idx, p in enumerate(rpa_result["projects"][:14], 1):
        if p["is_official_harness"]:
            badge = "✅ 표준 하네스"
        elif p["decision"]:
            badge = f"📌 {p['decision']}"
        elif p["is_group_mirror"]:
            badge = "🔁 미러(중복)"
        elif p["has_manifest"] and p["has_skill_md"]:
            badge = "🟡 카트리지"
        else:
            badge = "⚠️ 미자산화"
        sample = ", ".join(p["top_files"][:3])
        lines.append(
            f"| {idx} | `{p['project']}` | {p['asset_type']} | {p['latest_mtime']} | {p['file_count']} ({p['code_count']}/{p['doc_count']}) | {badge} | {sample} |"
        )

    lines.extend([
        f"",
        f"#### ② 🚨 미자산화(Un-Assetized) 방치 성과물 지적 및 자산화 역제안 (중복·개인자료 제외)",
    ])

    if rpa_result["unassetized_candidates"]:
        lines.append("| 순위 | 방치/미자산화 구역 | 유형 | 점수 | 성과 근거 | 권장 조치 | 핵심 산출물 |")
        lines.append("| :---: | :--- | :---: | :---: | :--- | :--- | :--- |")
        for idx, c in enumerate(rpa_result["unassetized_candidates"][:8], 1):
            reasons = " · ".join(c["reasons"])
            samples = ", ".join(c["sample_assets"][:3])
            lines.append(
                f"| **TOP {idx}** | `{c['project']}` | {c['asset_type']} | **{c['priority_score']}점** | {reasons} | {c['recommendation']} | {samples} |"
            )
    else:
        lines.append("- 현재 기간 내 자산화 누락으로 방치된 고가치 성과물이 없습니다.")

    if rpa_result["conversations"]:
        lines.extend([
            f"",
            f"#### ③ 최근 {rpa_result['window_days']}일 안티그래비티 대화 세션 ({rpa_result['conversation_count']}건 중 최신 8건)"
        ])
        for conv in rpa_result["conversations"][:8]:
            lines.append(f"- `{conv['last_active']}` · `{conv['conversation_id'][:8]}` — {conv['topic_preview']}")

    lines.extend([
        f"",
        f"---",
        f"",
        f"## (3) 우리팀 특별업무 진척현황 (`missions_tracker.json`)",
        f"| ID | 특별업무 명칭 | 상태 | 진척률 | 담당 / 레드팀 | 다음 액션 |",
        f"| :---: | :--- | :---: | :---: | :--- | :--- |"
    ])

    for m in missions.get("missions", []):
        lines.append(
            f"| `{m['mission_id']}` | {m['title']} | `{m['status']}` | **{m['progress_pct']}%** | {m['assigned_owner']} / {m.get('red_team_panel', '-')} | {m['next_action']} |"
        )

    lines.extend([
        f"",
        f"---",
        f"",
        f"## ⚖️ 레드팀 1차 자동 점검 의견 (엔진 기계 감사)",
    ])
    if mech_alerts:
        for a in mech_alerts:
            lines.append(f"- {a}")
    else:
        lines.append("- 자동 기계 감사 기준 특이 결함 없음.")
    lines.append("- *(※ 공식 대화 보고 시, 위 1차 기계 감사 위에 **독립 레드팀의 심층 의견 및 전원합의체 소수의견**이 의무 첨부됩니다.)*")

    return "\n".join(lines) + "\n"


def handle_add_mission(title: str, owner: str, target: str) -> dict:
    data = load_json(MISSIONS_PATH, {"schema_version": "2.0", "missions": []})
    existing = data.get("missions", [])
    nums = [int(m.group(1)) for item in existing if (m := re.match(r"M-(\d+)", item.get("mission_id", "")))]
    next_id = f"M-{(max(nums) + 1 if nums else 1):03d}"
    new_m = {
        "mission_id": next_id,
        "title": title,
        "status": "IN_PROGRESS",
        "progress_pct": 0,
        "assigned_owner": owner or "대장장이 (기본 12명 탄력 편성)",
        "red_team_panel": "레드팀 배정 대기",
        "started_at": datetime.now().strftime("%Y-%m-%d"),
        "target_milestone": target or "본부장님 최종 완료 선언",
        "blockers": "없음",
        "next_action": "초기 WBS 착수"
    }
    existing.append(new_m)
    data["missions"] = existing
    data["updated_at"] = datetime.now().strftime("%Y-%m-%d")
    save_json(MISSIONS_PATH, data)
    return new_m


def handle_update_mission(mission_id: str, progress: int | None, status: str | None, next_action: str | None) -> dict | None:
    data = load_json(MISSIONS_PATH, {"missions": []})
    for m in data.get("missions", []):
        if m.get("mission_id") == mission_id:
            if progress is not None:
                m["progress_pct"] = max(0, min(100, progress))
            if status:
                m["status"] = status
            if next_action:
                m["next_action"] = next_action
            data["updated_at"] = datetime.now().strftime("%Y-%m-%d")
            save_json(MISSIONS_PATH, data)
            return m
    return None


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(description="/zz우리팀 v2.1 통합 사령부 엔진")
    parser.add_argument("--days", type=int, default=7, help="RPA-001 스캔 기간(일, 기본 7일)")
    parser.add_argument("--save", action="store_true", help="reports/ 폴더에 날짜별 보고서 영구 저장")
    parser.add_argument("--tag", type=str, default="ADHOC", choices=["ADHOC", "WEEKLY", "DAILY"], help="정기/수시 보고서 구분 태그 (동시쓰기 충돌 방지)")
    parser.add_argument("--json", action="store_true", help="JSON 형식 출력")
    parser.add_argument("--add-mission", type=str, help="신규 특별업무 등록")
    parser.add_argument("--owner", type=str, default="", help="특별업무 담당자")
    parser.add_argument("--target", type=str, default="", help="특별업무 목표 마일스톤")
    parser.add_argument("--update-mission", type=str, help="특별업무 ID 갱신 (예: M-001)")
    parser.add_argument("--progress", type=int, default=None, help="진척률 (0~100)")
    parser.add_argument("--status", type=str, default=None, help="상태")
    parser.add_argument("--next-action", type=str, default=None, help="다음 액션")
    args = parser.parse_args()

    if args.add_mission:
        created = handle_add_mission(args.add_mission, args.owner, args.target)
        record_telemetry("zz_우리팀", "add_mission", "OK", created["mission_id"])
        print(json.dumps({"action": "mission_added", "mission": created}, ensure_ascii=False, indent=2))
        return

    if args.update_mission:
        updated = handle_update_mission(args.update_mission, args.progress, args.status, args.next_action)
        record_telemetry("zz_우리팀", "update_mission", "OK" if updated else "NOT_FOUND", args.update_mission)
        print(json.dumps({"action": "mission_updated", "mission": updated}, ensure_ascii=False, indent=2))
        return

    manifest = load_json(MANIFEST_PATH)
    rpa_reg = load_json(RPA_REG_PATH)
    missions = load_json(MISSIONS_PATH)
    decisions_doc = load_json(DECISIONS_PATH, {"decisions": {}})
    decisions_map = decisions_doc.get("decisions", {})

    active_jobs = [j for j in rpa_reg.get("jobs", []) if j.get("status") == "ACTIVE"]
    if not active_jobs:
        raise RuntimeError("rpa_registry.json에 ACTIVE 상태의 RPA 잡이 없습니다.")

    active_results = []
    for job in active_jobs:
        if job.get("rpa_id") == "RPA-001":
            active_results.append(scan_recent_work(job, decisions_map, days=args.days))

    report_md = render_markdown_report(manifest, active_results, missions)

    saved_path = None
    if args.save:
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        stamp = datetime.now().strftime("%Y-%m-%d_%H%M%S")
        saved_path = REPORTS_DIR / f"{stamp}_{args.tag}_zz우리팀_{args.days}일보고서.md"
        atomic_write_text(saved_path, report_md)
        latest_name = f"LATEST_{args.tag}.md" if args.tag in ("WEEKLY", "DAILY") else "LATEST_REPORT.md"
        atomic_write_text(REPORTS_DIR / latest_name, report_md)

    record_telemetry("zz_우리팀", f"report_{args.tag.lower()}_{args.days}d", "OK", f"candidates={len(active_results[0]['unassetized_candidates'])}")

    if args.json:
        payload = {
            "manifest": manifest,
            "rpa_results": active_results,
            "missions": missions,
            "saved_report": str(saved_path) if saved_path else None
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        if saved_path:
            print(f"[SAVED] {saved_path}\n")
        print(report_md)


if __name__ == "__main__":
    main()
