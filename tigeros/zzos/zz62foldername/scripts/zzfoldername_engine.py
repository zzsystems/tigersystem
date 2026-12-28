#!/usr/bin/env python3
"""
ZZ-OS [62] /zz62foldername (= /zzfoldername · /zz폴더명 · /zz폴더명_적용기법)
10일차 x 10서브폴더(01~10) 번호 보존 + 사용자 폴더명 자동 변환(번호_폴더명) 자립 엔진 (v1.0)
Pure Python 3 stdlib only · $0 · Clean-Room.
"""
import argparse
import datetime
import json
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

INVALID_CHARS = re.compile(r'[\\/:*?"<>|]+')
PREFIX_RE = re.compile(r"^(\d{2})([_\-\s].*)?$")


def sanitize_folder_label(raw: str, max_len: int = 40) -> str:
    s = str(raw or "").strip()
    # Strip accidental leading number prefix if user typed "01_주제"
    s = re.sub(r"^\d{2}[_\-\s]+", "", s)
    s = INVALID_CHARS.sub("", s)
    s = re.sub(r"\s+", "_", s)
    s = re.sub(r"_+", "_", s).strip("._- ")
    if not s:
        s = "실습"
    return s[:max_len]


def format_numbered_name(num: int, raw_label: str) -> str:
    if num < 1 or num > 99:
        raise ValueError(f"서브폴더 번호는 1~99 사이여야 합니다: {num}")
    return f"{num:02d}_{sanitize_folder_label(raw_label)}"


def find_numbered_dir(parent: pathlib.Path, num: int):
    prefix = f"{num:02d}"
    for child in sorted(parent.iterdir()):
        if child.is_dir():
            m = PREFIX_RE.match(child.name)
            if m and m.group(1) == prefix:
                return child
    return None


