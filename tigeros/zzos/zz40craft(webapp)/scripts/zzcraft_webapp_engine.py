#!/usr/bin/env python3
r"""
ZZ-OS [40] /zz40craft(webapp) (= /zzcraft(webapp) · /zz장인정신(webapp) · /zz장인정신(webapp)_적용기법)
Traditional Master-Craft Web, App, HTML Slide & Dynamic HTML Engine (v1.0)
Built on /zz36sota (/zzsota) & /zz19opensource (/zzopensource) Clean-Room $0 SOTA stack.
Pure Python 3 standard library only (0 external packages, $0.00 API cost).
"""
import argparse
import datetime
import importlib.util
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
SBOM_FILE = SKILL_DIR / "APPLIED_TECH_SBOM.md"
ZZOS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos"
SOTA_ENGINE_PATH = ZZOS_DIR / "zz36sota" / "scripts" / "zzsota_engine.py"

STAGES = [
    ("Stage 1", "아키텍처·SOW·디자인 토큰 고정 (/zz11sow)", "유형(동적HTML·HTML슬라이드·풀스택·대시보드·PWA)·오프라인 자립여부·브레이크포인트 WEBAPP_SPEC.json 확정"),
    ("Stage 2", "정보구조(IA)·DB/API 스키마·디자인 시스템", "OpenAPI/JSON Schema · SQLite/DuckDB 스키마 · 독자 CSS 디자인 토큰(WCAG AA 명도비) 고정"),
    ("Stage 3", "프론트엔드 & 동적HTML/HTML슬라이드 코딩", "React+Vite+TS+Tailwind · 외부 CDN 0건 자립 HTML(F/ESC 전체화면·localStorage·TDZ 방지) · ECharts/Three.js"),
    ("Stage 4", "백엔드 API·DB·보안 하드닝", "FastAPI/Uvicorn · Hono/Node · SQLite FTS5/DuckDB-WASM · XSS/SQLi 방어 · 시크릿 하드코딩 0건"),
    ("Stage 5", "정적 문법 & 헤드리스 브라우저 실측 검증", "node --check 0오류 · tsc --noEmit 0오류 · Playwright/Edge 데스크톱+모바일 스크린샷 · 콘솔 에러 0건"),
    ("Stage 6", "장인 전수 정량 QA", "HTML 구조·외부 CDN 0건·인라인 JS 문법·JSON 유효성·0-Tofu·보안 패턴 실측"),
    ("Stage 7", "$0 오프라인/라이브 배포 & 봉인", "result/[001]~[999] 자립 번들 + Vercel Hobby/GitHub Pages/Cloudflare Pages $0 배포 + /zz36sota verify + /zz12dod"),
]

SOTA_STACK = [
    ("01. 모던 프론트엔드·PWA 앱", "React · Vite · TypeScript · Tailwind CSS · Web App Manifest(PWA)", "MIT / Apache-2.0", "반응형 UI·엄격 타입 안전성·프로덕션 최적화 번들"),
    ("02. 동적 HTML 허브 (오프라인)", "W3C HTML5/CSS3/ES2024 · localStorage · 전체화면 토글(F/ESC)", "W3C Standard", "외부 CDN 0건 · 단일/로컬 폴더 USB·강의현장 100% 오프라인 구동"),
    ("03. 인터랙티브 HTML 슬라이드", "Marp · Reveal.js · 독자 키보드/발표자노트/PDF인쇄 HTML 덱", "MIT", "16:9 라이브 애니메이션·차트·3D 내장형 차세대 프레젠테이션"),
    ("04. 데이터·3D/VR 시각화", "DuckDB-WASM · ECharts · Plotly · Three.js · WebXR", "MIT / Apache-2.0", "브라우저 내 SQL 초고속 분석 · 인터랙티브 차트 · 60fps 3D/VR"),
    ("05. 백엔드·DB·로컬 브리지", "FastAPI · Uvicorn · Pydantic · Hono · SQLite(FTS5) · DuckDB", "MIT / Public Domain", "고성능 REST/WS API 및 임베디드 고속 검색/집계 DB"),
    ("06. 자동 QA·무료 $0 배포", "Playwright · node --check · zzcraft_webapp_engine.py qa · Vercel/GH Pages($0)", "Apache-2.0 / MIT / PSF", "콘솔 에러 0건 · 다중 뷰포트 실측 스크린샷 · 무료 글로벌 배포"),
]

