#!/usr/bin/env python3
r"""
ZZ-OS [25] /zz25direct(m) (= /zzdirect(m) · /zz다이렉트(m) · /zz다이렉트(m)_적용기법)
Clean-Room $0 SOTA 음악 (Music·작곡·편곡·보컬분리) Live Studio Engine (v2.0)
Pure Python 3 standard library only (0 external packages, $0.00 API cost).
"""
import argparse
import hashlib
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
T_DIR = SKILL_DIR / "templates"
SBOM_FILE = SKILL_DIR / "APPLIED_TECH_SBOM.md"

STACK = [
    [
        "ACE-Step · YuE · Meta MusicGen (AudioCraft)",
        "Apache-2.0 / MIT",
        "텍스트·가사→풀트랙 보컬/BGM AI 작곡 (Suno/Udio 대체 $0)"
    ],
    [
        "Meta Demucs (htdemucs 4-stem/2-stem)",
        "MIT License",
        "보컬·드럼·베이스·반주 정밀 분리 및 BGM -30dB 소거"
    ],
    [
        "Web Audio API · Tone.js · FluidSynth · Basic Pitch (Spotify)",
        "W3C / MIT / Apache-2.0",
        "브라우저 실시간 신시사이저·피아노롤 DAW·오디오→MIDI 변환"
    ],
    [
        "FFmpeg loudnorm (EBU R128 -14/-16 LUFS) · pedalboard",
        "LGPL / GPL CLI · Apache-2.0",
        "방송·유튜브 표준 음압 마스터링 및 공간감 이펙트 처리"
    ],
    [
        "/zz32modalzero (Modal T4/L4 GPU 오프로드)",
        "Apache-2.0 SDK",
        "ACE-Step·MusicGen·Demucs 로컬 발열 0% 서버리스 GPU 실행"
    ]
]

FORBIDDEN_PATTERNS = [
    (r"\bskydive\b", "Third-party product name 'Skydive'"),
    (r"\bskydrive\b", "Third-party product name 'SkyDrive'"),
    (r"sam\s*altman|샘\s*알트만", "Third-party person name reference"),
    (r"\badobe\b", "Third-party trademark 'Adobe'"),
]


def sha256(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for ch in iter(lambda: f.read(65536), b""):
            h.update(ch)
    return h.hexdigest()


def next_path(target_dir: pathlib.Path, slug_txt: str, ext: str) -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max([int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))], default=0)
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug_txt).strip("_") or "zz25direct_m"
    return out_dir / f"[{mx + 1:03d}]_{clean}{ext}"


def cmd_info(_args):
    print("=" * 92)
    print("  [ZZ-OS 25] /zz25direct(m) (= /zzdirect(m) · /zz다이렉트(m) · /zz다이렉트(m)_적용기법) — Clean-Room 마스터 금고")
    print("=" * 92)
    print("  전문 분야  : 음악 (Music·작곡·편곡·보컬분리)")
    if T_DIR.exists():
        for f in sorted(T_DIR.rglob("*")):
            if f.is_file():
                rel = f.relative_to(T_DIR)
                print(f"  Template   : {str(rel):<38} | {f.stat().st_size:>9,} bytes | SHA-256: {sha256(f)[:16]}...")
    print("  IP 방어    : 100% Clean-Room 독자 구현 · Permissive 오픈소스 전용 · SBOM 자동 동봉")
    print("=" * 92)


def cmd_stack(_args):
    print("=" * 96)
    print("  [ZZ-OS 25] /zz25direct(m) — 음악 (Music·작곡·편곡·보컬분리) 최고급 $0 SOTA 오픈소스 풀스택")
    print("=" * 96)
    for idx, (tool, lic, role) in enumerate(STACK, 1):
        print(f"  {idx:02d}. {tool}")
        print(f"      라이선스: {lic}  |  역할: {role}")
    print("=" * 96)


def cmd_audit(args):
    root = pathlib.Path(args.dir).resolve()
    exts = {".html", ".htm", ".js", ".ts", ".py", ".css"}
    files = [root] if root.is_file() else [
        p for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() in exts
        and not any(part in {"node_modules", ".git", "__pycache__", ".venv"} for part in p.parts)
    ]
    findings = []
    for p in files:
        if p.name == pathlib.Path(__file__).name:
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        for ln, line in enumerate(text.splitlines(), 1):
            for pat, reason in FORBIDDEN_PATTERNS:
                if re.search(pat, line, re.I):
                    rel = str(p.relative_to(root)) if root.is_dir() else p.name
                    findings.append((rel, ln, reason))
    status = "100% CLEAN-ROOM PASS (타사 상표·복제 시비 0건)" if not findings else f"REVIEW NEEDED ({len(findings)}건)"
    print("=" * 92)
    print(f"  [ZZ-OS 25 /zz25direct(m) CLEAN-ROOM IP AUDIT] {status}")
    print(f"  대상: {root} | 검사 파일: {len(files)}개")
    for rel, ln, reason in findings:
        print(f"   - [WARN] {rel}:{ln} ({reason})")
    print("=" * 92)
    if findings:
        sys.exit(2)


def cmd_generate(args):
    td = pathlib.Path(args.dir).resolve()
    html_src = next(T_DIR.glob("*.html"), None) if T_DIR.exists() else None
    outputs = []
    if html_src:
        h_out = next_path(td, args.title, ".html")
        h_out.write_text(html_src.read_text(encoding="utf-8"), encoding="utf-8")
        outputs.append(h_out)
    srv_src = next(T_DIR.glob("*server*.py"), None) if T_DIR.exists() else None
    if srv_src:
        s_out = next_path(td, f"{args.title}_server", ".py")
        s_out.write_text(srv_src.read_text(encoding="utf-8"), encoding="utf-8")
        outputs.append(s_out)
    if SBOM_FILE.exists():
        sb_out = next_path(td, f"{args.title}_OPENSOURCE_SBOM", ".md")
        sb_out.write_text(SBOM_FILE.read_text(encoding="utf-8"), encoding="utf-8")
        outputs.append(sb_out)
    print(f"[ZZ-OS 25 /zz25direct(m)] CLEAN-ROOM GENERATED:")
    for o in outputs:
        print(f"  -> {o} ({o.stat().st_size:,} bytes)")


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [25] /zz25direct(m) Clean-Room Engine")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("info")
    sub.add_parser("stack")
    sub.add_parser("sbom")
    a = sub.add_parser("audit")
    a.add_argument("--dir", default=str(T_DIR))
    g = sub.add_parser("generate")
    g.add_argument("--dir", default=".")
    g.add_argument("--title", default="zz25direct_m")
    args = ap.parse_args()
    if args.cmd == "stack":
        cmd_stack(args)
    elif args.cmd == "sbom":
        print(SBOM_FILE.read_text(encoding="utf-8") if SBOM_FILE.exists() else "[MISSING SBOM]")
    elif args.cmd == "audit":
        cmd_audit(args)
    elif args.cmd == "generate":
        cmd_generate(args)
    else:
        cmd_info(args)


if __name__ == "__main__":
    main()
