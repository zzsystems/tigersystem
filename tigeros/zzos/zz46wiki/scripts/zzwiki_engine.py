#!/usr/bin/env python3
r"""
ZZ-OS [46] /zz46wiki (= /zzwiki · /zz위키 · /zz위키_적용기법)
Living ZZ-OS Encyclopedia & Skill Evolution Engine (v1.0)
Generates public README encyclopedias for zzwiki.01.basecamp ~ zzwiki.NN.<slug>
while preserving accumulated real-world cases & skill upgrade history losslessly.
Pure Python 3 standard library only (0 external packages, $0.00 API cost).
"""
import argparse
import datetime
import importlib.util
import json
import os
import pathlib
import re
import subprocess
import sys
import urllib.parse

ZZOS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos"
REG_PATH = ZZOS_DIR / "zzos_4set_registry.json"
WIKI_ROOT = ZZOS_DIR / "zzwiki_encyclopedia"
EVO_DB_PATH = WIKI_ROOT / "WIKI_EVOLUTION_LOG.json"
SOTA_ENGINE_PATH = ZZOS_DIR / "zz36sota" / "scripts" / "zzsota_engine.py"
MDREADER_VBS = ZZOS_DIR / "zz18mdreader" / "zzmdreader_launch.vbs"

CONSOLE_REPLACEMENTS = [
    ("·", " / "),
    ("—", " - "),
    ("–", " - "),
    ("★", "[*]"),
    ("📖", "[WIKI]"),
    ("📚", "[INDEX]"),
    ("🛡️", "[SHIELD]"),
    ("🛡", "[SHIELD]"),
    ("🔍", "[LOOKUP]"),
    ("🔥", "[HOT]"),
    ("🌱", "[LIVE]"),
    ("⚡", "[CLI]"),
    ("◀", "<"),
    ("▶", ">"),
    ("➔", "->"),
    ("──▶", "-->"),
    ("◀──", "<--"),
    ("≥", ">="),
    ("≤", "<="),
    ("&nbsp;", " "),
]


def safe_print(text: str):
    """Print cleanly on both UTF-8 terminals and default Windows CP949 PowerShell."""
    enc = (getattr(sys.stdout, "encoding", None) or "utf-8").lower()
    out = text
    if "utf" not in enc:
        for src, dst in CONSOLE_REPLACEMENTS:
            out = out.replace(src, dst)
        out = out.encode(enc, errors="replace").decode(enc, errors="replace")
    print(out)


def launch_in_mdreader(target_path: pathlib.Path):
    if MDREADER_VBS.exists() and os.name == "nt":
        subprocess.Popen(["wscript.exe", str(MDREADER_VBS), str(target_path)])
        safe_print(f"[ZZ-OS 46 /zz46wiki OPEN] /zz18mdreader 전용 뷰어로 열었습니다: {target_path}")
    elif os.name == "nt" and hasattr(os, "startfile"):
        os.startfile(str(target_path))
        safe_print(f"[ZZ-OS 46 /zz46wiki OPEN] 기본 앱으로 열었습니다: {target_path}")
    else:
        safe_print(f"[INFO] 파일 경로: {target_path}")


def sanitize_public_paths(text: str) -> str:
    text = re.sub(r"file:///C:/Users/note", "file:///~", text, flags=re.I)
    text = re.sub(r"C:\\\\Users\\\\note", "%USERPROFILE%", text, flags=re.I)
    text = re.sub(r"C:\\Users\\note", "%USERPROFILE%", text, flags=re.I)
    text = re.sub(r"C:/Users/note", "~", text, flags=re.I)
    return text


def wiki_id_for_module(m: dict) -> str:
    slug = re.sub(r"^zz\d{2}", "", m["primary"])
    return f"zzwiki.{m['no']}.{slug}"


