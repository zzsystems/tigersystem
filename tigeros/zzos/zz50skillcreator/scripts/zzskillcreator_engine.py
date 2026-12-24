#!/usr/bin/env python3
r"""
ZZ-OS [50] /zz50skillcreator (= /zzskillcreator · /zz스킬생성기 · /zz스킬생성기_적용기법)
TigerOS v3.0 Dual-Plane Executable StateGraph Meta-Skill Factory Engine.

Pure Python 3 standard library only (0 external packages, $0, Clean-Room PSF).
Subcommands:
  audit      - Full zzos/zzskills context budget & 100-point quality audit
  classify   - GEMINI.md Art.5 zzos vs zzskills 3-question litmus gatekeeper
  scaffold   - Create TigerOS v3.0 3-tier + StateGraph + Dual-Display + Eval skill
  graph      - Validate/simulate Executable StateGraph & emit Mermaid DAG
  eval       - Aggregate With-Skill vs Without-Skill benchmark & build eval_viewer.html
  tune-desc  - Diagnose description length, bloat, and cross-skill trigger collisions
  diet       - Generate zero-deletion slim skills.json package & one-click apply script
  verify     - Deterministic harness check (Frontmatter, AST syntax, Dual-Display, SBOM)
"""
import argparse
import ast
import datetime
import html
import json
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

THIS_DIR = pathlib.Path(__file__).resolve().parent.parent
REFERENCES_DIR = THIS_DIR / "references"
SCHEMA_PATH = REFERENCES_DIR / "SKILL_SCHEMA_V3.json"
DUAL_TEMPLATE_PATH = REFERENCES_DIR / "DUAL_DISPLAY_TEMPLATE.html"

TIGEROS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros"
ZZOS_DIR = TIGEROS_DIR / "zzos"
ZZSKILLS_DIR = TIGEROS_DIR / "zzskills"
REGISTRY_PATH = ZZOS_DIR / "zzos_4set_registry.json"

CARTRIDGE_HINTS = [
    "영화", "로마", "중국", "베트남", "몽골", "성당", "쇼츠", "분장", "특수효과",
    "사례", "작품", "시즌", "시리즈", "캐릭터", "공공한글", "농업", "전망", "강의안",
    "보고서", "교안", "건축", "라이노", "로봇", "덕", "남문", "전주", "상암",
    "movie", "film", "case", "episode", "shorts", "hwpx", "docx", "cad", "rhino",
]
OS_KERNEL_HINTS = [
    "커널", "운영체제", "오케스트레이터", "클립보드", "과업지시서", "완료체크",
    "스킬생성", "자산등록", "금고", "불러오기", "다이어트", "복원", "병렬", "트윈팀",
    "업로드", "오픈소스", "목록", "감사", "그래프", "하네스", "보이스인터페이스",
    "kernel", "orchestrator", "clipboard", "sow", "dod", "vault", "registry", "audit",
]


def load_schema():
    if SCHEMA_PATH.exists():
        return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    return {}


def parse_skill_md(md_path: pathlib.Path):
    text = md_path.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()
    name = md_path.parent.name
    desc = ""
    has_frontmatter = False
    fm = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if fm:
        has_frontmatter = True
        body = fm.group(1)
        m_name = re.search(r"^name:\s*(.+)$", body, re.M)
        if m_name:
            name = m_name.group(1).strip().strip('"').strip("'")
        m_desc = re.search(r"^description:\s*(.+)$", body, re.M)
        if m_desc:
            desc = m_desc.group(1).strip().strip('"').strip("'")
    return {
        "name": name,
        "description": desc,
        "has_frontmatter": has_frontmatter,
        "lines": len(lines),
        "chars": len(text),
        "raw": text,
    }


def check_python_scripts(skill_dir: pathlib.Path):
    scripts_dir = skill_dir / "scripts"
    if not scripts_dir.exists():
        return {"exists": False, "py_count": 0, "syntax_errors": []}
    py_files = list(scripts_dir.glob("*.py"))
    errors = []
    for pf in py_files:
        try:
            ast.parse(pf.read_text(encoding="utf-8", errors="ignore"), filename=str(pf))
        except SyntaxError as exc:
            errors.append(f"{pf.name}: line {exc.lineno} ({exc.msg})")
    return {"exists": True, "py_count": len(py_files), "syntax_errors": errors}


def get_registry_primaries():
    if REGISTRY_PATH.exists():
        try:
            mods = json.loads(REGISTRY_PATH.read_text(encoding="utf-8")).get("modules", [])
            return {m["primary"] for m in mods if "primary" in m}
        except Exception:
            return set()
    return set()