APP_TYPES = {
    "dynamic_html_hub": "외부 CDN 0건 오프라인/온라인 겸용 단일·로컬 동적 HTML 마스터 허브",
    "html_slide_deck": "16:9 키보드·애니메이션·인터랙티브 위젯 내장 HTML 슬라이드 프레젠테이션",
    "fullstack_webapp": "프론트엔드(React/Vite/TS) + 백엔드(FastAPI/Hono) + DB(SQLite/Postgres) 실서비스",
    "data_dashboard": "DuckDB-WASM · ECharts/Plotly 기반 대용량 인터랙티브 분석 대시보드",
    "pwa_mobile_app": "모바일·데스크톱 설치 가능 오프라인 지원 PWA 앱",
}

CDN_RE = re.compile(r"""(?:src|href)\s*=\s*["'](https?://[^"']+)["']""", re.I)
UNSAFE_JS_RE = re.compile(r"\beval\s*\(|new\s+Function\s*\(")


def next_numbered_path(target_dir: pathlib.Path, slug: str, ext: str) -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max(
        [int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))],
        default=0,
    )
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz40craft_webapp"
    return out_dir / f"[{mx + 1:03d}]_{clean}{ext}"


def _node_check_code(code: str, node_bin: str) -> tuple[bool, str]:
    with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
        tf.write(code)
        tmp_path = pathlib.Path(tf.name)
    try:
        proc = subprocess.run([node_bin, "--check", str(tmp_path)], capture_output=True, text=True, timeout=10)
        if proc.returncode == 0:
            return True, "OK"
        err = (proc.stderr or proc.stdout).strip().splitlines()
        return False, err[-1] if err else "syntax error"
    except Exception as e:
        return False, str(e)
    finally:
        tmp_path.unlink(missing_ok=True)


def inspect_html(p: pathlib.Path, offline: bool, node_bin: str | None) -> dict:
    txt = p.read_text(encoding="utf-8", errors="ignore")
    has_doctype = "<!doctype html" in txt.lower()
    has_utf8 = "utf-8" in txt.lower()
    has_vp = "viewport" in txt.lower()
    has_tofu = "\ufffd" in txt
    cdn_urls = [u for u in CDN_RE.findall(txt) if not u.lower().startswith(("http://127.0.0.1", "http://localhost"))]
    scripts = re.findall(r"<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>", txt, re.S | re.I)

    js_errors = []
    unsafe_hits = 0
    for idx, sc in enumerate(scripts, 1):
        if UNSAFE_JS_RE.search(sc):
            unsafe_hits += 1
        if node_bin and sc.strip():
            ok_js, msg = _node_check_code(sc, node_bin)
            if not ok_js:
                js_errors.append(f"script#{idx}:{msg}")

    cdn_ok = (len(cdn_urls) == 0) if offline else True
    ok = has_doctype and has_utf8 and not has_tofu and not js_errors and cdn_ok
    detail = (
        f"doctype={has_doctype}, utf8={has_utf8}, vp={has_vp}, scripts={len(scripts)}, "
        f"js_err={len(js_errors)}, ext_cdn={len(cdn_urls)}, unsafe={unsafe_hits}, {p.stat().st_size:,} bytes"
    )
    if js_errors:
        detail += f" [{'; '.join(js_errors[:2])}]"
    return {"ok": ok, "detail": detail}


def inspect_js(p: pathlib.Path, node_bin: str | None) -> dict:
    txt = p.read_text(encoding="utf-8", errors="ignore")
    unsafe_hits = len(UNSAFE_JS_RE.findall(txt))
    if node_bin:
        proc = subprocess.run([node_bin, "--check", str(p)], capture_output=True, text=True, timeout=10)
        ok = proc.returncode == 0
        msg = "node --check PASS" if ok else f"FAIL: {(proc.stderr or proc.stdout).strip().splitlines()[-1]}"
    else:
        ok = len(txt.strip()) > 0
        msg = "node 미설치(존재확인)"
    return {"ok": ok, "detail": f"{msg}, unsafe={unsafe_hits}, {p.stat().st_size:,} bytes"}


