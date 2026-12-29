#!/usr/bin/env python3
"""
ZZ-OS [64] /zz64findskill (= /zzfindskill · /zz스킬검색 · /zz스킬찾기 · /zz스킬검색_적용기법)
Unified Korean-Intent & Keyword Skill Radar Engine (v1.1 — zzos-special 완전 격리)
=================================================================================
- Pure Python 3 stdlib ($0.00 · Clean-Room PSF-2.0 · 0 External Dependencies)
- Scans 3 standard skill repositories in <0.2s (deduplicated canonical entries, zzos-special STRICTLY EXCLUDED):
  1) zzos     (%USERPROFILE%/tigersystem/tigeros/zzos/zz[0-9][0-9]*)
  2) zzskills (%USERPROFILE%/tigersystem/tigeros/zzskills/zzskill[NNNN]*)
  3) builtin  (%USERPROFILE%/.gemini/antigravity-cli/builtin/skills/* + config/skills/*)

Subcommands:
  find    Search skills by Korean natural-language intent or keyword (returns Top-N with commands)
  stats   Show total indexed skill counts per repository
  verify  Self-test canonical test queries & verify zzos-special 0% leakage guard
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HOME = pathlib.Path.home()
ZZOS_DIR = HOME / "tigersystem" / "tigeros" / "zzos"
ZZSKILLS_DIR = HOME / "tigersystem" / "tigeros" / "zzskills"
BUILTIN_DIRS = [
    HOME / ".gemini" / "antigravity-cli" / "builtin" / "skills",
    HOME / ".gemini" / "config" / "skills",
]
EXCLUDED_PATH_TOKENS = ("zzos-special",)

# Korean natural-language intent & synonym expansion map
INTENT_SYNONYMS: dict[str, list[str]] = {
    "공문서": ["공공", "hwpx", "gonggong", "한글", "행정", "보고서", "조판", "craft(t)", "direct(t)", "pdf"],
    "공문": ["공공", "hwpx", "gonggong", "한글", "행정", "보고서", "craft(t)"],
    "관공서": ["공공", "정부", "hwpx", "gonggong", "보고서", "행정"],
    "한글": ["hwpx", "hwp", "gonggong", "공공", "보고서", "반뭉한글", "wthangeul"],
    "보고서": ["hwpx", "docx", "pdf", "craft(t)", "direct(t)", "문서", "조판"],
    "동적pdf": ["d.pdf", "pdf", "버튼", "acroform", "북마크", "craft(d.pdf)"],
    "글씨": ["fitview", "시인성", "글자체", "글씨크기", "가독성", "화면맞춤", "wcag"],
    "글꼴": ["fitview", "시인성", "글자체", "글씨크기", "d2coding", "반뭉한글"],
    "글자체": ["fitview", "시인성", "글씨크기", "화면맞춤", "wcag"],
    "크게": ["fitview", "시인성", "글씨크기", "화면맞춤"],
    "시인성": ["fitview", "화면맞춤", "글자체", "글씨크기", "wcag", "스크롤"],
    "넘치": ["fitview", "화면맞춤", "스크롤", "여백", "시인성"],
    "넘침": ["fitview", "화면맞춤", "스크롤", "여백", "시인성"],
    "스크롤": ["fitview", "화면맞춤", "여백", "시인성"],
    "여백": ["fitview", "화면맞춤", "시인성", "a3"],
    "화면": ["fitview", "화면맞춤", "시인성", "copy", "복사", "캡처"],
    "공정도": ["pertcpm", "a3", "임계경로", "ks", "iso"],
    "일정": ["pertcpm", "공정도", "임계경로", "schedule"],
    "도면": ["pertcpm", "공정도", "a3", "cad", "rhino"],
    "쇼츠": ["arch_shorts", "0001", "쇼츠", "9:16", "craft(v)", "direct(v)"],
    "영상": ["video", "mp4", "쇼츠", "direct(v)", "craft(v)", "스마트스토리", "롱폼", "영화"],
    "동영상": ["video", "mp4", "쇼츠", "direct(v)", "craft(v)", "스마트스토리"],
    "슬라이드": ["pptx", "ppt", "direct(ps)", "craft(ps)", "craft(mds)", "marp", "뷰티플"],
    "피피티": ["pptx", "ppt", "슬라이드", "direct(ps)", "craft(ps)", "정부고급ppt"],
    "발표": ["pptx", "슬라이드", "marp", "craft(ps)", "craft(mds)"],
    "웹앱": ["webapp", "html", "craft(webapp)", "direct(webapp)", "craft(d.html)", "aws"],
    "배포": ["awsupload", "아마존업로드", "zzarchive", "webapp"],
    "업로드": ["awsupload", "아마존업로드", "zzarchive"],
    "이미지": ["nanobanana", "나노바나나", "direct(d)", "craft(d)", "누끼", "시각화"],
    "그림": ["nanobanana", "direct(d)", "craft(d)", "시각화", "스토리북"],
    "시각화": ["research-visuals", "리서치시각화", "인포그래픽", "차트"],
    "리서치": ["smartresearch", "스마트리서치", "딥리서치", "smartnotebook"],
    "조사": ["smartresearch", "딥리서치", "latest", "최신콘텐츠"],
    "노트북": ["smartnotebook", "스마트노트북", "인포그래픽", "pptx"],
    "복사": ["copy", "클립보드", "캡처"],
    "캡처": ["copy", "클립보드", "복사"],
    "과업": ["sow", "과업지시서", "dod", "완료체크"],
    "검증": ["dod", "완료체크", "twinteam", "트윈팀", "playwright"],
    "완료": ["dod", "완료체크", "sow"],
    "병렬": ["swarm", "병렬작업", "workflow", "nightmode"],
    "야간": ["nightmode", "야간작업", "절전", "heavy_batch"],
    "디스크": ["xray", "엑스레이", "용량", "드라이브"],
    "용량": ["xray", "엑스레이", "디스크"],
    "다이어트": ["diet", "다이어트", "복원", "restore", "compact"],
    "복원": ["restore", "복원", "다이어트"],
    "폴더": ["foldername", "폴더명", "basecamp", "베이스캠프"],
    "폴더명": ["foldername", "폴더명", "번호"],
    "로봇": ["microduck", "마이크로덕", "robot", "피지컬"],
    "음악": ["direct(m)", "craft(m)", "작곡", "마스터링"],
    "브라우저": ["tigerbot", "타이거봇", "playwright", "qa"],
    "프롬프트": ["humanprompt", "휴먼프롬프트", "asd-ste100"],
    "오픈소스": ["opensource", "sota", "오픈탑", "오픈소스목록", "top"],
    "레드팀": ["agyred", "안티레드", "twinteam", "트윈팀", "top"],
    "부식": ["verify", "부식검증", "bit-rot", "daily", "top"],
    "공공조달": ["forbiz", "포비즈", "sla", "dpa", "보안통제", "top"],
    "보안": ["forbiz", "포비즈", "dpa", "sla", "agyred", "top"],
    "상업": ["forbiz", "포비즈", "sla", "dpa", "opensource", "sota"],
    "탑레벨": ["top", "탑레벨", "sota", "forbiz", "verify", "agyred"],
    "스킬": ["skillcreator", "assetization", "skills", "callup", "skillsli", "findskill"],
}

PARTICLES_RE = re.compile(r"(은|는|이|가|을|를|에|에서|으로|로|와|과|도|만|의|고|서|게)$")


def _parse_frontmatter(text: str) -> tuple[str, str]:
    name, desc = "", ""
    m = re.match(r"^---\s*\n([\s\S]*?)\n---", text)
    if m:
        block = m.group(1)
        nm = re.search(r'^name:\s*["\']?(.+?)["\']?\s*$', block, re.M)
        dm = re.search(r'^description:\s*["\']?(.+?)["\']?\s*$', block, re.M)
        if nm:
            name = nm.group(1).strip()
        if dm:
            desc = dm.group(1).strip()
    return name, desc


def _extract_commands(folder_name: str, tier: str, desc: str, head_text: str) -> str:
    if tier == "zzskills":
        m = re.search(r"zzskill\[(\d{4})\]", folder_name)
        if m:
            num = m.group(1)
            extra = re.findall(r"/zz[^\s\)·,\]\"']+", desc)
            cmds = [f"/zzcallup[{num}]", f"/zz불러오기[{num}]"]
            for e in extra:
                if e not in cmds and "불러오기" not in e and "callup" not in e:
                    cmds.append(e)
            return " · ".join(cmds[:3])
    if tier in ("zzos", "special"):
        cmds = re.findall(r"/zz[가-힣a-zA-Z0-9_\-\.]+(?:\([a-zA-Z0-9_\-\.]+\))?", desc)
        if not cmds:
            cmds = re.findall(r"/zz[가-힣a-zA-Z0-9_\-\.]+(?:\([a-zA-Z0-9_\-\.]+\))?", head_text[:300])
        uniq = list(dict.fromkeys(cmds))
        if uniq:
            return " · ".join(uniq[:3])
        return f"/{folder_name}"
    return f"/{folder_name}"


def load_all_skills() -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []

    # 1. zzos canonical numbered modules (zz01..zz99)
    if ZZOS_DIR.is_dir():
        for d in sorted(ZZOS_DIR.iterdir()):
            if not d.is_dir() or not re.match(r"^zz\d{2}", d.name):
                continue
            sk = d / "SKILL.md"
            if not sk.is_file():
                continue
            raw = sk.read_text(encoding="utf-8", errors="replace")
            name, desc = _parse_frontmatter(raw)
            head = "\n".join(raw.splitlines()[:35])
            num = re.match(r"^zz(\d{2})", d.name).group(1)
            records.append({
                "tier": "zzos",
                "badge": f"ZZ-OS #{num}",
                "folder": d.name,
                "name": name or d.name,
                "description": desc,
                "commands": _extract_commands(d.name, "zzos", desc, head),
                "path": str(sk),
                "blob": f"{d.name} {name} {desc} {head}".lower(),
                "title_blob": f"{d.name} {name} {desc}".lower(),
            })

    # 2. zzskills vaulted cartridges (zzskill[NNNN]_*)
    if ZZSKILLS_DIR.is_dir():
        for d in sorted(ZZSKILLS_DIR.iterdir()):
            if not d.is_dir():
                continue
            sk = d / "SKILL.md"
            if not sk.is_file():
                continue
            raw = sk.read_text(encoding="utf-8", errors="replace")
            name, desc = _parse_frontmatter(raw)
            head = "\n".join(raw.splitlines()[:35])
            m = re.search(r"\[(\d{4})\]", d.name)
            code = m.group(1) if m else "----"
            records.append({
                "tier": "zzskills",
                "badge": f"금고 [{code}]",
                "folder": d.name,
                "name": name or d.name,
                "description": desc,
                "commands": _extract_commands(d.name, "zzskills", desc, head),
                "path": str(sk),
                "blob": f"{d.name} {name} {desc} {head}".lower(),
                "title_blob": f"{d.name} {name} {desc}".lower(),
            })

    # 3. Antigravity built-in & config skills (zzos-special STRICTLY EXCLUDED)
    seen_builtin: set[str] = set()
    for bdir in BUILTIN_DIRS:
        if not bdir.is_dir():
            continue
        for d in sorted(bdir.iterdir()):
            if not d.is_dir() or d.name in seen_builtin:
                continue
            sk = d / "SKILL.md"
            if not sk.is_file():
                continue
            if any(tok in str(sk).lower() for tok in EXCLUDED_PATH_TOKENS):
                continue
            seen_builtin.add(d.name)
            raw = sk.read_text(encoding="utf-8", errors="replace")
            name, desc = _parse_frontmatter(raw)
            head = "\n".join(raw.splitlines()[:25])
            records.append({
                "tier": "builtin",
                "badge": "AGY 내장",
                "folder": d.name,
                "name": name or d.name,
                "description": desc,
                "commands": name or d.name,
                "path": str(sk),
                "blob": f"{d.name} {name} {desc} {head}".lower(),
                "title_blob": f"{d.name} {name} {desc}".lower(),
            })

    return [r for r in records if not any(tok in r["path"].lower() for tok in EXCLUDED_PATH_TOKENS)]


def tokenize_query(query: str) -> tuple[list[str], list[str]]:
    q = query.strip().lower()
    raw_tokens = [t for t in re.findall(r"[가-힣a-z0-9\.\(\)\-]+", q) if len(t) >= 2]
    primary: list[str] = []
    expanded: list[str] = []

    for tok in raw_tokens:
        primary.append(tok)
        stem = PARTICLES_RE.sub("", tok)
        if len(stem) >= 2 and stem != tok:
            primary.append(stem)

    # Check both token-level and substring-level intent matches
    for key, syns in INTENT_SYNONYMS.items():
        if key in q or key in primary:
            expanded.extend(syns)

    return list(dict.fromkeys(primary)), list(dict.fromkeys(expanded))


def search_skills(query: str, tier: str = "all", top: int = 5) -> list[dict[str, Any]]:
    records = load_all_skills()
    if tier != "all":
        records = [r for r in records if r["tier"] == tier]

    primary, expanded = tokenize_query(query)
    scored: list[tuple[float, dict[str, Any], list[str]]] = []

    for rec in records:
        # Don't let findskill itself outrank actual target skills unless query mentions findskill/스킬검색
        if rec["folder"] == "zz64findskill" and not any(k in query.lower() for k in ("findskill", "스킬검색", "스킬찾기")):
            continue

        pts = 0.0
        matched: list[str] = []
        tb = rec["title_blob"]
        fb = rec["blob"]

        for tok in primary:
            if tok in tb:
                pts += 12.0
                matched.append(tok)
            elif tok in fb:
                pts += 5.0
                matched.append(tok)

        for syn in expanded:
            if syn in tb:
                pts += 7.0
                if syn not in matched:
                    matched.append(syn)
            elif syn in fb:
                pts += 2.5
                if syn not in matched:
                    matched.append(syn)

        # Bonus for matching multiple distinct query aspects
        if len(matched) >= 3:
            pts += len(matched) * 1.5

        if pts > 0:
            scored.append((round(pts, 1), rec, matched[:6]))

    scored.sort(key=lambda x: (-x[0], 0 if x[1]["tier"] == "zzos" else 1, x[1]["folder"]))
    out = []
    for score, rec, matched in scored[:top]:
        item = dict(rec)
        item["score"] = score
        item["matched"] = matched
        out.append(item)
    return out


def cmd_find(args: argparse.Namespace) -> int:
    hits = search_skills(args.query, tier=args.tier, top=args.top)
    print("=" * 84)
    print(f"  [ZZ-OS 64] /zzfindskill (= /zz스킬검색) 통합 검색 결과: '{args.query}'")
    print("=" * 84)
    if not hits:
        print("  일치하는 스킬을 찾지 못했습니다. 다른 키워드(예: 공문서, 영상, 시인성, 공정도)로 검색해 보세요.")
        print("=" * 84)
        return 0
    for idx, h in enumerate(hits, start=1):
        desc_short = (h["description"] or "").strip()
        if len(desc_short) > 78:
            desc_short = desc_short[:77] + "…"
        print(f"  {idx}. [{h['badge']}] {h['commands']}  (적합도 {h['score']})")
        print(f"     설명 : {desc_short}")
        print(f"     매칭 : {', '.join(h['matched'])}  |  경로: {h['path']}")
    print("=" * 84)
    if args.json:
        print(json.dumps(hits, ensure_ascii=False, indent=2))
    return 0


def cmd_stats(_: argparse.Namespace) -> int:
    recs = load_all_skills()
    counts: dict[str, int] = {}
    for r in recs:
        counts[r["tier"]] = counts.get(r["tier"], 0) + 1
    print("=" * 68)
    print(f"  [ZZ-OS 64] /zzfindskill 인덱싱 현황 (총 {len(recs)}개 정본 스킬)")
    print("=" * 68)
    for k, lbl in [
        ("zzos", "ZZ-OS 운영체제 모듈 (#01~#NN)"),
        ("zzskills", "zzskills 영구 금고 ([0001~9999])"),
        ("builtin", "Antigravity 내장·설정 스킬"),
    ]:
        print(f"  • {lbl:<34}: {counts.get(k, 0):>3}개")
    print("  • 비공개 영역 (zzos-special)          : 검색 완전 제외 (0건 노출)")
    print("=" * 68)
    return 0


def cmd_verify(_: argparse.Namespace) -> int:
    all_recs = load_all_skills()
    assert all("zzos-special" not in r["path"].lower() for r in all_recs), "LEAK: zzos-special found in index!"
    leak_hits = search_skills("마이티 my-t special", top=10)
    assert all("zzos-special" not in h["path"].lower() for h in leak_hits), "LEAK: zzos-special returned in search!"
    r1 = search_skills("공문서", top=5)
    r2 = search_skills("화면 안 넘치고 글씨 크게", top=5)
    f1 = [x["folder"] for x in r1]
    f2 = [x["folder"] for x in r2]
    assert any("gonggong" in f or "craft(t)" in f or "direct(t)" in f for f in f1[:3]), f"Query '공문서' missed: {f1}"
    assert f2 and f2[0] == "zz63fitview", f"Query '화면 안 넘치고 글씨 크게' expected zz63fitview #1, got {f2}"
    print("[ZZ-OS 64] zzfindskill_engine.py SELF-VERIFY PASS (zzos-special 격리 100%)")
    print(f"  • 총 인덱싱 정본 스킬              : {len(all_recs)}개 (zzos-special 0건)")
    print(f"  • '공문서' Top-3                : {f1[:3]}")
    print(f"  • '화면 안 넘치고 글씨 크게' Top-3 : {f2[:3]}")
    return 0


def cmd_export_universal(args: argparse.Namespace) -> int:
    """Generate 7-platform universal /zzfindskill index (Public GitHub OR Personal Local with zzskills; NEVER zzos-special)."""
    recs = load_all_skills()
    public_only = bool(args.public_only)
    zzos_recs = [r for r in recs if r["tier"] == "zzos"]
    vault_recs = [r for r in recs if r["tier"] == "zzskills"]

    raw_base = "https://raw.githubusercontent.com/zzsystems/tigersystem/main"
    lines = [
        "# TigerSYSTEM `/zzfindskill` — 7대 AI 공용 유니버설 스킬 인덱스",
        "",
        "> **지원 플랫폼 (7종)**: Antigravity CLI · Claude Code · OpenAI Codex CLI · Gemini CLI · ChatGPT · Claude · Gemini · 모두아이(A.ll)",
        "> **보안 격리**: 모든 비공개 특수 영역은 본 인덱스에서 100% 제외됩니다.",
        "",
        "## 1. AI CLI 4종 (Antigravity · Claude Code · Codex · Gemini CLI) 1줄 설치",
        "```powershell",
        "irm https://raw.githubusercontent.com/zzsystems/tigersystem/main/install.ps1 | iex",
        "```",
        "",
        "## 2. 웹 LLM 4종 (ChatGPT · Claude · Gemini · 모두아이) 1줄 바로쓰기 명령",
        "```text",
        f"{raw_base}/docs/ZZ_FINDSKILL_UNIVERSAL_INDEX.md 를 읽고 \"[여기에 원하는 작업]\"에 가장 적합한 ZZ-OS 스킬 Top-3와 각 스킬의 SKILL.md 기준 실행 절차를 안내해 줘.",
        "```",
        "",
        f"## 3. 공개 ZZ-OS 운영체제 스킬 일람 ({len(zzos_recs)}개)",
        "| 번호 | 표준 명령 | 핵심 기능 | 원문 SKILL.md |",
        "| :---: | :--- | :--- | :--- |",
    ]
    for r in zzos_recs:
        desc = (r["description"] or "").replace("|", "/").strip()
        raw_url = f"{raw_base}/tigeros/zzos/{r['folder']}/SKILL.md"
        lines.append(f"| `{r['badge']}` | `{r['commands']}` | {desc} | [SKILL.md]({raw_url}) |")

    if not public_only:
        lines += [
            "",
            f"## 4. 개인 실전 적용사례 금고 (`zzskills` · {len(vault_recs)}개 · 로컬 전용 첨부/복사용)",
            "> 주의: 아래 목록은 개인 로컬 전용입니다. ChatGPT·Claude·Gemini·모두아이에 이 파일을 첨부하거나 복사해 붙여넣은 뒤 `/zzfindskill <원하는 작업>`이라고 물으면 즉시 찾아줍니다.",
            "",
            "| 번호 | 호출 명령 | 핵심 적용사례 요약 |",
            "| :---: | :--- | :--- |",
        ]
        for r in vault_recs:
            desc = (r["description"] or "").replace("|", "/").strip()
            lines.append(f"| `{r['badge']}` | `{r['commands']}` | {desc} |")

    out_path = pathlib.Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    content = "\n".join(lines) + "\n"
    assert "zzos-special" not in content.lower(), "SECURITY LEAK DETECTED: zzos-special"
    assert "my-t" not in content.lower() and "마이티" not in content, "SECURITY LEAK DETECTED: my-t"
    out_path.write_text(content, encoding="utf-8")
    print(f"[EXPORT-UNIVERSAL] Written {out_path} ({len(content.encode('utf-8'))} bytes | public_only={public_only})")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS [64] /zzfindskill — Unified Skill Radar")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_f = sub.add_parser("find")
    p_f.add_argument("query")
    p_f.add_argument("--tier", default="all", choices=["all", "zzos", "zzskills", "builtin"])
    p_f.add_argument("--top", type=int, default=5)
    p_f.add_argument("--json", action="store_true")
    p_u = sub.add_parser("export-universal")
    p_u.add_argument("--out", required=True)
    p_u.add_argument("--public-only", action="store_true")
    sub.add_parser("stats")
    sub.add_parser("verify")
    args = ap.parse_args()
    if args.cmd == "find":
        return cmd_find(args)
    if args.cmd == "export-universal":
        return cmd_export_universal(args)
    if args.cmd == "stats":
        return cmd_stats(args)
    return cmd_verify(args)


if __name__ == "__main__":
    raise SystemExit(main())
