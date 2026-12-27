#!/usr/bin/env python3
r"""
ZZ-OS [33] /zz33osli (= /zzosli · /zzos목록 · /zzos목록_적용기법)
/zzos 등록 스킬 4조 1셋트 일람 & #==/zzNN · skills.json 140/140 활성 엄격 감사 엔진 (v2.2)
Pure Python 3 stdlib only.
"""
import argparse
import json
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ZZOS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos"
SKILLS_JSON = pathlib.Path.home() / ".gemini" / "config" / "skills.json"
REG_4SET = ZZOS_DIR / "zzos_4set_registry.json"


def parse_skill_md(md_path: pathlib.Path):
    text = md_path.read_text(encoding="utf-8", errors="ignore")
    name = md_path.parent.name
    desc = ""
    fm = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if fm:
        body = fm.group(1)
        m_name = re.search(r"^name:\s*(.+)$", body, re.M)
        if m_name:
            name = m_name.group(1).strip().strip('"').strip("'")
        m_desc = re.search(r"^description:\s*(.+)$", body, re.M)
        if m_desc:
            desc = m_desc.group(1).strip().strip('"').strip("'")
    return name, desc


def load_registered_zzos():
    if not SKILLS_JSON.exists():
        return []
    data = json.loads(SKILLS_JSON.read_text(encoding="utf-8"))
    for entry in data.get("entries", []):
        p = str(entry.get("path", "")).replace("\\", "/").lower()
        if p.endswith("/tigeros/zzos"):
            inc = entry.get("include_only")
            return list(inc) if isinstance(inc, list) else []
    return []


def load_4set_registry():
    if not REG_4SET.exists():
        return {"active_cli_standard": "numberless_en", "modules": []}
    return json.loads(REG_4SET.read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [33] /zzosli (/zz33osli) — /zzos 숫자없는 표준 일람 & 4조1셋트 감사")
    ap.add_argument("--filter", "-f", default="", help="키워드 필터")
    ap.add_argument("--all", "-a", action="store_true", help="skills.json 활성 전체 명령어 개별 표시")
    args = ap.parse_args()

    reg_list = load_registered_zzos()
    reg_set = set(reg_list)
    reg_data = load_4set_registry()
    active_std = reg_data.get("active_cli_standard", "numberless_en")
    modules = reg_data.get("modules", [])
    q = args.filter.strip().lower()

    if args.all:
        rows = []
        for idx, folder in enumerate(reg_list, 1):
            md = ZZOS_DIR / folder / "SKILL.md"
            name, desc = parse_skill_md(md) if md.exists() else (folder, "[MISSING]")
            if q and q not in f"{folder} {name} {desc}".lower():
                continue
            rows.append((idx, folder, name, desc))
        print("=" * 104)
        print(f"  [/zzosli --all] skills.json 활성 전체 명령어 — {len(rows)} / {len(reg_list)}개 (표준: {active_std})")
        print("=" * 104)
        for idx, folder, name, desc in rows:
            print(f"  {idx:03d}. /{name:<26} ({folder})")
        print("=" * 104)
        return

    complete_4set_disk = 0
    active_std_cnt = 0
    num_mismatches = 0
    sota_expected = 0
    sota_compliant = 0
    rows = []

    for idx, m in enumerate(modules, 1):
        mod_no = int(str(m.get("no", idx)).lstrip("0") or idx)
        pri, en, ko, tech = m["primary"], m["en"], m["ko"], m["tech"]
        if not pri.startswith(f"zz{mod_no:02d}"):
            num_mismatches += 1
        parts_disk = sum(1 for fn in [pri, en, ko, tech] if (ZZOS_DIR / fn / "SKILL.md").exists())
        std_cmd = en if active_std == "numberless_en" else pri
        std_active = std_cmd in reg_set
        if std_active:
            active_std_cnt += 1
        sbom_path = ZZOS_DIR / m["sbom"]
        sbom_ok = sbom_path.exists() and sbom_path.stat().st_size >= 200
        pri_md_path = ZZOS_DIR / pri / "SKILL.md"
        en_md_path = ZZOS_DIR / en / "SKILL.md"
        pri_text = pri_md_path.read_text(encoding="utf-8", errors="ignore").lower() if pri_md_path.exists() else ""
        shield_req = m.get("sota_shield", True)
        shield_ok = True
        if shield_req:
            sota_expected += 1
            shield_ok = sbom_ok and ("zzsota" in pri_text or "zz36sota" in pri_text) and ("zzopensource" in pri_text or "zz19opensource" in pri_text)
            if shield_ok:
                sota_compliant += 1
        if parts_disk == 4 and sbom_ok:
            complete_4set_disk += 1
        desc_path = en_md_path if (active_std == "numberless_en" and en_md_path.exists()) else pri_md_path
        _, desc = parse_skill_md(desc_path)
        if active_std == "numberless_en":
            four_str = f"/{en}  (관리 #{mod_no:02d} /{pri} · /{ko} · /{tech})"
        else:
            four_str = f"/{pri} · /{en} · /{ko} · /{tech}"
        state = "ON " if std_active else "OFF"
        if parts_disk == 4 and sbom_ok:
            badge = "STD+SOTA" if (shield_req and shield_ok) else ("STD+RO" if not shield_req else "WARN:NO-SOTA")
        else:
            badge = f"DISK{parts_disk}/4"
        if q and q not in f"{mod_no:02d} {four_str} {desc}".lower():
            continue
        rows.append((mod_no, state, badge, four_str, desc))

    total_m = len(modules)
    std_label = "숫자없는 영문 표준(zz*)" if active_std == "numberless_en" else "번호형(zzNN*)"
    print("=" * 116)
    title = (
        f"  [/zzosli] /zzos {std_label} 일람 — {len(rows)}모듈 "
        f"(활성표준: {active_std_cnt}/{total_m} | 디스크4조: {complete_4set_disk}/{total_m} | "
        f"번호일치: {total_m - num_mismatches}/{total_m} | SOTA+OSS: {sota_compliant}/{sota_expected} | skills.json: {len(reg_list)}개)"
    )
    if q:
        title += f" | 필터: '{args.filter}'"
    print(title)
    print(f"  경로: {ZZOS_DIR}")
    print("=" * 116)
    for idx, state, badge, four_str, desc in rows:
        short_desc = desc.split(" [4조1셋트:")[0]
        if len(short_desc) > 96:
            short_desc = short_desc[:93] + "..."
        print(f"  {idx:02d}. [{state}|{badge:<8}] {four_str}")
        print(f"                  {short_desc}")
    print("=" * 116)


if __name__ == "__main__":
    main()
