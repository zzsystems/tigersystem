#!/usr/bin/env python3
r"""
ZZ-OS [22] /zz22hada (= /zzhada · /zz하다 · /zz하다_적용기법)
All-in-One Master Direct Orchestrator & Live Studio Engine (v3.0)
Unifies ALL 22~29 engines:
  22: /zz22hada (실시간 제어·음성개입·안전회수·어댑티브 작도)
  23: /zz23direct(d)      — 그리기 (이미지·벡터·스케치·레이어)
  24: /zz24direct(v)      — 비디오 (동영상·타임라인·립싱크·MP4)
  25: /zz25direct(m)      — 음악 (AI 작곡·DAW·Demucs·마스터링)
  26: /zz26direct(webapp) — 웹앱 (UI/UX·대시보드·로컬DB·무료배포)
  27: /zz27direct(t)      — 문서 (보고서·교안·HWPX·DOCX·Typst PDF)
  28: /zz28direct(ps)     — PPT 슬라이드 (네이티브 PPTX·300-DPI 차트·QA)
  29: /zz29direct(mds)    — 종합 마스터 스튜디오 (6대 분야 통합 + 무한창작 5대 모드)
Pure Python 3 standard library only ($0.00 API cost).
"""
import argparse
import hashlib
import pathlib
import re
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
ZZOS_DIR = SKILL_DIR.parent
T_DIR = SKILL_DIR / "templates"
SBOM_FILE = SKILL_DIR / "APPLIED_TECH_SBOM.md"

SUB_ENGINES = {
    "d": {
        "no": "23", "name": "zz23direct(d)", "ko": "그리기(이미지·벡터)",
        "script": ZZOS_DIR / "zz23direct(d)" / "scripts" / "zzdirect_d_engine.py",
        "keywords": ["그림", "그려", "이미지", "일러스트", "벡터", "svg", "스케치", "로고", "누끼", "psd", "시계", "캐릭터", "포스터", "draw", "image"],
    },
    "v": {
        "no": "24", "name": "zz24direct(v)", "ko": "비디오(동영상·시네마)",
        "script": ZZOS_DIR / "zz24direct(v)" / "scripts" / "zzdirect_v_engine.py",
        "keywords": ["비디오", "동영상", "영상", "쇼츠", "릴스", "립싱크", "타임라인", "mp4", "자막", "편집", "시네마", "video", "movie"],
    },
    "m": {
        "no": "25", "name": "zz25direct(m)", "ko": "음악(작곡·DAW·보컬분리)",
        "script": ZZOS_DIR / "zz25direct(m)" / "scripts" / "zzdirect_m_engine.py",
        "keywords": ["음악", "작곡", "노래", "bgm", "배경음악", "보컬", "분리", "demucs", "midi", "사운드", "오디오", "음원", "music", "song"],
    },
    "webapp": {
        "no": "26", "name": "zz26direct(webapp)", "ko": "웹앱(UI/UX·대시보드·배포)",
        "script": ZZOS_DIR / "zz26direct(webapp)" / "scripts" / "zzdirect_webapp_engine.py",
        "keywords": ["웹앱", "웹", "사이트", "홈페이지", "대시보드", "앱", "react", "vite", "vercel", "html", "랜딩", "폼", "webapp", "web", "app"],
    },
    "t": {
        "no": "27", "name": "zz27direct(t)", "ko": "문서(보고서·교안·HWPX·DOCX·PDF)",
        "script": ZZOS_DIR / "zz27direct(t)" / "scripts" / "zzdirect_t_engine.py",
        "keywords": ["문서", "보고서", "교안", "기획서", "제안서", "한글", "hwpx", "docx", "워드", "pdf", "typst", "매뉴얼", "논문", "text", "doc"],
    },
    "ps": {
        "no": "28", "name": "zz28direct(ps)", "ko": "PPT 슬라이드(덱·차트·교재)",
        "script": ZZOS_DIR / "zz28direct(ps)" / "scripts" / "zzdirect_ps_engine.py",
        "keywords": ["ppt", "pptx", "슬라이드", "발표자료", "교재", "피치덱", "프레젠테이션", "차트", "파워포인트", "slide", "deck"],
    },
    "mds": {
        "no": "29", "name": "zz29direct(mds)", "ko": "종합 마스터 스튜디오(6대 통합)",
        "script": ZZOS_DIR / "zz29direct(mds)" / "scripts" / "zzdirect_mds_engine.py",
        "keywords": ["종합", "통합", "올인원", "패키지", "전부", "한번에", "무한창작", "화이트보드", "전개도", "mds", "master", "all"],
    },
}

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