def category_for_no(no_str: str) -> tuple[str, str]:
    n = int(no_str)
    if 1 <= n <= 21:
        return ("01_core", "1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)")
    if 22 <= n <= 29:
        return ("02_direct", "2) 스카이다이브 실시간 Direct 창작 스튜디오 (`22 ~ 29`)")
    if 30 <= n <= 36:
        return ("03_studio_sota", "3) 특화 스튜디오 · 감사 · SOTA 방어막 (`30 ~ 36`)")
    if 37 <= n <= 45:
        return ("04_craft", "4) 전통 장인 방식 결정론 마스터 시리즈 (`37 ~ 45`)")
    return ("05_wiki_next", "5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)")


def parse_skill_md(md_path: pathlib.Path) -> tuple[str, str]:
    if not md_path.exists():
        return ("", "")
    raw = md_path.read_text(encoding="utf-8", errors="ignore")
    desc = ""
    body = raw
    fm = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|$)", raw, re.S)
    if fm:
        fm_txt = fm.group(1)
        m_d = re.search(r"^description:\s*(.+)$", fm_txt, re.M)
        if m_d:
            desc = m_d.group(1).strip().strip('"').strip("'")
        body = raw[fm.end():]
    desc = desc.split(" [4조1셋트:")[0].strip()
    return (sanitize_public_paths(desc), sanitize_public_paths(body.strip()))


def extract_sbom_table(sbom_path: pathlib.Path) -> str:
    if not sbom_path.exists():
        return "_SBOM 문서 미등록_"
    txt = sanitize_public_paths(sbom_path.read_text(encoding="utf-8", errors="ignore"))
    m = re.search(r"## 1\.\s*채택 오픈소스.*?\n(.*?)(?:\n---|\n## 2\.)", txt, re.S)
    if m:
        return m.group(1).strip()
    return "_SBOM 표 추출 생략 (원본 APPLIED_TECH_SBOM.md 참조)_"


def load_registry() -> list[dict]:
    if not REG_PATH.exists():
        print(f"[ERROR] 레지스트리를 찾을 수 없습니다: {REG_PATH}")
        sys.exit(1)
    return json.loads(REG_PATH.read_text(encoding="utf-8")).get("modules", [])


def load_evolution_db() -> dict:
    if EVO_DB_PATH.exists():
        return json.loads(EVO_DB_PATH.read_text(encoding="utf-8"))
    return {
        "schema_version": "1.0",
        "updated_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "description": "ZZ-OS 살아있는 백과사전 — 실전 사례 누적 및 스킬 고도화 진화 영구 DB",
        "modules": {},
    }


