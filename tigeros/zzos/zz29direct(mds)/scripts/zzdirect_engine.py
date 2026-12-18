#!/usr/bin/env python3
"""ZZ-OS [25] /zz25direct (= /zzdirect · /zz무한창작) Unified 5-Mode Creation Studio Engine."""
import argparse, hashlib, pathlib, re, shutil, sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
T_HTML = SKILL_DIR / "templates" / "zz25direct_unified_master.html"
T_SRV = SKILL_DIR / "templates" / "zz25direct_server_master.py"
T_MEDIA = SKILL_DIR / "templates" / "media"


def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


def next_path(out_dir: pathlib.Path, slug: str, ext: str) -> pathlib.Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max([int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))], default=0)
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz25direct"
    return out_dir / f"[{mx + 1:03d}]_{clean}{ext}"


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [25] /zz25direct Unified Engine")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("info")
    g = sub.add_parser("generate")
    g.add_argument("--dir", default=".")
    g.add_argument("--title", default="zz25direct_무한창작스튜디오")
    args = ap.parse_args()

    if args.cmd == "generate":
        td = pathlib.Path(args.dir).resolve()
        out_dir = td / "result"
        out_dir.mkdir(parents=True, exist_ok=True)
        h_out = next_path(out_dir, args.title, ".html")
        h_out.write_text(T_HTML.read_text(encoding="utf-8"), encoding="utf-8")
        s_out = next_path(out_dir, f"{args.title}_server", ".py")
        s_out.write_text(T_SRV.read_text(encoding="utf-8"), encoding="utf-8")
        if T_MEDIA.is_dir():
            dst_media = out_dir / "media"
            dst_media.mkdir(parents=True, exist_ok=True)
            for mf in T_MEDIA.iterdir():
                if mf.is_file():
                    shutil.copy2(mf, dst_media / mf.name)
        print(f"[ZZ-OS 25 /zz25direct] GENERATED IN result/: {h_out.name} | {s_out.name}")
    else:
        print("=" * 84)
        print("  [ZZ-OS 25] /zz25direct (= /zzdirect · /zz무한창작) — 최종통합 마스터 금고")
        print("=" * 84)
        for lbl, p in [("Unified HTML", T_HTML), ("Unified Srv ", T_SRV)]:
            print(f"  {lbl}: {p.name} | {p.stat().st_size:,} bytes | SHA-256: {sha256(p)[:16]}...")
        media_cnt = len(list(T_MEDIA.glob("*.jpg"))) if T_MEDIA.is_dir() else 0
        print(f"  Cinema Media: {media_cnt} photoreal/colored-pencil stills sealed")
        print("  5 Modes     : 이미지(실사·색연필·벡터) | 도형전개도 | 실사비디오 | 화이트보드(6종·🖍️ 색칠공부 포함) | Graph")
        print("  Cost        : $0.00 (100% /zzopensource · 모든 결과물 result/ 일원화)")
        print("=" * 84)


if __name__ == "__main__":
    main()