def next_path(target_dir: pathlib.Path, slug: str, ext: str) -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max([int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))], default=0)
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz22hada_studio"
    return out_dir / f"[{mx + 1:03d}]_{clean}{ext}"


def cmd_info(_args):
    print("=" * 98)
    print("  [ZZ-OS 22] /zz22hada (= /zzhada · /zz하다 · /zz하다_적용기법) — All-in-One 통합 마스터 금고 (v3.0)")
    print("=" * 98)
    print("  역할     : /zz하다 단일 명령으로 22~29 전 8개 모듈(작도·그림·비디오·음악·웹앱·문서·PPT·종합) 통합 지휘")
    print("  안전원칙 : 실시간 화면제어 · 음성/텍스트 중간개입 · 마우스 이동 즉시 제어회수 · 민감작업 확인 멈춤")
    print("-" * 98)
    print("  [내장 마스터 템플릿 (22)]")
    for f in sorted(T_DIR.glob("*")):
        if f.is_file():
            print(f"    • {f.name:<34} | {f.stat().st_size:>9,} B | SHA-256: {sha256(f)[:16]}...")
    print("  [직결 통합 7대 전문 Direct 엔진 (23~29)]")
    for k, info in SUB_ENGINES.items():
        ok = "READY" if info["script"].exists() else "MISSING"
        print(f"    • [{info['no']}] ({k:<6}) /{info['name']:<18} [{ok}] — {info['ko']}")
    print("=" * 98)


def cmd_route(args):
    task = args.task.strip()
    low = task.lower()
    hits = []
    for k, info in SUB_ENGINES.items():
        if k == "mds":
            continue
        score = sum(1 for kw in info["keywords"] if kw in low)
        if score > 0:
            hits.append((score, k, info))
    hits.sort(key=lambda x: x[0], reverse=True)

    print("=" * 96)
    print("  [ZZ-OS 22 /zz22hada (= /zz하다)] All-in-One 자동 분야 라우팅 판정")
    print("=" * 96)
    print(f"  사용자 요청 : {task}")
    if len(hits) >= 2:
        print(f"  판정 모드   : ★ 복합 멀티도메인 ({len(hits)}개 분야 동시) -> [29] /zz29direct(mds) 종합 오케스트레이션!")
        for idx, (_, k, info) in enumerate(hits, 1):
            print(f"    연동 #{idx} [{info['no']}] ({k:<6}) /{info['name']:<18} — {info['ko']}")
    elif len(hits) == 1:
        _, k, info = hits[0]
        print(f"  판정 모드   : 단일 전문 집중 -> [{info['no']}] /{info['name']} ({info['ko']})")
        print(f"  직결 명령   : zzhada_engine.py run --domain {k} --action generate --dir <대상폴더>")
    else:
        print("  판정 모드   : 범용 종합 -> [29] /zz29direct(mds) + [22] /zz22hada 멀티아트보드")
    print("  GPU/오픈소스: /zz19opensource ($0 SOTA) · /zz31nanobanana3 · /zz32modalzero (제로발열)")
    print("=" * 96)


def cmd_run(args):
    dom = args.domain.lower()
    targets = list(SUB_ENGINES.keys()) if dom == "all" else [dom]
    for k in targets:
        if k not in SUB_ENGINES:
            print(f"[ERROR] 알 수 없는 분야 '{k}'. 선택: {', '.join(SUB_ENGINES.keys())}, all")
            sys.exit(1)
        sc = SUB_ENGINES[k]["script"]
        cmd = [sys.executable, str(sc), args.action]
        if args.action == "generate":
            cmd += ["--dir", args.dir, "--title", args.title or f"zz22hada_{k}"]
        r = subprocess.run(cmd, text=True, encoding="utf-8", errors="replace")
        if r.returncode != 0:
            sys.exit(r.returncode)


