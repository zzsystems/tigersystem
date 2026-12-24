#!/usr/bin/env python3
r"""
/zzskillsli — %USERPROFILE%\tigersystem\tigeros\zzskills 등록 영구 스킬 전체 리스트업 엔진 (v1.0)
Pure Python 3 stdlib only.
"""
import argparse
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ZZSKILLS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzskills"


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
    if not desc:
        for line in text.splitlines():
            if line.startswith("# "):
                desc = line[2:].strip()
                break
    return name, desc


def sort_key(folder_name: str):
    m = re.search(r"\[(\d+)\]", folder_name)
    return (int(m.group(1)) if m else 99999, folder_name.lower())


def main():
    ap = argparse.ArgumentParser(description="/zzskillsli — /zzskills 등록 영구 스킬 리스트업")
    ap.add_argument("--filter", "-f", default="", help="키워드 필터")
    args = ap.parse_args()

    if not ZZSKILLS_DIR.exists():
        print(f"[ERROR] 경로를 찾을 수 없습니다: {ZZSKILLS_DIR}")
        sys.exit(1)

    q = args.filter.strip().lower()
    rows = []

    for sub in sorted(ZZSKILLS_DIR.iterdir(), key=lambda p: sort_key(p.name)):
        if not sub.is_dir():
            continue
        md = sub / "SKILL.md"
        if not md.exists():
            continue
        name, desc = parse_skill_md(md)
        m_id = re.search(r"\[(\d+)\]", sub.name)
        vid = f"[{m_id.group(1)}]" if m_id else "[----]"
        if q and q not in f"{vid} {sub.name} {name} {desc}".lower():
            continue
        rows.append((vid, sub.name, name, desc))

    print("=" * 100)
    title = f"  [/zzskillsli] /zzskills 영구 스킬 금고 일람 — 총 {len(rows)}개"
    if q:
        title += f" | 필터: '{args.filter}'"
    print(title)
    print(f"  경로: {ZZSKILLS_DIR}")
    print("=" * 100)
    for idx, (vid, folder, name, desc) in enumerate(rows, 1):
        short_desc = desc if len(desc) <= 95 else desc[:92] + "..."
        print(f"  {idx:02d}. {vid} /{name}")
        print(f"          폴더: {folder}")
        print(f"          설명: {short_desc}")
    print("=" * 100)


if __name__ == "__main__":
    main()
