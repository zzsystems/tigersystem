#!/usr/bin/env python3
"""ZZ-OS [30] /zz30brainstorming (= /zzbrainstorming · /zz브레인스토밍) Engine."""
import argparse, hashlib, pathlib, re, sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
T_HTML = SKILL_DIR / "templates" / "zz30brainstorming_master.html"


def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


def next_path(out_dir: pathlib.Path, slug: str, ext: str) -> pathlib.Path:
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max([int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))], default=0)
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz30brainstorming"
    return out_dir / f"[{mx + 1:03d}]_{clean}{ext}"


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [30] /zz30brainstorming Studio Engine")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("info")
    g = sub.add_parser("generate")
    g.add_argument("--dir", default=".")
    g.add_argument("--title", default="zz30brainstorming_스튜디오")
    args = ap.parse_args()

    if args.cmd == "generate":
        out_dir = pathlib.Path(args.dir).resolve() / "result"
        out = next_path(out_dir, args.title, ".html")
        out.write_text(T_HTML.read_text(encoding="utf-8"), encoding="utf-8")
        print(f"[ZZ-OS 30 /zz30brainstorming] GENERATED IN result/: {out.name}")
    else:
        print("=" * 84)
        print("  [ZZ-OS 30] /zz30brainstorming (= /zzbrainstorming · /zz브레인스토밍) — 마스터 금고")
        print("=" * 84)
        print(f"  Master HTML: {T_HTML.name} | {T_HTML.stat().st_size:,} bytes | SHA-256: {sha256(T_HTML)[:16]}...")
        print("  Frameworks : Sticky Notes | SCAMPER | 6 Thinking Hats | Crazy 8s | 2x2 Matrix")
        print("  Integrations: /zzcopy 캡처 입력 + /zz25direct 화이트보드 연동 + result/ 자동 저장 ($0)")
        print("=" * 84)


if __name__ == "__main__":
    main()