def cmd_audit(_args):
    # Audit 22 own templates + delegate audit to all 7 sub-engines (23~29)
    own_findings = []
    exts = {".html", ".htm", ".js", ".py", ".css"}
    files = [p for p in T_DIR.rglob("*") if p.is_file() and p.suffix.lower() in exts] if T_DIR.exists() else []
    for p in files:
        text = p.read_text(encoding="utf-8", errors="ignore")
        for ln, line in enumerate(text.splitlines(), 1):
            for pat, reason in FORBIDDEN_PATTERNS:
                if re.search(pat, line, re.I):
                    own_findings.append((p.name, ln, reason))

    print("=" * 96)
    print("  [ZZ-OS 22 /zz22hada ALL-IN-ONE CLEAN-ROOM IP AUDIT (22~29 전 8개 모듈 통합 감사)]")
    print("=" * 96)
    passed = 0
    if not own_findings:
        print(f"  [PASS] [22] /zz22hada            — Clean-Room PASS ({len(files)} templates, 0 violations)")
        passed += 1
    else:
        print(f"  [FAIL] [22] /zz22hada            — {len(own_findings)} violation(s)")

    for k, info in SUB_ENGINES.items():
        r = subprocess.run([sys.executable, str(info["script"]), "audit"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        if r.returncode == 0 and "CLEAN-ROOM PASS" in r.stdout:
            print(f"  [PASS] [{info['no']}] /{info['name']:<18} — Clean-Room PASS (0 violations)")
            passed += 1
        else:
            print(f"  [FAIL] [{info['no']}] /{info['name']:<18} — Check needed")

    print("-" * 96)
    print(f"  최종 통합 판정: {passed} / 8 PASS ({'100% CLEAN-ROOM VERIFIED' if passed == 8 else 'REVIEW NEEDED'})")
    print("=" * 96)
    if passed != 8:
        sys.exit(2)


def cmd_generate(args):
    if args.domain and args.domain != "studio":
        args.action = "generate"
        cmd_run(args)
        return
    td = pathlib.Path(args.dir).resolve()
    title = args.title.strip() or "zz22hada_studio"
    tpl = T_DIR / "hada_studio_v2_master.html"
    if not tpl.exists():
        tpl = next(T_DIR.glob("*.html"), None)
    out_html = next_path(td, title, ".html")
    html = tpl.read_text(encoding="utf-8")
    html = re.sub(r"<title>[^<]*</title>", f"<title>{title} — ZZ-OS [22] /zz22hada (/zz하다)</title>", html, count=1)
    out_html.write_text(html, encoding="utf-8")
    sb_out = next_path(td, f"{title}_OPENSOURCE_SBOM", ".md")
    sb_out.write_text(SBOM_FILE.read_text(encoding="utf-8"), encoding="utf-8")
    print(f"[ZZ-OS 22 /zz22hada] GENERATED:\n  HTML: {out_html} ({out_html.stat().st_size:,} B)\n  SBOM: {sb_out} ({sb_out.stat().st_size:,} B)")


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [22] /zz22hada (= /zz하다) All-in-One 22~29 Orchestrator")
    sub = ap.add_subparsers(dest="cmd")

    sub.add_parser("info", help="22~29 전체 통합 금고 및 직결 엔진 상태 조회")
    sub.add_parser("audit", help="22~29 전 8개 모듈 Clean-Room IP 일괄 감사")
    sub.add_parser("sbom", help="22~29 통합 오픈소스 라이선스 고지서(SBOM) 출력")

    p_r = sub.add_parser("route", help="자연어 요청 -> 22~29 최적 전문/종합 엔진 자동 라우팅")
    p_r.add_argument("--task", required=True)

    p_run = sub.add_parser("run", help="23~29 전문 Direct 엔진을 /zz하다에서 직접 실행")
    p_run.add_argument("--domain", required=True, choices=list(SUB_ENGINES.keys()) + ["all"])
    p_run.add_argument("--action", default="info", choices=["info", "stack", "audit", "sbom", "generate"])
    p_run.add_argument("--dir", default=".")
    p_run.add_argument("--title", default="")

    p_gen = sub.add_parser("generate", help="Hada 스튜디오 또는 지정 분야(d|v|m|webapp|t|ps|mds) 즉시 생성")
    p_gen.add_argument("--dir", default=".")
    p_gen.add_argument("--title", default="zz22hada_studio")
    p_gen.add_argument("--domain", default="studio", choices=["studio"] + list(SUB_ENGINES.keys()) + ["all"])

    args = ap.parse_args()
    if args.cmd == "route":
        cmd_route(args)
    elif args.cmd == "run":
        cmd_run(args)
    elif args.cmd == "audit":
        cmd_audit(args)
    elif args.cmd == "sbom":
        print(SBOM_FILE.read_text(encoding="utf-8") if SBOM_FILE.exists() else "[MISSING SBOM]")
    elif args.cmd == "generate":
        cmd_generate(args)
    else:
        cmd_info(args)


if __name__ == "__main__":
    main()