def rename_single(parent: pathlib.Path, num: int, raw_label: str, dry_run: bool = False):
    if not parent.exists() or not parent.is_dir():
        raise FileNotFoundError(f"대상 일차 폴더를 찾을 수 없습니다: {parent}")
    target_old = find_numbered_dir(parent, num)
    if target_old is None:
        raise FileNotFoundError(f"{parent} 내부에 {num:02d}번 서브폴더가 없습니다.")
    new_name = format_numbered_name(num, raw_label)
    target_new = parent / new_name
    if target_old.name == new_name:
        return {"num": f"{num:02d}", "old": target_old.name, "new": new_name, "status": "UNCHANGED"}
    if target_new.exists():
        raise FileExistsError(f"대상 폴더명이 이미 존재합니다: {target_new}")
    if not dry_run:
        target_old.rename(target_new)
        # Keep BASECAMP_READY.md synchronized if present
        bc = target_new / "BASECAMP_READY.md"
        if bc.exists():
            txt = bc.read_text(encoding="utf-8", errors="ignore")
            updated = txt.replace(f"/ {target_old.name}", f"/ {new_name}")
            bc.write_text(updated, encoding="utf-8")
        # Append rename log
        log_path = parent / ".zzfoldername_history.json"
        hist = json.loads(log_path.read_text(encoding="utf-8")) if log_path.exists() else []
        hist.append({
            "ts": datetime.datetime.now().isoformat(timespec="seconds"),
            "num": f"{num:02d}",
            "old": target_old.name,
            "new": new_name,
        })
        log_path.write_text(json.dumps(hist, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"num": f"{num:02d}", "old": target_old.name, "new": new_name, "status": "DRY_RUN" if dry_run else "RENAMED"}


def cmd_rename(args):
    res = rename_single(pathlib.Path(args.dir), int(args.num), args.name, dry_run=args.dry_run)
    print(f"[/zzfoldername] {res['old']}  -->  {res['new']}  ({res['status']})")


def cmd_batch(args):
    parent = pathlib.Path(args.dir)
    pairs = [p.strip() for p in args.map.split("|") if "=" in p]
    if not pairs:
        print("[ERROR] --map 형식 오류. 예: \"01=주제선언|02=딥리서치\"")
        sys.exit(1)
    for pair in pairs:
        k, v = pair.split("=", 1)
        res = rename_single(parent, int(k.strip()), v.strip(), dry_run=args.dry_run)
        print(f"  [{res['num']}] {res['old']}  -->  {res['new']}  ({res['status']})")


def cmd_reset(args):
    parent = pathlib.Path(args.dir)
    for num in range(1, 11):
        if find_numbered_dir(parent, num):
            res = rename_single(parent, num, args.default_label, dry_run=args.dry_run)
            print(f"  [{res['num']}] {res['old']}  -->  {res['new']}  ({res['status']})")


def cmd_list(args):
    root = pathlib.Path(args.dir)
    print(f"=== [/zzfoldername LIST] {root} ===")
    found = 0
    for child in sorted(root.iterdir()):
        if not child.is_dir():
            continue
        if PREFIX_RE.match(child.name):
            print(f"  - {child.name}")
            found += 1
        else:
            subs = [s.name for s in sorted(child.iterdir()) if s.is_dir() and PREFIX_RE.match(s.name)]
            if subs:
                print(f"  [{child.name}] ({len(subs)}개 서브폴더)")
                for s in subs:
                    print(f"      • {s}")
                found += len(subs)
    print(f"=== 총 {found}개 번호 서브폴더 확인 ===")


def cmd_verify(_args):
    assert format_numbered_name(1, "발달장애 기초자료") == "01_발달장애_기초자료"
    assert format_numbered_name(3, "03_프롬프트/설계:*?") == "03_프롬프트설계"
    assert format_numbered_name(10, "   ") == "10_실습"
    zzos = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos"
    for fn in ["zz62foldername", "zzfoldername", "zz폴더명", "zz폴더명_적용기법"]:
        assert (zzos / fn / "SKILL.md").exists(), f"Missing {fn}/SKILL.md"
    assert (zzos / "zz62foldername" / "APPLIED_TECH_SBOM.md").exists()
    print("[/zz62foldername VERIFY] 100% PASS (format rules + 4-set disk + SBOM OK)")


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [62] /zzfoldername — 번호+폴더명 자동변환 엔진")
    sub = ap.add_subparsers(dest="cmd")

    p_ren = sub.add_parser("rename", help="단일 번호 서브폴더명 자동 변환")
    p_ren.add_argument("--dir", required=True)
    p_ren.add_argument("--num", required=True, type=int)
    p_ren.add_argument("--name", required=True)
    p_ren.add_argument("--dry-run", action="store_true")
    p_ren.set_defaults(func=cmd_rename)

    p_bat = sub.add_parser("batch", help="여러 번호 서브폴더 일괄 변환")
    p_bat.add_argument("--dir", required=True)
    p_bat.add_argument("--map", required=True, help='예: "01=주제선언|02=딥리서치"')
    p_bat.add_argument("--dry-run", action="store_true")
    p_bat.set_defaults(func=cmd_batch)

    p_rst = sub.add_parser("reset", help="01~10 서브폴더를 기본명으로 복원")
    p_rst.add_argument("--dir", required=True)
    p_rst.add_argument("--default-label", default="실습")
    p_rst.add_argument("--dry-run", action="store_true")
    p_rst.set_defaults(func=cmd_reset)

    p_lst = sub.add_parser("list", help="번호 서브폴더 일람 조회")
    p_lst.add_argument("--dir", required=True)
    p_lst.set_defaults(func=cmd_list)

    p_ver = sub.add_parser("verify", help="모듈 자가 무결성 검증")
    p_ver.set_defaults(func=cmd_verify)

    args = ap.parse_args()
    if not args.cmd:
        ap.print_help()
        return
    args.func(args)


if __name__ == "__main__":
    main()