def inspect_json(p: pathlib.Path) -> dict:
    try:
        json.loads(p.read_text(encoding="utf-8"))
        return {"ok": True, "detail": f"Valid JSON, {p.stat().st_size:,} bytes"}
    except Exception as e:
        return {"ok": False, "detail": f"Invalid JSON: {e}"}


def cmd_pipeline(_args):
    print("=" * 102)
    print("  [ZZ-OS 40] /zz40craft(webapp) (= /zzcraft(webapp) | /zz장인정신(webapp) | /zz장인정신(webapp)_적용기법)")
    print("  전통 장인 7단계 웹·앱·HTML슬라이드·동적HTML 마스터 엔진 (v1.0 | /zzsota + /zzopensource)")
    print("=" * 102)
    print("  [트랙 구분] /zz26direct(webapp) = 초고속 UI 시안 (1~2)  vs  /zz40craft(webapp) = 프로덕션 완제품 (10)")
    print("  [품질 목표] 콘솔 에러 0건 · 외부 CDN 0건(오프라인) · Playwright 실측 QA · 불법복제 시비 0%")
    print("-" * 102)
    for sid, title, desc in STAGES:
        print(f"  [{sid}] {title}")
        print(f"           -> {desc}")
    print("-" * 102)
    print("  [빠른 실행]")
    print('   - 스택 조회 : python zzcraft_webapp_engine.py stack')
    print('   - 명세 생성 : python zzcraft_webapp_engine.py plan --task "<목표>" --type dynamic_html_hub --offline --dir "<폴더>"')
    print('   - 정량 QA   : python zzcraft_webapp_engine.py qa --dir "<산출물폴더>" --offline')
    print('   - 이중 감사 : python zzcraft_webapp_engine.py audit --dir "<폴더>"')
    print("=" * 102)


def cmd_stack(_args):
    print("=" * 102)
    print("  [ZZ-OS 40 /zz40craft(webapp) STACK] 6대 영역 최고급 $0 SOTA Permissive 오픈소스 웹앱 풀스택")
    print("=" * 102)
    for area, tools, lic, role in SOTA_STACK:
        print(f"  {area}")
        print(f"     • 엔진     : {tools}")
        print(f"     • 라이선스 : {lic}")
        print(f"     • 역할     : {role}")
    print("=" * 102)


def cmd_plan(args):
    tkey = args.type if args.type in APP_TYPES else "dynamic_html_hub"
    spec = {
        "engine": "ZZ-OS [40] /zz40craft(webapp) (=/zzcraft(webapp) | /zz장인정신(webapp))",
        "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "task": args.task,
        "app_type": tkey,
        "app_description": APP_TYPES[tkey],
        "offline_zero_cdn": bool(args.offline),
        "responsive_breakpoints": ["390x844 (Mobile)", "768x1024 (Tablet)", "1920x1080 (Desktop)"],
        "deployment_targets": ["Offline Zero-CDN Local Bundle", "Vercel Hobby ($0) / GitHub Pages ($0)"],
        "shield_engines": ["/zz36sota (/zzsota · /zz오픈탑)", "/zz19opensource (/zzopensource · /zz오픈소스)"],
        "quality_rules": [
            "node --check 0오류 · 브라우저 콘솔 에러 0건 · 네트워크 404 0건",
            "오프라인 모드 시 외부 CDN URL 0건 · 전체화면 토글(F/ESC) 및 localStorage 지원",
            "Playwright/Edge 데스크톱+모바일 실측 스크린샷 육안 검수 후 납품",
            "타사 UI/상표 복제 0% · 하드코딩 API 시크릿 0건 · eval() 취약점 0건",
        ],
        "stages": [{"id": s[0], "title": s[1], "spec": s[2], "status": "PENDING"} for s in STAGES],
    }

    if args.dir:
        out_path = next_numbered_path(pathlib.Path(args.dir).resolve(), "craft_webapp_spec", ".json")
        out_path.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[ZZ-OS 40 /zz40craft(webapp) PLAN] 7단계 장인 웹앱 설계 명세서 저장 완료: {out_path} ({out_path.stat().st_size:,} bytes)")
    else:
        print(json.dumps(spec, ensure_ascii=False, indent=2))