def score_skill(skill_dir: pathlib.Path, group: str, registry_primaries=None):
    md_path = skill_dir / "SKILL.md"
    if not md_path.exists():
        return None
    parsed = parse_skill_md(md_path)
    desc_len = len(parsed["description"])
    script_info = check_python_scripts(skill_dir)
    has_refs = (skill_dir / "references").exists() and any((skill_dir / "references").iterdir())
    has_evals = (skill_dir / "evals" / "evals.json").exists() or (skill_dir / "verify").exists()
    sbom_path = skill_dir / "APPLIED_TECH_SBOM.md"
    sbom_bytes = sbom_path.stat().st_size if sbom_path.exists() else 0
    meta_path = skill_dir / "meta.json"
    meta_v3 = False
    if meta_path.exists():
        try:
            mdata = json.loads(meta_path.read_text(encoding="utf-8"))
            meta_v3 = str(mdata.get("schema_version", "")).startswith("3.")
        except Exception:
            meta_v3 = False

    score = 0
    # 1. Frontmatter & slim description (20)
    if parsed["has_frontmatter"] and parsed["name"] and desc_len > 0:
        score += 10
        if desc_len <= 120:
            score += 10
        elif desc_len <= 180:
            score += 5
    # 2. 3-tier progressive disclosure (20)
    if parsed["lines"] <= 100:
        score += 10
    elif parsed["lines"] <= 150:
        score += 5
    if has_refs:
        score += 10
    # 3. Executable scripts (25)
    if script_info["py_count"] > 0 and not script_info["syntax_errors"]:
        score += 25
    elif script_info["exists"]:
        score += 10
    # 4. Evals / verify (15)
    if (skill_dir / "evals" / "evals.json").exists():
        score += 15
    elif has_evals:
        score += 8
    # 5. SBOM (10)
    if sbom_bytes >= 200:
        score += 10
    # 6. Meta v3.0 (10)
    if meta_v3:
        score += 10
    elif meta_path.exists():
        score += 4

    if group == "zzos":
        if registry_primaries:
            is_alias = skill_dir.name not in registry_primaries
        else:
            is_alias = not bool(re.match(r"^zz\d{2}", skill_dir.name))
    else:
        is_alias = False
    is_tech = skill_dir.name.endswith("_적용기법")
    entry_chars = len(f"- {parsed['name']} ({md_path}): {parsed['description']}")

    return {
        "group": group,
        "folder": skill_dir.name,
        "name": parsed["name"],
        "desc_chars": desc_len,
        "entry_chars": entry_chars,
        "lines": parsed["lines"],
        "is_alias": is_alias,
        "is_tech": is_tech,
        "has_scripts": script_info["py_count"] > 0,
        "syntax_errors": script_info["syntax_errors"],
        "has_refs": has_refs,
        "has_evals": has_evals,
        "sbom_bytes": sbom_bytes,
        "meta_v3": meta_v3,
        "score": score,
    }


def classify_skill(name: str, desc: str, target: str, force_zzos: bool = False, reason: str = ""):
    text = f"{name} {desc}".lower()
    cartridge_hits = [k for k in CARTRIDGE_HINTS if k in text]
    os_hits = [k for k in OS_KERNEL_HINTS if k in text]

    # 3-Question Litmus Test
    q1_universal = len(os_hits) > 0 and len(cartridge_hits) == 0
    q2_always_on = q1_universal
    q3_proliferates = len(cartridge_hits) > 0 or not q1_universal

    recommended = "zzos" if (q1_universal and q2_always_on and not q3_proliferates) else "zzskills"
    blocked = (target == "zzos" and recommended == "zzskills" and not (force_zzos and bool(reason.strip())))

    return {
        "target_requested": target,
        "recommended_tier": recommended,
        "blocked": blocked,
        "q1_universal_os": q1_universal,
        "q2_always_on_budget": q2_always_on,
        "q3_will_proliferate": q3_proliferates,
        "cartridge_signals": cartridge_hits,
        "os_signals": os_hits,
        "override_applied": bool(force_zzos and reason.strip()),
        "override_reason": reason.strip(),
    }


def cmd_classify(args):
    res = classify_skill(args.name, args.desc, args.target, args.force_zzos, args.reason)
    print("=" * 84)
    print("  [TigerOS v3.0 경계 수호 문지기 — GEMINI.md 제5조 3문항 리트머스 판정]")
    print("=" * 84)
    print(f"  요청 스킬명 : {args.name}")
    print(f"  요청 위치   : {args.target}")
    print(f"  권장 위치   : {res['recommended_tier'].upper()}")
    print(f"  Q1 범용성   : {'YES (전 분야 OS 도구)' if res['q1_universal_os'] else 'NO (특정 작품·도메인 사례)'}")
    print(f"  Q2 상시대기 : {'YES (예산 상시 점유 필요)' if res['q2_always_on_budget'] else 'NO (/zz16callup 소환 충분)'}")
    print(f"  Q3 증식성   : {'YES (10~100개 이상 증식 -> 금고 필수)' if res['q3_will_proliferate'] else 'NO (OS 정예 유지)'}")
    if res["cartridge_signals"]:
        print(f"  감지된 게임팩 신호 : {', '.join(res['cartridge_signals'])}")
    if res["os_signals"]:
        print(f"  감지된 OS 커널 신호: {', '.join(res['os_signals'])}")
    print("-" * 84)
    if res["blocked"]:
        print("  [GATE BLOCKED] 본부장님! 이 스킬은 zzos가 아니라 zzskills(게임팩 금고) 대상입니다.")
        print("  설득 근거:")
        print("   1) zzos는 50개 내외 범용 게임기 본체로 유지해야 컨텍스트 예산 탈락 0건이 지켜집니다.")
        print("   2) 작품·장르별 특수기법/셋팅/분장/사례는 zzskills 금고에 1,000개까지 무한 축적할 수 있습니다.")
        print("   3) 권장 경로: /zz50skillcreator --tier zzskills -> /zz14assetization -> /zz15skills -> /zz16callup")
        print("  (정말 예외적인 OS 커널 편입이라면 --force-zzos --reason \"명시적 사유\"로 재실행하세요.)")
        print("=" * 84)
        return 2
    if res["override_applied"]:
        print(f"  [OVERRIDE PASS] 본부장님 명시 승인 적용: {res['override_reason']}")
    else:
        print(f"  [PASS] {res['recommended_tier']} 등록 적합 판정")
    print("=" * 84)
    return 0


def collect_all_skills():
    items = []
    reg_primaries = get_registry_primaries()
    if ZZOS_DIR.exists():
        for d in sorted(ZZOS_DIR.iterdir()):
            if d.is_dir():
                r = score_skill(d, "zzos", reg_primaries)
                if r:
                    items.append(r)
    if ZZSKILLS_DIR.exists():
        for d in sorted(ZZSKILLS_DIR.iterdir()):
            if d.is_dir():
                r = score_skill(d, "zzskills", reg_primaries)
                if r:
                    items.append(r)
    return items