def save_evolution_db(db: dict):
    WIKI_ROOT.mkdir(parents=True, exist_ok=True)
    db["updated_at"] = datetime.datetime.now().isoformat(timespec="seconds")
    EVO_DB_PATH.write_text(json.dumps(db, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def ensure_module_record(db: dict, m: dict, today: str) -> dict:
    wid = wiki_id_for_module(m)
    rec = db["modules"].get(wid)
    if rec is None:
        rec = {
            "no": m["no"],
            "wiki_id": wid,
            "primary": m["primary"],
            "current_version": "v1.0",
            "cases": [],
            "evolutions": [
                {
                    "version": "v1.0",
                    "date": today,
                    "change": f"ZZ-OS [{m['no']}] `/{m['primary']}` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립)",
                    "from_case": "BASELINE",
                }
            ],
        }
        db["modules"][wid] = rec
    else:
        rec["no"] = m["no"]
        rec["primary"] = m["primary"]
    return rec


def url_encode_folder(folder_name: str) -> str:
    return urllib.parse.quote(folder_name, safe="._-")


def render_module_readme(
    m: dict,
    idx: int,
    modules: list[dict],
    rec: dict,
) -> str:
    wid = wiki_id_for_module(m)
    pri, en, ko, tech = m["primary"], m["en"], m["ko"], m["tech"]
    shield = m.get("sota_shield", True)
    shield_badge = (
        "🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)"
        if shield
        else "🔍 단순조회 전용 모듈 (Read-Only Lookup)"
    )

    prev_link = (
        f"[◀ 이전: `/{wiki_id_for_module(modules[idx - 1])}`](../{url_encode_folder(wiki_id_for_module(modules[idx - 1]))}/README.md)"
        if idx > 0
        else "◀ 이전 없음"
    )
    next_link = (
        f"[▶ 다음: `/{wiki_id_for_module(modules[idx + 1])}`](../{url_encode_folder(wiki_id_for_module(modules[idx + 1]))}/README.md)"
        if idx < len(modules) - 1
        else "▶ 다음 없음"
    )

    sk_path = ZZOS_DIR / pri / "SKILL.md"
    sb_path = ZZOS_DIR / m["sbom"]
    desc, body = parse_skill_md(sk_path)
    sbom_tbl = extract_sbom_table(sb_path)

    # Trim duplicate trailing standard sections from embedded body so the wiki README stays crisp & clean
    body_clean = re.split(r"\n---\s*\n+## \[SOTA · Open-Source 이중 방어막\]", body, maxsplit=1)[0]
    body_clean = re.split(r"\n---\s*\n+## \[4조 1셋트 표준\]", body_clean, maxsplit=1)[0]
    # Remove redundant top H1 from SKILL.md body (wiki provides its own unified H1)
    body_clean = re.sub(r"^#\s+[^\n]+\n+", "", body_clean.strip(), count=1)

    scripts_dir = ZZOS_DIR / pri / "scripts"
    py_scripts = sorted(p.name for p in scripts_dir.glob("*.py")) if scripts_dir.is_dir() else []
    script_hint = (
        f'python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\{pri}\\scripts\\{py_scripts[0]}"'
        if py_scripts
        else f"채팅창에서 `/{en}` 또는 `/{ko}` 직접 호출"
    )

    cases = rec.get("cases", [])
    evos = rec.get("evolutions", [])
    cur_ver = rec.get("current_version", "v1.0")

    if cases:
        case_blocks = []
        for c in cases:
            case_blocks.append(
                f"### `{c['id']}` — {c['title']} ({c['date']})\n"
                f"- **적용 상황·방법**: {c['summary']}\n"
                f"- **실측 결과**: {c['outcome']}\n"
                f"- **핵심 교훈(고도화 포인트)**: {c.get('lesson') or '실전 검증 완료'}"
            )
        cases_md = "\n\n".join(case_blocks)
    else:
        cases_md = (
            "> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 "
            "본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.\n"
            "> ```powershell\n"
            f'> python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz46wiki\\scripts\\zzwiki_engine.py" add-case --module {m["no"]} --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"\n'
            "> ```"
        )

    evo_rows = [
        "| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |",
        "| :---: | :---: | :--- | :---: |",
    ]
    for e in evos:
        evo_rows.append(f"| **`{e['version']}`** | {e['date']} | {e['change']} | `{e.get('from_case', 'BASELINE')}` |")
    evo_md = "\n".join(evo_rows)

    _, cat_title = category_for_no(m["no"])

    return f"""# 📖 `/{wid}` — ZZ-OS `[{m['no']}]` `/{pri}` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; {prev_link} &nbsp;|&nbsp; {next_link}  
> [원본 SKILL.md](../../{url_encode_folder(pri)}/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../{url_encode_folder(pri)}/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/{wid}`** · **현재 진화 버전**: **`{cur_ver}`** · **누적 실전 사례**: **`{len(cases)}건`**
- **소속 카테고리**: {cat_title}
- **방어막 등급**: {shield_badge}
- **핵심 요약**: {desc}

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/{pri}`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/{en}`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/{ko}`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/{tech}`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/{en} <원하는 작업 내용>` 또는 `/{ko} <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /{en} + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   {script_hint}
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz36sota\\scripts\\zzsota_engine.py" verify --dir "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\{pri}" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

{body_clean}

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

{sbom_tbl}

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/{tech}` (APPLIED_TECH_SBOM.md)](../../{url_encode_folder(pri)}/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
{cases_md}
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
{evo_md}
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz46wiki\\scripts\\zzwiki_engine.py" add-evolution --module {m['no']} --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-{m['no']}-001"
> ```
"""


def render_master_index(modules: list[dict], db: dict) -> str:
    today = datetime.date.today().isoformat()
    total_cases = sum(len(db["modules"].get(wiki_id_for_module(m), {}).get("cases", [])) for m in modules)
    total_evos = sum(len(db["modules"].get(wiki_id_for_module(m), {}).get("evolutions", [])) for m in modules)
    shielded = sum(1 for m in modules if m.get("sota_shield", True))

    grouped: dict[str, tuple[str, list[dict]]] = {}
    for m in modules:
        ckey, ctitle = category_for_no(m["no"])
        if ckey not in grouped:
            grouped[ckey] = (ctitle, [])
        grouped[ckey][1].append(m)

    sections = []
    for ckey in sorted(grouped.keys()):
        ctitle, items = grouped[ckey]
        rows = [
            f"### {ctitle}",
            "",
            "| # | 백과사전 항목 (클릭 열람) | 4조 1셋트 호출 (영문 · 한글) | 버전 | 누적사례 | 핵심 요약 |",
            "| :-: | :--- | :--- | :---: | :---: | :--- |",
        ]
        for m in items:
            wid = wiki_id_for_module(m)
            rec = db["modules"].get(wid, {})
            ver = rec.get("current_version", "v1.0")
            ccnt = len(rec.get("cases", []))
            desc, _ = parse_skill_md(ZZOS_DIR / m["primary"] / "SKILL.md")
            short = desc if len(desc) <= 68 else desc[:65] + "..."
            link = f"[`/{wid}`](./{url_encode_folder(wid)}/README.md)"
            rows.append(f"| `{m['no']}` | {link} | `/{m['en']}` · `/{m['ko']}` | `{ver}` | `{ccnt}건` | {short} |")
        sections.append("\n".join(rows))

    # Recent cases & evolutions feed
    recent_events = []
    for m in modules:
        wid = wiki_id_for_module(m)
        rec = db["modules"].get(wid, {})
        for c in rec.get("cases", []):
            recent_events.append((c["date"], f"**[사례]** [`/{wid}`](./{url_encode_folder(wid)}/README.md) — `{c['id']}` {c['title']}"))
        for e in rec.get("evolutions", []):
            if e.get("from_case") != "BASELINE":
                recent_events.append((e["date"], f"**[고도화 {e['version']}]** [`/{wid}`](./{url_encode_folder(wid)}/README.md) — {e['change']}"))
    recent_events.sort(key=lambda x: x[0], reverse=True)
    if recent_events:
        feed_md = "\n".join(f"- `{dt}` {msg}" for dt, msg in recent_events[:15])
    else:
        feed_md = (
            f"- `{today}` **ZZ-OS 전 {len(modules)}권 백과사전 최초 편찬 완료** (`zzwiki.01.basecamp` ~ `zzwiki.{modules[-1]['no']}.{re.sub(r'^zz\\d{2}', '', modules[-1]['primary'])}`)\n"
            "- 실전 사례가 누적(`add-case`)되고 스킬이 진화(`add-evolution`)할 때마다 이 영역에 실시간 타임라인으로 자동 기록됩니다."
        )

    joined_sections = "\n\n".join(sections)
    return f"""# 📚 TigerSYSTEM ZZ-OS 살아있는 백과사전 (`/zzwiki`)

> **공식 관리 엔진**: `ZZ-OS [46]` **`/zz46wiki`** (`= /zzwiki` · `/zz위키` · `/zz위키_적용기법`)  
> **최근 동기화**: `{today}` · **수록 모듈**: **`{len(modules)}권` (`01 ~ {modules[-1]['no']}`)** · **이중 방어막**: **`{shielded}/{len(modules)}`** · **누적 실전 사례**: **`{total_cases}건`** · **진화 기록**: **`{total_evos}건`**  
> **공개/비공개 원칙**: 본 백과사전은 누구나 열람·활용할 수 있는 공개 `tigeros/zzos` 전용 지식베이스입니다 *(개인 작업 금고 `zzskills`는 완전 비공개 격리)*.

---

## 🌱 살아있는 백과사전(Living Encyclopedia) 운영 원리
본 백과사전은 한 번 작성하고 멈추는 정적 매뉴얼이 아니라, **실전 사례가 누적될수록 스킬 자체가 함께 고도화되는 순환 진화 체계**입니다:

```text
[1] 모듈 활용 (/zzwiki.NN.slug 열람) ──▶ [2] 실전 사례 누적 (zzwiki_engine.py add-case)
                 ▲                                              │
                 │                                              ▼
[4] 백과사전 자동 동기화 (build · 무손실 보존) ◀── [3] 교훈 반영·스킬 업그레이드 (add-evolution)
```

---

## 🔥 최근 사례 누적 & 스킬 고도화 피드

{feed_md}

---

## 📖 ZZ-OS 전권 백과사전 총목차 (`01 ~ {modules[-1]['no']}`)

{joined_sections}

---

## ⚡ 백과사전 관리 명령 (Zero-Loss CLI)

```powershell
# 1) 전권 README 백과사전 동기화 (누적 사례·고도화 진화 이력 100% 보존)
python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz46wiki\\scripts\\zzwiki_engine.py" build

# 2) 특정 모듈 백과사전 즉시 열람 (터미널 CP949 안전 출력 / --open 시 /zz18mdreader 전용 뷰어 직결)
python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz46wiki\\scripts\\zzwiki_engine.py" show 01
python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz46wiki\\scripts\\zzwiki_engine.py" show 45 --open
python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz46wiki\\scripts\\zzwiki_engine.py" open

# 3) 실전 사례 누적 & 스킬 고도화 진화 기록
python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz46wiki\\scripts\\zzwiki_engine.py" add-case --module 37 --title "<제목>" --summary "<내용>" --outcome "<결과>" --lesson "<교훈>"
python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz46wiki\\scripts\\zzwiki_engine.py" add-evolution --module 37 --version "v1.1" --change "<개선내용>" --from-case "CASE-37-001"

# 4) 전권 통합 검색 & 무결성 감사
python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz46wiki\\scripts\\zzwiki_engine.py" search --query "Supabase"
python "%USERPROFILE%\\tigersystem\\tigeros\\zzos\\zz46wiki\\scripts\\zzwiki_engine.py" audit
```
"""


def resolve_module(modules: list[dict], target: str) -> dict | None:
    q = target.strip().lstrip("/").lower()
    if q.isdigit():
        q2 = q.zfill(2)
        for m in modules:
            if m["no"] == q2:
                return m
    for m in modules:
        wid = wiki_id_for_module(m).lower()
        slug = re.sub(r"^zz\d{2}", "", m["primary"]).lower()
        cands = {wid, m["no"], slug, m["primary"].lower(), m["en"].lower(), m["ko"].lower()}
        if q in cands:
            return m
    return None


def cmd_build(_args):
    modules = load_registry()
    db = load_evolution_db()
    today = datetime.date.today().isoformat()
    WIKI_ROOT.mkdir(parents=True, exist_ok=True)

    built = 0
    for idx, m in enumerate(modules):
        wid = wiki_id_for_module(m)
        rec = ensure_module_record(db, m, today)
        mdir = WIKI_ROOT / wid
        mdir.mkdir(parents=True, exist_ok=True)
        readme_md = render_module_readme(m, idx, modules, rec)
        (mdir / "README.md").write_text(readme_md, encoding="utf-8")
        built += 1

    save_evolution_db(db)
    index_md = render_master_index(modules, db)
    (WIKI_ROOT / "README.md").write_text(index_md, encoding="utf-8")

    total_cases = sum(len(v.get("cases", [])) for v in db["modules"].values())
    print("=" * 98)
    print(f"  [ZZ-OS 46 /zz46wiki BUILD] 살아있는 백과사전 전권 동기화 완료 ({built}/{len(modules)}권)")
    print(f"  경로     : {WIKI_ROOT}")
    print(f"  범위     : /{wiki_id_for_module(modules[0])} ~ /{wiki_id_for_module(modules[-1])}")
    print(f"  보존DB   : WIKI_EVOLUTION_LOG.json (누적 사례 {total_cases}건 100% 무손실 보존)")
    print("=" * 98)


def cmd_show(args):
    modules = load_registry()
    if not args.target or args.target.strip().lower() in {"index", "all", "toc"}:
        p = WIKI_ROOT / "README.md"
        if not p.exists():
            cmd_build(argparse.Namespace())
        if getattr(args, "open", False):
            launch_in_mdreader(WIKI_ROOT)
            return
        safe_print(p.read_text(encoding="utf-8"))
        return

    m = resolve_module(modules, args.target)
    if not m:
        safe_print(f"[ERROR] 일치하는 ZZ-OS 모듈을 찾을 수 없습니다: {args.target}")
        sys.exit(1)
    wid = wiki_id_for_module(m)
    p = WIKI_ROOT / wid / "README.md"
    if not p.exists():
        cmd_build(argparse.Namespace())
    if getattr(args, "open", False):
        launch_in_mdreader(p)
        return
    safe_print(p.read_text(encoding="utf-8"))


def cmd_open(args):
    args.open = True
    cmd_show(args)


def cmd_add_case(args):
    modules = load_registry()
    m = resolve_module(modules, args.module)
    if not m:
        print(f"[ERROR] 모듈을 찾을 수 없습니다: {args.module}")
        sys.exit(1)
    db = load_evolution_db()
    today = datetime.date.today().isoformat()
    rec = ensure_module_record(db, m, today)
    next_no = len(rec["cases"]) + 1
    case_id = f"CASE-{m['no']}-{next_no:03d}"
    rec["cases"].append({
        "id": case_id,
        "date": today,
        "title": args.title.strip(),
        "summary": args.summary.strip(),
        "outcome": args.outcome.strip(),
        "lesson": args.lesson.strip(),
    })
    save_evolution_db(db)
    cmd_build(argparse.Namespace())
    print(f"[PASS] 실전 사례 누적 완료: {case_id} -> /{wiki_id_for_module(m)} (총 {len(rec['cases'])}건)")


def cmd_add_evolution(args):
    modules = load_registry()
    m = resolve_module(modules, args.module)
    if not m:
        print(f"[ERROR] 모듈을 찾을 수 없습니다: {args.module}")
        sys.exit(1)
    db = load_evolution_db()
    today = datetime.date.today().isoformat()
    rec = ensure_module_record(db, m, today)
    rec["current_version"] = args.version.strip()
    rec["evolutions"].append({
        "version": args.version.strip(),
        "date": today,
        "change": args.change.strip(),
        "from_case": args.from_case.strip() or "MANUAL",
    })
    save_evolution_db(db)
    cmd_build(argparse.Namespace())
    print(f"[PASS] 스킬 고도화 이력 등록 완료: /{wiki_id_for_module(m)} -> {args.version}")


def cmd_search(args):
    q = args.query.strip().lower()
    if not WIKI_ROOT.exists():
        cmd_build(argparse.Namespace())
    hits = []
    for p in sorted(WIKI_ROOT.glob("zzwiki.*/README.md")):
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if q in txt.lower():
            first = txt.splitlines()[0].lstrip("# ").strip()
            cnt = txt.lower().count(q)
            hits.append((cnt, p.parent.name, first))
    hits.sort(key=lambda x: x[0], reverse=True)
    safe_print(f"[ZZ-OS 46 /zz46wiki SEARCH] query='{args.query}' -> {len(hits)}권 매칭")
    for cnt, wid, title in hits[:25]:
        safe_print(f"  ({cnt:2d}회) /{wid:<26} | {title}")


def cmd_audit(_args):
    modules = load_registry()
    missing = []
    empty = []
    personal_leaks = []
    for m in modules:
        wid = wiki_id_for_module(m)
        p = WIKI_ROOT / wid / "README.md"
        if not p.exists():
            missing.append(wid)
            continue
        txt = p.read_text(encoding="utf-8", errors="ignore")
        if len(txt.strip()) < 200:
            empty.append(wid)
        if re.search(r"C:[\\\/]Users[\\\/]note", txt, re.I):
            personal_leaks.append(wid)

    idx_ok = (WIKI_ROOT / "README.md").exists() and (WIKI_ROOT / "README.md").stat().st_size > 500
    db_ok = EVO_DB_PATH.exists()
    ok = idx_ok and db_ok and not missing and not empty and not personal_leaks
    print("=" * 98)
    print(f"  [ZZ-OS 46 /zz46wiki AUDIT] {'100% PASS' if ok else 'FAIL'}")
    print(f"  전권 완비 : {len(modules) - len(missing)}/{len(modules)}권 | 총목차: {idx_ok} | 진화DB: {db_ok}")
    print(f"  품질 점검 : 누락={len(missing)} | 부실(<200B)={len(empty)} | 개인경로 누출={len(personal_leaks)}")
    print("=" * 98)
    if SOTA_ENGINE_PATH.exists():
        spec = importlib.util.spec_from_file_location("zzsota_engine", str(SOTA_ENGINE_PATH))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.cmd_verify(argparse.Namespace(dir=str(ZZOS_DIR / "zz46wiki"), with_opensource=True))
    if not ok:
        sys.exit(2)


def main():
    parser = argparse.ArgumentParser(description="ZZ-OS [46] /zz46wiki — Living ZZ-OS Encyclopedia Engine")
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("build", help="Build/sync all zzwiki.NN.<slug>/README.md & master index (lossless)")

    p_show = sub.add_parser("show", help="Display a module encyclopedia README (or open in /zz18mdreader)")
    p_show.add_argument("target", nargs="?", default="index", help="Module number (01), slug (basecamp), zzwiki.01.basecamp, or 'index'")
    p_show.add_argument("--open", "-o", action="store_true", help="Open directly in /zz18mdreader dedicated viewer window")

    p_open = sub.add_parser("open", help="Open encyclopedia folder or module README directly in /zz18mdreader")
    p_open.add_argument("target", nargs="?", default="index", help="Module number/name or 'index' (default: whole encyclopedia)")

    p_case = sub.add_parser("add-case", help="Append a real-world field case to a module wiki")
    p_case.add_argument("--module", required=True, help="Module number or name (e.g., 37 or craft(d))")
    p_case.add_argument("--title", required=True, help="Case title")
    p_case.add_argument("--summary", required=True, help="How the skill was applied")
    p_case.add_argument("--outcome", required=True, help="Measured outcome / deliverable")
    p_case.add_argument("--lesson", default="", help="Key lesson for future skill upgrades")

    p_evo = sub.add_parser("add-evolution", help="Record a skill version upgrade in the wiki")
    p_evo.add_argument("--module", required=True, help="Module number or name")
    p_evo.add_argument("--version", required=True, help="New version label (e.g., v1.1)")
    p_evo.add_argument("--change", required=True, help="Upgrade summary")
    p_evo.add_argument("--from-case", default="MANUAL", help="Triggering case ID (e.g., CASE-37-001)")

    p_search = sub.add_parser("search", help="Search across all ZZ-OS encyclopedia READMEs")
    p_search.add_argument("--query", required=True, help="Search keyword")

    sub.add_parser("audit", help="Audit all wiki READMEs, evolution DB, zero personal paths, and Clean-Room")

    args = parser.parse_args()
    if args.cmd == "build":
        cmd_build(args)
    elif args.cmd == "show":
        cmd_show(args)
    elif args.cmd == "open":
        cmd_open(args)
    elif args.cmd == "add-case":
        cmd_add_case(args)
    elif args.cmd == "add-evolution":
        cmd_add_evolution(args)
    elif args.cmd == "search":
        cmd_search(args)
    elif args.cmd == "audit":
        cmd_audit(args)
    else:
        cmd_build(args)


if __name__ == "__main__":
    main()