def cmd_qa(args):
    root = pathlib.Path(args.dir).resolve()
    if not root.exists():
        print(f"[ERROR] 대상 폴더를 찾을 수 없습니다: {root}")
        sys.exit(1)

    node_bin = shutil.which("node")
    exts = {".html", ".htm", ".js", ".mjs", ".json"}
    files = sorted(
        p for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() in exts
        and not any(part in {"node_modules", ".git", "__pycache__", ".venv", "dist", ".next"} for part in p.parts)
    )

    passed = 0
    failed = 0
    print("=" * 102)
    print(f"  [ZZ-OS 40 /zz40craft(webapp) QA] 웹·앱·동적HTML 정량 실측 검사 (offline_zero_cdn={args.offline}, node={'ON' if node_bin else 'OFF'})")
    print(f"  대상: {root}")
    print("=" * 102)
    if not files:
        print("  [INFO] 검사 대상 웹 산출물(.html/.htm/.js/.json) 0건")
    for p in files:
        ext = p.suffix.lower()
        if ext in {".html", ".htm"}:
            res = inspect_html(p, args.offline, node_bin)
        elif ext in {".js", ".mjs"}:
            res = inspect_js(p, node_bin)
        else:
            res = inspect_json(p)
        if res["ok"]:
            passed += 1
            badge = "PASS"
        else:
            failed += 1
            badge = "FAIL"
        print(f"  [{badge}] {str(p.relative_to(root)):<42} | {res['detail']}")
    print("-" * 102)
    print(f"  [요약] 총 {len(files)}건 | PASS: {passed} | FAIL: {failed}")
    print("=" * 102)
    if failed > 0:
        sys.exit(2)


def cmd_audit(args):
    if not SOTA_ENGINE_PATH.exists():
        print(f"[ERROR] /zz36sota 엔진을 찾을 수 없습니다: {SOTA_ENGINE_PATH}")
        sys.exit(1)
    spec = importlib.util.spec_from_file_location("zzsota_engine", str(SOTA_ENGINE_PATH))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    target = str(pathlib.Path(args.dir).resolve())
    mod.cmd_verify(argparse.Namespace(dir=target, with_opensource=True))


def cmd_sbom(_args):
    if SBOM_FILE.exists():
        print(SBOM_FILE.read_text(encoding="utf-8"))
    else:
        print(f"[ERROR] SBOM 문서를 찾을 수 없습니다: {SBOM_FILE}")


def main():
    parser = argparse.ArgumentParser(
        description="ZZ-OS [40] /zz40craft(webapp) — Traditional Master-Craft Web/App/HTML-Slide/Dynamic-HTML Engine"
    )
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("pipeline", help="Show 7-stage craftsman web/app/dynamic-HTML pipeline")
    sub.add_parser("stack", help="Show 6-area $0 SOTA Permissive open-source webapp stack")
    sub.add_parser("sbom", help="Print Clean-Room SBOM legal document")

    p_plan = sub.add_parser("plan", help="Generate 7-stage WEBAPP_SPEC.json blueprint")
    p_plan.add_argument("--task", required=True, help="Web/app/HTML-slide task description")
    p_plan.add_argument("--type", default="dynamic_html_hub", choices=list(APP_TYPES.keys()), help="App type preset")
    p_plan.add_argument("--offline", action="store_true", help="Enforce external CDN 0 (offline self-contained)")
    p_plan.add_argument("--dir", default="", help="Optional workspace directory to save Zero-Overwrite JSON")

    p_qa = sub.add_parser("qa", help="Quantitative inspection of HTML/JS/JSON outputs")
    p_qa.add_argument("--dir", default=".", help="Directory containing web/app outputs")
    p_qa.add_argument("--offline", action="store_true", help="Fail if external CDN URLs are found in HTML")

    p_audit = sub.add_parser("audit", help="Run /zz36sota + /zz19opensource Clean-Room & $0 audit")
    p_audit.add_argument("--dir", default=str(SKILL_DIR), help="Directory to audit")

    args = parser.parse_args()
    if args.cmd == "stack":
        cmd_stack(args)
    elif args.cmd == "plan":
        cmd_plan(args)
    elif args.cmd == "qa":
        cmd_qa(args)
    elif args.cmd == "audit":
        cmd_audit(args)
    elif args.cmd == "sbom":
        cmd_sbom(args)
    else:
        cmd_pipeline(args)


if __name__ == "__main__":
    main()