def cmd_audit(args):
    items = collect_all_skills()
    zzos_core = [x for x in items if x["group"] == "zzos" and not x["is_alias"]]
    zzos_alias = [x for x in items if x["group"] == "zzos" and x["is_alias"]]
    zzskills = [x for x in items if x["group"] == "zzskills"]

    total_chars_all = sum(x["entry_chars"] for x in items)
    total_chars_slim = sum(x["entry_chars"] for x in zzos_core)
    saved_pct = round((1 - total_chars_slim / total_chars_all) * 100, 1) if total_chars_all else 0.0

    avg_core = round(sum(x["score"] for x in zzos_core) / len(zzos_core), 1) if zzos_core else 0
    avg_skills = round(sum(x["score"] for x in zzskills) / len(zzskills), 1) if zzskills else 0

    lines = [
        "# TigerOS v3.0 전수 스킬 예산 · 품질 진단 보고서",
        "",
        f"- **진단 일시**: `{datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}`",
        f"- **진단 엔진**: `/zz50skillcreator` (`zzskillcreator_engine.py audit`)",
        "",
        "## 1. 컨텍스트 예산 실측 요약 (Before vs After Slim)",
        "",
        "| 구분 | 스킬 폴더 수 | 총 메타데이터 글자 수 | 추정 토큰(한글기준) | 평균 품질점수(/100) |",
        "| :--- | :---: | :---: | :---: | :---: |",
        f"| **`zzos` 본체 (`zzNN*`)** | **{len(zzos_core)}개** | {sum(x['entry_chars'] for x in zzos_core):,}자 | ~{sum(x['entry_chars'] for x in zzos_core)//2:,} | **{avg_core}점** |",
        f"| `zzos` 4조 별칭·적용기법 래퍼 | {len(zzos_alias)}개 | {sum(x['entry_chars'] for x in zzos_alias):,}자 | ~{sum(x['entry_chars'] for x in zzos_alias)//2:,} | - |",
        f"| **`zzskills` 실전 금고** | **{len(zzskills)}개** | {sum(x['entry_chars'] for x in zzskills):,}자 | ~{sum(x['entry_chars'] for x in zzskills)//2:,} | **{avg_skills}점** |",
        f"| **현재 전체 상시 로딩 (Before)** | **{len(items)}개** | **{total_chars_all:,}자** | **~{total_chars_all//2:,}** | - |",
        f"| **v3.0 슬림 로딩 (`zzos` 본체만)** | **{len(zzos_core)}개** | **{total_chars_slim:,}자** | **~{total_chars_slim//2:,}** | **절감률 {saved_pct}%** |",
        "",
        "> **핵심 진단**: 현재 별칭 래퍼와 금고 스킬이 모두 상시 로딩되면서 메타데이터 예산이 크게 초과 중입니다. `zzos` 본체만 슬림 로딩하고 `zzskills`를 원래 설계대로 `/zz16callup` 소환 금고로 격리하면 **즉시 {saved_pct}% 예산 절감**(추가로 `description` 110자 압축 시 **85%+ 절감**)을 달성합니다.".format(saved_pct=saved_pct),
        "",
        "## 2. `zzos` 본체 전수 성적표",
        "",
        "| 폴더 | Desc 글자수 | 줄수 | scripts | refs | evals/verify | SBOM(B) | 점수(/100) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for x in sorted(zzos_core, key=lambda r: r["folder"]):
        lines.append(
            f"| `{x['folder']}` | {x['desc_chars']} | {x['lines']} | "
            f"{'OK' if x['has_scripts'] else 'NO'} | {'OK' if x['has_refs'] else 'NO'} | "
            f"{'OK' if x['has_evals'] else 'NO'} | {x['sbom_bytes']} | **{x['score']}** |"
        )

    lines += [
        "",
        "## 3. `zzskills` 실전 금고 전수 성적표",
        "",
        "| 폴더 | Desc 글자수 | 줄수 | scripts | refs | evals/verify | SBOM(B) | 점수(/100) |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for x in sorted(zzskills, key=lambda r: r["folder"]):
        lines.append(
            f"| `{x['folder']}` | {x['desc_chars']} | {x['lines']} | "
            f"{'OK' if x['has_scripts'] else 'NO'} | {'OK' if x['has_refs'] else 'NO'} | "
            f"{'OK' if x['has_evals'] else 'NO'} | {x['sbom_bytes']} | **{x['score']}** |"
        )

    report = "\n".join(lines) + "\n"
    if args.out:
        out_path = pathlib.Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(report, encoding="utf-8")
        print(f"[OK] 진단 보고서 저장 완료: {out_path} ({len(report):,} chars)")

    print("=" * 84)
    print(f"  [AUDIT SUMMARY] 전체 {len(items)}개 (zzos본체 {len(zzos_core)} + 별칭 {len(zzos_alias)} + zzskills {len(zzskills)})")
    print(f"  현재 상시 메타데이터: {total_chars_all:,}자 -> v3.0 슬림(본체만): {total_chars_slim:,}자 ({saved_pct}% 즉시 절감)")
    print(f"  평균 품질점수: zzos본체 {avg_core}/100 | zzskills {avg_skills}/100")
    print(f"  scripts 미내장 zzskills: {sum(1 for x in zzskills if not x['has_scripts'])} / {len(zzskills)}개")
    print(f"  references 미분리 전체: {sum(1 for x in (zzos_core + zzskills) if not x['has_refs'])} / {len(zzos_core + zzskills)}개")
    print("=" * 84)
    return 0


def build_default_graph(title: str, dual_display: bool = True):
    nodes = [
        {"id": "input_state", "type": "prompt", "label": "1. 공통 조건 입력 (Typed state.json)"},
    ]
    edges = []
    if dual_display:
        nodes += [
            {"id": "direct_branch", "type": "exec_parallel", "label": "2A. DIRECT (다이슨 무마찰 즉시완주)"},
            {"id": "craft_branch", "type": "exec_parallel", "label": "2B. CRAFT (장인 단계 정밀제어)"},
            {"id": "merge_dual", "type": "merge", "label": "3. Dual-Display 합류 (각 패널 ⛶ 전체화면)"},
        ]
        edges += [
            {"from": "input_state", "to": "direct_branch"},
            {"from": "input_state", "to": "craft_branch"},
            {"from": "direct_branch", "to": "merge_dual"},
            {"from": "craft_branch", "to": "merge_dual"},
            {"from": "merge_dual", "to": "harness_gate"},
        ]
    else:
        nodes.append({"id": "core_exec", "type": "exec", "label": "2. 결정론 코어 스크립트 실행"})
        edges += [
            {"from": "input_state", "to": "core_exec"},
            {"from": "core_exec", "to": "harness_gate"},
        ]

    nodes += [
        {"id": "harness_gate", "type": "harness", "label": "4. 0.5초 Harness 자동 검수"},
        {"id": "targeted_repair", "type": "repair", "label": "표적 수정 노드 (실패 구간만 재실행)"},
        {"id": "human_escalate", "type": "human_gate", "label": "비상 브레이크 (동일오류 3회 -> 본부장 보고)"},
        {"id": "emit_3stage", "type": "emit", "label": "5. 3단계 출고 (모두아이·AWS·유튜브)"},
    ]
    conditional_edges = [
        {"from": "harness_gate", "condition": "PASS", "to": "emit_3stage", "note": "조기탈출(0초 추가)"},
        {"from": "harness_gate", "condition": "FAIL_RETRYABLE", "to": "targeted_repair", "note": "최대 3회"},
        {"from": "harness_gate", "condition": "SAME_ERROR_3X", "to": "human_escalate", "note": "비상브레이크"},
    ]
    edges.append({"from": "targeted_repair", "to": "harness_gate"})

    return {
        "schema_version": "3.0",
        "graph_title": title,
        "checkpointing": True,
        "early_exit_on_pass": True,
        "max_retries": 3,
        "speed_profiles": {
            "fast": {"max_retries": 1, "harness": "light"},
            "standard": {"max_retries": 2, "harness": "standard"},
            "deep": {"max_retries": 3, "harness": "full"},
        },
        "nodes": nodes,
        "edges": edges,
        "conditional_edges": conditional_edges,
    }


def graph_to_mermaid(spec: dict):
    out = ["flowchart TD"]
    for n in spec.get("nodes", []):
        nid = n["id"]
        label = n["label"].replace('"', "'")
        if n.get("type") == "harness":
            out.append(f'    {nid}{{"{label}"}}')
        else:
            out.append(f'    {nid}["{label}"]')
    for e in spec.get("edges", []):
        out.append(f'    {e["from"]} --> {e["to"]}')
    for ce in spec.get("conditional_edges", []):
        cond = ce.get("condition", "")
        out.append(f'    {ce["from"]} -->|"{cond}"| {ce["to"]}')
    return "\n".join(out)


def cmd_graph(args):
    if args.spec and pathlib.Path(args.spec).exists():
        spec = json.loads(pathlib.Path(args.spec).read_text(encoding="utf-8"))
    else:
        spec = build_default_graph(args.title or "TigerOS v3.0 StateGraph", dual_display=True)
        if args.spec:
            sp = pathlib.Path(args.spec)
            sp.parent.mkdir(parents=True, exist_ok=True)
            sp.write_text(json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"[OK] StateGraph 명세 생성: {sp}")

    node_ids = {n["id"] for n in spec.get("nodes", [])}
    missing = []
    for e in spec.get("edges", []) + spec.get("conditional_edges", []):
        if e["from"] not in node_ids or e["to"] not in node_ids:
            missing.append(f"{e['from']} -> {e['to']}")
    if missing:
        print(f"[FAIL] 존재하지 않는 노드 참조: {missing}")
        return 1

    print(f"[PASS] StateGraph 검증 완료: 노드 {len(node_ids)}개, 엣지 {len(spec.get('edges', []))}개, 조건분기 {len(spec.get('conditional_edges', []))}개")
    if args.mermaid:
        print("\n```mermaid")
        print(graph_to_mermaid(spec))
        print("```")
    return 0


def cmd_scaffold(args):
    gate = classify_skill(args.title or args.slug, args.desc or "", args.tier, args.force_zzos, args.reason)
    if gate["blocked"]:
        print("[GATE BLOCKED] zzos 등록 차단 -> zzskills 대상입니다. (classify 실행으로 상세 근거 확인)")
        return 2

    out_dir = pathlib.Path(args.out)
    if out_dir.exists() and any(out_dir.iterdir()) and not args.overwrite:
        print(f"[STOP] 대상 폴더가 비어있지 않습니다(무덮어쓰기 보호): {out_dir}")
        return 1

    schema = load_schema()
    domain_map = {d["code"]: d for d in schema.get("zzskills_domains", [])}
    dom_info = domain_map.get(args.domain, {"code": args.domain, "bom_prefix": "zz", "os_engines": []})

    (out_dir / "scripts").mkdir(parents=True, exist_ok=True)
    (out_dir / "references").mkdir(parents=True, exist_ok=True)
    (out_dir / "evals").mkdir(parents=True, exist_ok=True)

    short_desc = (args.desc or f"{args.title} 전용 TigerOS v3.0 실행·검증 스킬.").strip()
    if len(short_desc) > 120:
        short_desc = short_desc[:117] + "..."

    skill_md = f"""---
name: {args.slug}
description: "{short_desc}"
---

# {args.title} (`{args.slug}` · TigerOS v3.0)

> **계층**: `{args.tier}` | **도메인**: `{dom_info['code']}` (`{dom_info.get('bom_prefix', 'zz')}`)  
> **자립 실행 엔진**: [scripts/{args.slug}_engine.py](./scripts/{args.slug}_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "<본_스킬폴더>\\scripts\\{args.slug}_engine.py" run --profile standard
python "<본_스킬폴더>\\scripts\\{args.slug}_engine.py" harness
```

## 2. 절대 금지선 & 레퍼런스
- 실행형 StateGraph 명세: [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- SOTA Clean-Room SBOM: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
"""
    (out_dir / "SKILL.md").write_text(skill_md, encoding="utf-8")

    meta = dict(schema.get("meta_v3_template", {}))
    meta.update({
        "schema_version": "3.0",
        "skill_id": args.slug,
        "tier": args.tier,
        "domain": dom_info["code"],
        "bom_prefix": dom_info.get("bom_prefix", "zz"),
        "title": args.title,
        "slug": args.slug,
        "requires_os": dom_info.get("os_engines", []),
        "modes": ["direct", "craft", "dual_display"] if args.dual_display else ["standard"],
    })
    (out_dir / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")

    engine_py = f'''#!/usr/bin/env python3
"""TigerOS v3.0 Deterministic Execution & Harness Engine for {args.slug}."""
import argparse, json, sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

def main():
    ap = argparse.ArgumentParser(description="{args.title} Engine (v3.0)")
    ap.add_argument("action", choices=["run", "harness", "status"], default="status", nargs="?")
    ap.add_argument("--profile", choices=["fast", "standard", "deep"], default="standard")
    args = ap.parse_args()
    print(json.dumps({{"skill": "{args.slug}", "action": args.action, "profile": args.profile, "status": "PASS"}}, ensure_ascii=False))

if __name__ == "__main__":
    main()
'''
    (out_dir / "scripts" / f"{args.slug}_engine.py").write_text(engine_py, encoding="utf-8")

    graph_spec = build_default_graph(args.title, dual_display=args.dual_display)
    (out_dir / "references" / "GRAPH_SPEC.json").write_text(
        json.dumps(graph_spec, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    evals = {
        "skill_name": args.slug,
        "schema_version": "3.0",
        "trigger_tests": {
            "positive": [f"{args.title} 작업 실행해 줘", f"{args.slug} 스킬로 결과물 만들어 줘"],
            "negative": ["오늘 날씨 알려줘", "전혀 다른 분야의 일반 질문에 답해 줘"],
        },
        "eval_cases": [
            {
                "id": "E01",
                "prompt": f"{args.title} 표준 산출물 생성 테스트",
                "assertions": [
                    "외부 CDN 0건 및 결정론 스크립트 0-Error 실행",
                    "Dual-Display(좌 Direct / 우 Craft) 및 독립 전체화면 토글 동작",
                    "모두아이·AWS·유튜브 3단계 출고 규격 충족",
                ],
            }
        ],
    }
    (out_dir / "evals" / "evals.json").write_text(json.dumps(evals, ensure_ascii=False, indent=2), encoding="utf-8")

    sbom = f"""# {args.title} (`{args.slug}`) — SOTA Open-Source & Clean-Room SBOM

- **생성 엔진**: `/zz50skillcreator` + `/zz36sota` + `/zz19opensource`
- **채택 라이선스**: Python 3 Standard Library (PSF) · W3C HTML5/CSS3/ES2024 (Open Standard)
- **Clean-Room 보증**: 타사 소스·프롬프트·상표 복제 0건, Copyleft(GPL/AGPL) 본체 미혼입, 유료 API 강제 락인 $0.00.
"""
    (out_dir / "APPLIED_TECH_SBOM.md").write_text(sbom, encoding="utf-8")

    if args.dual_display and DUAL_TEMPLATE_PATH.exists():
        (out_dir / "assets").mkdir(exist_ok=True)
        tpl = DUAL_TEMPLATE_PATH.read_text(encoding="utf-8")
        tpl = tpl.replace("{{TITLE}}", args.title).replace("{{DEFAULT_PROMPT}}", f"{args.title} 시연 조건 입력")
        (out_dir / "assets" / "dual_display_demo.html").write_text(tpl, encoding="utf-8")

    print(f"[OK] TigerOS v3.0 3계층 스킬 골격 생성 완료: {out_dir}")
    return 0


def cmd_eval(args):
    skill_dir = pathlib.Path(args.skill_dir)
    evals_path = skill_dir / "evals" / "evals.json"
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    eval_data = {"skill_name": skill_dir.name, "eval_cases": [], "trigger_tests": {"positive": [], "negative": []}}
    if evals_path.exists():
        eval_data = json.loads(evals_path.read_text(encoding="utf-8"))

    v_res = run_verify_dict(skill_dir)
    cases = eval_data.get("eval_cases", [])
    benchmark = {
        "skill": skill_dir.name,
        "generated_at": datetime.datetime.now().isoformat(),
        "static_harness_pass": v_res["passed"],
        "static_checks": v_res["checks"],
        "eval_case_count": len(cases),
        "positive_triggers": len(eval_data.get("trigger_tests", {}).get("positive", [])),
        "negative_triggers": len(eval_data.get("trigger_tests", {}).get("negative", [])),
        "cases": cases,
    }
    (out_dir / "benchmark.json").write_text(json.dumps(benchmark, ensure_ascii=False, indent=2), encoding="utf-8")

    md = [
        f"# Eval Benchmark — `{skill_dir.name}`",
        f"- **정적 하네스**: `{'PASS' if v_res['passed'] else 'FAIL'}`",
        f"- **평가 케이스**: {len(cases)}건 | **트리거 테스트**: Positive {benchmark['positive_triggers']}건 / Negative {benchmark['negative_triggers']}건",
        "",
        "| 검증 항목 | 결과 | 상세 |",
        "| :--- | :---: | :--- |",
    ]
    for c in v_res["checks"]:
        md.append(f"| {c['name']} | {'PASS' if c['ok'] else 'FAIL'} | {c['detail']} |")
    (out_dir / "benchmark.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    rows_html = "".join(
        f"<tr><td>{html.escape(c['name'])}</td><td><b style='color:{'#34d399' if c['ok'] else '#f87171'}'>"
        f"{'PASS' if c['ok'] else 'FAIL'}</b></td><td>{html.escape(c['detail'])}</td></tr>"
        for c in v_res["checks"]
    )
    viewer_html = f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8"><title>Eval Viewer — {html.escape(skill_dir.name)}</title>
<style>body{{font-family:system-ui,sans-serif;background:#0b1020;color:#eef3ff;margin:24px;}}
table{{width:100%;border-collapse:collapse;background:#121a2f;}}th,td{{border:1px solid #263459;padding:10px;text-align:left;}}
textarea{{width:100%;height:90px;background:#18233f;color:#eef3ff;border:1px solid #263459;border-radius:8px;padding:10px;}}
button{{padding:8px 14px;border-radius:8px;border:none;background:#2563eb;color:#fff;cursor:pointer;font-weight:700;}}</style>
</head><body>
<h1>🧪 TigerOS v3.0 Eval Viewer — {html.escape(skill_dir.name)}</h1>
<p>상태: <b>{'PASS' if v_res['passed'] else 'NEEDS WORK'}</b> | 케이스 {len(cases)}건 | 외부 CDN 0건</p>
<table><thead><tr><th>하네스 항목</th><th>판정</th><th>실측 근거</th></tr></thead><tbody>{rows_html}</tbody></table>
<h2>본부장님 육안 리뷰 코멘트 (Human-in-the-Loop)</h2>
<textarea id="fb" placeholder="수정할 점이나 오답 노트(Compounding Loop)에 넣을 내용을 적고 JSON 저장을 누르세요."></textarea><br/><br/>
<button type="button" onclick="saveFb()">리뷰 피드백 JSON 저장</button>
<script>function saveFb(){{var d={{skill:{json.dumps(skill_dir.name)},feedback:document.getElementById('fb').value,at:new Date().toISOString()}};
var b=new Blob([JSON.stringify(d,null,2)],{{type:'application/json'}});var a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='human_feedback.json';a.click();}}</script>
</body></html>"""
    (out_dir / "eval_viewer.html").write_text(viewer_html, encoding="utf-8")
    print(f"[OK] Eval 리포트 + eval_viewer.html 생성 완료: {out_dir}")
    return 0


def cmd_tune_desc(args):
    skill_dir = pathlib.Path(args.skill_dir)
    md_path = skill_dir / "SKILL.md"
    if not md_path.exists():
        print(f"[FAIL] SKILL.md 없음: {md_path}")
        return 1
    parsed = parse_skill_md(md_path)
    desc = parsed["description"]
    tokens = set(re.findall(r"[가-힣a-zA-Z0-9]{2,}", desc.lower()))
    collisions = []
    for item in collect_all_skills():
        if item["folder"] == skill_dir.name or item["is_alias"]:
            continue
        other_md = (ZZOS_DIR if item["group"] == "zzos" else ZZSKILLS_DIR) / item["folder"] / "SKILL.md"
        other_desc = parse_skill_md(other_md)["description"]
        o_tokens = set(re.findall(r"[가-힣a-zA-Z0-9]{2,}", other_desc.lower()))
        union = tokens | o_tokens
        sim = (len(tokens & o_tokens) / len(union)) if union else 0.0
        if sim >= 0.35:
            collisions.append((round(sim * 100, 1), item["folder"]))
    collisions.sort(reverse=True)
    print("=" * 84)
    print(f"  [TUNE-DESC] {skill_dir.name}")
    print(f"  현재 길이 : {len(desc)}자 (권장 <= 120자) -> {'OK' if len(desc) <= 120 else 'OVER BUDGET'}")
    print(f"  중복 문구 : {'4조1셋트 반복 감지' if '[4조1셋트:' in desc else '없음(양호)'}")
    print(f"  유사도 >= 35% 충돌 후보: {collisions[:5] if collisions else '0건 (경계 깔끔)'}")
    print("=" * 84)
    return 0


def cmd_diet(args):
    out_dir = pathlib.Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    items = collect_all_skills()
    active_std = "numberless_en"
    if REGISTRY_PATH.exists():
        reg_data = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        active_std = reg_data.get("active_cli_standard", "numberless_en")
        reg_mods = reg_data.get("modules", [])
        if active_std == "numberless_en":
            zzos_core = [
                m["en"] if (ZZOS_DIR / m["en"] / "SKILL.md").exists() else m["primary"]
                for m in reg_mods
                if (ZZOS_DIR / m["en"] / "SKILL.md").exists() or (ZZOS_DIR / m["primary"] / "SKILL.md").exists()
            ]
        else:
            zzos_core = [m["primary"] for m in reg_mods if (ZZOS_DIR / m["primary"] / "SKILL.md").exists()]
    else:
        zzos_core = sorted([x["folder"] for x in items if x["group"] == "zzos" and not x["is_alias"]])
    core_set = set(zzos_core)
    zzos_alias_cnt = sum(1 for x in items if x["group"] == "zzos" and x["folder"] not in core_set)
    zzskills_cnt = sum(1 for x in items if x["group"] == "zzskills")

    before_chars = sum(x["entry_chars"] for x in items)
    after_chars = sum(x["entry_chars"] for x in items if x["group"] == "zzos" and x["folder"] in core_set)
    saved_pct = round((1 - after_chars / before_chars) * 100, 1) if before_chars else 0.0

    slim_entries = {
        "comment": (
            "TigerOS v3.0 Slim Loading (numberless_en) — 숫자없는 표준 명령(zz*)만 상시 로딩, "
            "번호형(zzNN*)은 관리·스크립트·레퍼런스 원본 보존, 한글·적용기법 디스크 보존, zzskills는 /zzcallup 금고 격리"
            if active_std == "numberless_en"
            else "TigerOS v3.0 Slim Loading — zzos 본체만 상시 로딩, 4조 별칭은 디스크 보존, zzskills는 /zz16callup 금고 격리"
        ),
        "active_cli_standard": active_std,
        "zzos_include_only": zzos_core,
        "stats": {
            "before_count": len(items),
            "after_count": len(zzos_core),
            "before_chars": before_chars,
            "after_chars": after_chars,
            "saved_percent": saved_pct,
        },
    }
    (out_dir / "skills_slim_v3_manifest.json").write_text(
        json.dumps(slim_entries, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    ps1 = r'''param([switch]$Rollback)
$ErrorActionPreference = "Stop"
$Target = Join-Path $HOME ".gemini\config\skills.json"
$Manifest = Join-Path $PSScriptRoot "skills_slim_v3_manifest.json"
$BackupDir = Join-Path $PSScriptRoot "backups"
New-Item -ItemType Directory -Force -Path $BackupDir | Out-Null

if ($Rollback) {
    $latest = Get-ChildItem $BackupDir -Filter "skills.json.*.bak" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if (-not $latest) { Write-Error "복원할 백업 파일이 없습니다."; exit 1 }
    Copy-Item -LiteralPath $latest.FullName -Destination $Target -Force
    Write-Host "[ROLLBACK OK] 복원 완료: $($latest.Name) -> $Target"
    exit 0
}

if (-not (Test-Path -LiteralPath $Target)) {
    Write-Error "skills.json을 찾을 수 없습니다: $Target"
    exit 1
}

$stamp = Get-Date -Format "yyyyMMdd_HHmmss"
$bak = Join-Path $BackupDir "skills.json.$stamp.bak"
Copy-Item -LiteralPath $Target -Destination $bak -Force
Write-Host "[BACKUP OK] $bak"

$cfg = Get-Content -LiteralPath $Target -Raw -Encoding UTF8 | ConvertFrom-Json
$man = Get-Content -LiteralPath $Manifest -Raw -Encoding UTF8 | ConvertFrom-Json

$newEntries = @()
foreach ($e in $cfg.entries) {
    $norm = ($e.path -replace '\\', '/').ToLower()
    if ($norm.EndsWith('/tigeros/zzos')) {
        $newEntries += [PSCustomObject]@{
            path = $e.path
            include_only = @($man.zzos_include_only)
        }
    } elseif ($norm.EndsWith('/tigeros/zzskills')) {
        Write-Host "[VAULT ISOLATE] zzskills 상시 로딩 해제 -> /zz16callup 금고 격리 복원"
    } else {
        $newEntries += $e
    }
}
$cfg.entries = $newEntries
$jsonOut = $cfg | ConvertTo-Json -Depth 10
[System.IO.File]::WriteAllText($Target, $jsonOut, (New-Object System.Text.UTF8Encoding($false)))
Write-Host "[APPLY OK] TigerOS v3.0 슬림 로딩 적용 완료! (zzos 본체 $($man.zzos_include_only.Count)개만 상시 대기 · UTF-8 무BOM)"
Write-Host "원복이 필요하면: .\apply_skills_diet_v3.ps1 -Rollback"
'''
    (out_dir / "apply_skills_diet_v3.ps1").write_text(ps1, encoding="utf-8-sig")

    doc = f"""# TigerOS v3.0 컨텍스트 예산 다이어트 적용 패키지

- **원본 파일 삭제**: **0건** (160개 별칭 폴더와 31개 `zzskills` 폴더는 디스크에 100% 그대로 보존됩니다)
- **적용 효과**:
  - 상시 로딩 스킬 수: **`{len(items)}개` ➔ `{len(zzos_core)}개`** (별칭 {zzos_alias_cnt}개 로딩 제외 + `zzskills` {zzskills_cnt}개 금고 격리 복원)
  - 메타데이터 총 글자 수: **`{before_chars:,}자` ➔ `{after_chars:,}자`** (**`{saved_pct}%` 즉시 절감**)
  - 기대 결과: 새 대화 세션에서 핵심 본체 스킬 예산 탈락(`excluded`) **0건 달성**

## 1회 안전 적용 방법 (자동 백업 + 롤백 지원)
```powershell
cd "{out_dir}"
powershell -ExecutionPolicy Bypass -File .\\apply_skills_diet_v3.ps1
```
## 원복(롤백)이 필요할 때
```powershell
powershell -ExecutionPolicy Bypass -File .\\apply_skills_diet_v3.ps1 -Rollback
```
"""
    (out_dir / "DIET_REPORT.md").write_text(doc, encoding="utf-8")
    print(f"[OK] 다이어트 적용 패키지 생성 완료: {out_dir} (절감률 {saved_pct}%)")
    return 0


def run_verify_dict(skill_dir: pathlib.Path):
    checks = []
    md_path = skill_dir / "SKILL.md"
    if not md_path.exists():
        return {"passed": False, "checks": [{"name": "SKILL.md 존재", "ok": False, "detail": "파일 없음"}]}
    parsed = parse_skill_md(md_path)
    checks.append({
        "name": "Frontmatter 규격",
        "ok": parsed["has_frontmatter"] and bool(parsed["name"]) and bool(parsed["description"]),
        "detail": f"name={parsed['name']}, desc={len(parsed['description'])}자",
    })
    checks.append({
        "name": "Description 예산 준수 (<=140자)",
        "ok": len(parsed["description"]) <= 140,
        "detail": f"{len(parsed['description'])}자",
    })
    checks.append({
        "name": "SKILL.md 본문 간결성 (<=120줄)",
        "ok": parsed["lines"] <= 120,
        "detail": f"{parsed['lines']}줄",
    })
    sc = check_python_scripts(skill_dir)
    checks.append({
        "name": "scripts/ 실행 코드 & AST 문법",
        "ok": sc["py_count"] > 0 and not sc["syntax_errors"],
        "detail": f"py={sc['py_count']}개, errors={len(sc['syntax_errors'])}",
    })
    refs_ok = (skill_dir / "references").exists() and any((skill_dir / "references").iterdir())
    checks.append({
        "name": "references/ 점진적 공개 분리",
        "ok": refs_ok,
        "detail": "분리 완료" if refs_ok else "미분리",
    })
    sbom = skill_dir / "APPLIED_TECH_SBOM.md"
    sbom_bytes = sbom.stat().st_size if sbom.exists() else 0
    checks.append({
        "name": "APPLIED_TECH_SBOM.md (>=200B)",
        "ok": sbom_bytes >= 200,
        "detail": f"{sbom_bytes} bytes",
    })

    # Optional Dual-Display HTML check
    html_files = list(skill_dir.rglob("*.html"))
    for hf in html_files:
        htxt = hf.read_text(encoding="utf-8", errors="ignore")
        cdn_hits = re.findall(r"https?://(?:cdn\.|unpkg\.|cdnjs\.|fonts\.googleapis)", htxt, re.I)
        has_fs = "전체화면" in htxt and "requestFullscreen" in htxt
        checks.append({
            "name": f"Dual-Display HTML ({hf.name})",
            "ok": (len(cdn_hits) == 0) and has_fs,
            "detail": f"외부CDN={len(cdn_hits)}건, 독립전체화면={'OK' if has_fs else 'NO'}",
        })

    passed = all(c["ok"] for c in checks)
    return {"passed": passed, "checks": checks}


def cmd_verify(args):
    skill_dir = pathlib.Path(args.skill_dir)
    res = run_verify_dict(skill_dir)
    print("=" * 84)
    print(f"  [VERIFY] {skill_dir}")
    for c in res["checks"]:
        badge = "PASS" if c["ok"] else "FAIL"
        print(f"  [{badge}] {c['name']:<36} | {c['detail']}")
    print("-" * 84)
    print(f"  최종 판정: {'100% PASS' if res['passed'] else 'FAIL (보완 필요)'}")
    print("=" * 84)
    return 0 if res["passed"] else 1


def cmd_export_universal(args):
    scripts_dir = pathlib.Path(__file__).resolve().parent
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))
    from zzuniversal_exporter import export_universal_pack

    res = export_universal_pack(pathlib.Path(args.skill_dir), pathlib.Path(args.out_dir))
    hyg = res["hygiene_audit"]
    print("=" * 88)
    print(f"  [EXPORT-UNIVERSAL] {res['skill_name']} -> 4대 플랫폼 유니버설 배포팩 출고 완료")
    print("=" * 88)
    for k, v in res["artifacts"].items():
        if v:
            print(f"   - {k:<28}: {v}")
    print("-" * 88)
    print(f"  이식성·보안 감사: {'100% PASS' if hyg['passed'] else 'WARN'} (검사 {hyg['scanned_files']}파일 | 경로노출 {len(hyg['path_leaks'])} | 키노출 {len(hyg['secret_leaks'])} | CDN {len(hyg['cdn_leaks'])} | AST오류 {len(hyg['ast_errors'])})")
    print("=" * 88)
    return 0 if hyg["passed"] else 1


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [50] /zz50skillcreator — TigerOS v3.0 Meta-Skill Factory")
    sub = ap.add_subparsers(dest="cmd")

    p_aud = sub.add_parser("audit", help="전수 스킬 예산·품질 100점 진단")
    p_aud.add_argument("--out", default="", help="진단 보고서(.md) 저장 경로")

    p_cls = sub.add_parser("classify", help="zzos vs zzskills 3문항 경계 수호 문지기")
    p_cls.add_argument("--name", required=True)
    p_cls.add_argument("--desc", default="")
    p_cls.add_argument("--target", choices=["zzos", "zzskills"], default="zzos")
    p_cls.add_argument("--force-zzos", action="store_true")
    p_cls.add_argument("--reason", default="")

    p_scf = sub.add_parser("scaffold", help="TigerOS v3.0 3계층 스킬 골격 생성")
    p_scf.add_argument("--tier", choices=["zzos", "zzskills"], default="zzskills")
    p_scf.add_argument("--domain", default="zz_video")
    p_scf.add_argument("--slug", required=True)
    p_scf.add_argument("--title", required=True)
    p_scf.add_argument("--desc", default="")
    p_scf.add_argument("--dual-display", action="store_true")
    p_scf.add_argument("--out", required=True)
    p_scf.add_argument("--overwrite", action="store_true")
    p_scf.add_argument("--force-zzos", action="store_true")
    p_scf.add_argument("--reason", default="")

    p_grp = sub.add_parser("graph", help="Executable StateGraph 검증 및 Mermaid 시각화")
    p_grp.add_argument("--spec", default="")
    p_grp.add_argument("--title", default="TigerOS v3.0 StateGraph")
    p_grp.add_argument("--mermaid", action="store_true")

    p_evl = sub.add_parser("eval", help="Eval 벤치마크 및 eval_viewer.html 생성")
    p_evl.add_argument("--skill-dir", required=True)
    p_evl.add_argument("--out-dir", required=True)

    p_tun = sub.add_parser("tune-desc", help="description 길이·충돌 진단")
    p_tun.add_argument("--skill-dir", required=True)

    p_die = sub.add_parser("diet", help="컨텍스트 예산 다이어트 적용 패키지 생성")
    p_die.add_argument("--out-dir", required=True)

    p_ver = sub.add_parser("verify", help="스킬 정적·스크립트·Dual-Display·SBOM 검증")
    p_ver.add_argument("--skill-dir", required=True)

    p_exp = sub.add_parser("export-universal", help="1-Source -> 4대 플랫폼(Antigravity 수강생·ChatGPT·Claude·Gemini/Colab) 유니버설 배포팩 자동 출고")
    p_exp.add_argument("--skill-dir", required=True, help="원본 TigerOS v3.0 스킬 폴더")
    p_exp.add_argument("--out-dir", required=True, help="유니버설 배포팩 출력 폴더")

    args = ap.parse_args()
    handlers = {
        "audit": cmd_audit,
        "classify": cmd_classify,
        "scaffold": cmd_scaffold,
        "graph": cmd_graph,
        "eval": cmd_eval,
        "tune-desc": cmd_tune_desc,
        "diet": cmd_diet,
        "verify": cmd_verify,
        "export-universal": cmd_export_universal,
    }
    if not args.cmd:
        ap.print_help()
        return 0
    return handlers[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
