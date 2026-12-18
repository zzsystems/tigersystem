#!/usr/bin/env python3
r"""
ZZ-OS [45] /zz45craft(d.html) (= /zzcraft(d.html) · /zz장인정신(d.html) · /zz장인정신(d.html)_적용기법)
Traditional Master-Craft Dynamic Interactive HTML Hub + Optional Supabase DB Engine (v1.0)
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
    ("Stage 1", "허브 기획·버튼맵·SOW 고정 (/zz11sow)", "유형(오프라인 허브·Supabase 실시간 허브·공학/BOM/3D·강의 포털)·Tier 1/2 DHTML_SPEC.json 확정"),
    ("Stage 2", "버튼 라우팅 맵 & 데이터/DB 스키마 설계", "전 섹션·탭·모달 route_id 1:1 고정 · (요청 시) Supabase schema.sql + RLS 보안 정책 생성"),
    ("Stage 3", "독자 UI 디자인 토큰 & 미디어/3D 에셋 연동", "고정 내비바·다크/라이트·[전체화면](F/ESC) 모달·/zz37craft(d)·/zz38craft(v)·Three.js 연결"),
    ("Stage 4", "결정론 동적 HTML & 상태 영속화 정밀 코딩", "외부 CDN 0건(Tier 1) · TDZ 방지 안전 스코프 · (요청 시) Supabase 어댑터 + 오프라인 자동 Fallback"),
    ("Stage 5", "정적 문법 & 헤드리스 브라우저 실측 검증", "node --check 0오류 · Playwright/Edge 데스크톱+모바일 스크린샷 · 버튼 클릭 시뮬레이션 · 콘솔 에러 0건"),
    ("Stage 6", "장인 전수 동적 HTML·보안 정량 QA", "zzcraft_dhtml_engine.py qa(클릭버튼 > 0·JS 문법·외부 CDN·service_role 유출 0건·Supabase RLS)"),
    ("Stage 7", "오프라인/클라우드 출고 & 봉인", "result/[001]~[999] (동적 .html + schema.sql + 에셋) + Vercel/GH Pages $0 배포 + /zz36sota verify + /zz12dod"),
]

SOTA_STACK = [
    ("01. 오프라인 동적 HTML 코어", "W3C HTML5/CSS3/ES2024 · localStorage · IndexedDB · Fullscreen API", "W3C / ECMA Standard", "외부 CDN 0건 · 버튼 클릭 즉시 이동 · [전체화면](F/ESC) · 오프라인 100% 구동"),
    ("02. 클라우드 DB 고급화 (선택)", "Supabase (PostgreSQL · @supabase/supabase-js · Auth · Realtime · Storage · RLS)", "Apache-2.0 / MIT / PostgreSQL", "추가 요청 시 다중사용자 실시간 동기화·인증·파일저장 고급화 ($0 무료티어/셀프호스팅)"),
    ("03. 인-브라우저 고속 데이터·차트", "DuckDB-WASM · ECharts · Plotly · Chart.js", "MIT / Apache-2.0", "수십만 행 SQL 즉시 필터 · BOM 전환 · CSV/JSON 다운로드"),
    ("04. 3D/VR · 미디어 모달 통합", "Three.js · WebXR · HTML5 <video>/<audio> · /zz20diorama · /zz21panorama", "MIT / W3C", "60fps 3D 시뮬레이터 · 도면 줌/팬 · 영상/오디오 모달 직결"),
    ("05. 한글 0-Tofu·접근성 UI", "Pretendard · Noto Sans KR · D2Coding · ARIA", "SIL OFL 1.1 / W3C", "반응형(390px~4K) · WCAG AA 명도비 · 키보드 단축키 완비"),
    ("06. 전수 정량·보안·브라우저 QA", "zzcraft_dhtml_engine.py qa · node --check · Playwright · Vercel/GH Pages($0)", "PSF / MIT / Apache-2.0", "정적 HTML 위장 차단 · service_role 유출 0건 · RLS 정책 자동 감사"),
]

DHTML_TYPES = {
    "offline_master_hub": "외부 CDN 0건 오프라인/온라인 겸용 버튼클릭 동적 HTML 마스터 허브 (localStorage 영속화)",
    "supabase_realtime_hub": "Supabase DB(PostgreSQL·Auth·Realtime·Storage·RLS) 연동 실시간 클라우드 동적 HTML 허브 + 오프라인 Fallback",
    "engineering_bom_3d_hub": "공학·건축·로봇 8-Part 동적 HTML 허브 (3대 BOM 전환 · 44게이트 QC · 60fps 3D 뷰어 · 전체화면)",
    "lecture_portal_hub": "강의·교육 인터랙티브 동적 HTML 포털 (챕터 점프 · 실습코드 복사 · 퀴즈/진도 저장 · 영상/슬라이드 통합)",
}

CDN_RE = re.compile(r"""(?:src|href)\s*=\s*["'](https?://[^"']+)["']""", re.I)
SERVICE_ROLE_RE = re.compile(r"service_role|SUPABASE_SERVICE_ROLE_KEY", re.I)
UNSAFE_JS_RE = re.compile(r"\beval\s*\(|new\s+Function\s*\(")


def next_numbered_path(target_dir: pathlib.Path, slug: str, ext: str) -> pathlib.Path:
    out_dir = target_dir / "result" if (target_dir / "result").is_dir() else target_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = max(
        [int(m.group(1)) for it in out_dir.iterdir() if (m := re.match(r"^\[(\d{3})\]_", it.name))],
        default=0,
    )
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_") or "zz45craft_dhtml"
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


def inspect_dynamic_html(p: pathlib.Path, offline: bool, node_bin: str | None) -> dict:
    txt = p.read_text(encoding="utf-8", errors="ignore")
    has_doctype = "<!doctype html" in txt.lower()
    has_utf8 = "utf-8" in txt.lower()
    has_tofu = "\ufffd" in txt

    buttons = len(re.findall(r"<button\b|role=[\"']button[\"']", txt, re.I))
    nav_links = len(re.findall(r"href=[\"']#[^\"']+[\"']|onclick=|addEventListener\s*\(", txt, re.I))
    interactive_cnt = buttons + nav_links

    cdn_urls = [u for u in CDN_RE.findall(txt) if not u.lower().startswith(("http://127.0.0.1", "http://localhost"))]
    has_service_role_leak = bool(SERVICE_ROLE_RE.search(txt))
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
    ok = has_doctype and has_utf8 and not has_tofu and interactive_cnt > 0 and not js_errors and cdn_ok and not has_service_role_leak
    dyn_tag = "DYNAMIC_OK" if interactive_cnt > 0 else "STATIC_ONLY(버튼/이벤트 0건)"
    detail = (
        f"{dyn_tag} | btns={buttons}, nav_handlers={nav_links}, scripts={len(scripts)}, "
        f"js_err={len(js_errors)}, ext_cdn={len(cdn_urls)}, svc_role_leak={has_service_role_leak}, "
        f"unsafe={unsafe_hits}, {p.stat().st_size:,} bytes"
    )
    if js_errors:
        detail += f" [{'; '.join(js_errors[:2])}]"
    return {"ok": ok, "detail": detail}


def inspect_supabase_sql(p: pathlib.Path) -> dict:
    txt = p.read_text(encoding="utf-8", errors="ignore")
    tables = len(re.findall(r"CREATE\s+TABLE\b", txt, re.I))
    rls = len(re.findall(r"ENABLE\s+ROW\s+LEVEL\s+SECURITY", txt, re.I))
    policies = len(re.findall(r"CREATE\s+POLICY\b", txt, re.I))
    ok = tables > 0 and rls >= tables and policies > 0
    return {
        "ok": ok,
        "detail": f"Supabase SQL tables={tables}, RLS={rls}, policies={policies}, {p.stat().st_size:,} bytes",
    }


def build_supabase_schema_sql(task: str) -> str:
    today = datetime.date.today().isoformat()
    return f"""-- ZZ-OS [45] /zz45craft(d.html) — Clean-Room Supabase PostgreSQL Schema (RLS Mandatory)
-- Project : {task}
-- Created : {today}
-- Security: Frontend MUST use anon key only (NEVER service_role). All tables enforce RLS.

create extension if not exists pgcrypto;

-- 1) Dynamic HTML Hub Items / Sections / Navigation Records
create table if not exists public.dhtml_hub_records (
  id uuid primary key default gen_random_uuid(),
  project_slug text not null,
  section_key text not null,
  title text not null,
  payload jsonb not null default '{{}}'::jsonb,
  created_by uuid references auth.users(id) on delete set null,
  updated_at timestamptz not null default now()
);

-- 2) Interactive Checklists / QC / User Progress Sync
create table if not exists public.dhtml_check_states (
  id uuid primary key default gen_random_uuid(),
  project_slug text not null,
  item_code text not null,
  status text not null default 'PENDING' check (status in ('PENDING', 'PASS', 'FAIL', 'NOTE')),
  memo text not null default '',
  user_id uuid references auth.users(id) on delete cascade,
  updated_at timestamptz not null default now(),
  unique (project_slug, item_code, user_id)
);

-- Mandatory Row Level Security (RLS)
alter table public.dhtml_hub_records enable row level security;
alter table public.dhtml_check_states enable row level security;

-- Read policy (authenticated users; tighten per tenant/project in production)
create policy "dhtml_hub_records_select_auth"
  on public.dhtml_hub_records for select
  to authenticated
  using (true);

create policy "dhtml_hub_records_write_owner"
  on public.dhtml_hub_records for all
  to authenticated
  using (auth.uid() = created_by)
  with check (auth.uid() = created_by);

create policy "dhtml_check_states_owner_all"
  on public.dhtml_check_states for all
  to authenticated
  using (auth.uid() = user_id)
  with check (auth.uid() = user_id);
"""


def cmd_pipeline(_args):
    print("=" * 104)
    print("  [ZZ-OS 45] /zz45craft(d.html) (= /zzcraft(d.html) | /zz장인정신(d.html) | /zz장인정신(d.html)_적용기법)")
    print("  전통 장인 7단계 동적 HTML(Dynamic Interactive HTML + 선택적 Supabase DB) 마스터 엔진 (v1.0)")
    print("=" * 104)
    print("  [2-Tier] Tier 1: 외부 CDN 0건 오프라인 자립 허브($0)  |  Tier 2: 요청 시 Supabase DB(PostgreSQL+RLS) 고급화")
    print("  [품질목표] 버튼클릭 1-Click 이동 · [전체화면](F/ESC) · 콘솔에러 0건 · service_role 유출 0건 · 시비 0%")
    print("-" * 104)
    for sid, title, desc in STAGES:
        print(f"  [{sid}] {title}")
        print(f"           -> {desc}")
    print("-" * 104)
    print("  [빠른 실행]")
    print('   - 스택 조회   : python zzcraft_dhtml_engine.py stack')
    print('   - Tier 1 명세 : python zzcraft_dhtml_engine.py plan --task "<목표>" --type offline_master_hub --dir "<폴더>"')
    print('   - Tier 2 DB   : python zzcraft_dhtml_engine.py plan --task "<목표>" --type supabase_realtime_hub --with-supabase --dir "<폴더>"')
    print('   - 정량·보안QA : python zzcraft_dhtml_engine.py qa --dir "<산출물폴더>" --offline')
    print('   - 이중 감사   : python zzcraft_dhtml_engine.py audit --dir "<폴더>"')
    print("=" * 104)


def cmd_stack(_args):
    print("=" * 104)
    print("  [ZZ-OS 45 /zz45craft(d.html) STACK] 6대 영역 최고급 $0 SOTA Permissive 오픈소스 동적 HTML + Supabase 풀스택")
    print("=" * 104)
    for area, tools, lic, role in SOTA_STACK:
        print(f"  {area}")
        print(f"     • 엔진     : {tools}")
        print(f"     • 라이선스 : {lic}")
        print(f"     • 역할     : {role}")
    print("=" * 104)


def cmd_plan(args):
    tkey = args.type if args.type in DHTML_TYPES else "offline_master_hub"
    use_sb = bool(args.with_supabase) or tkey == "supabase_realtime_hub"
    spec = {
        "engine": "ZZ-OS [45] /zz45craft(d.html) (=/zzcraft(d.html) | /zz장인정신(d.html))",
        "created_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "task": args.task,
        "dhtml_type": tkey,
        "dhtml_description": DHTML_TYPES[tkey],
        "tier": "Tier 2 (Offline Base + Supabase PostgreSQL/Auth/Realtime/RLS)" if use_sb else "Tier 1 (Offline Zero-CDN Self-Contained)",
        "supabase_enabled": use_sb,
        "offline_fallback": True,
        "required_ux": [
            "1-Click 상단/좌측 버튼 네비게이션 (목차·섹션·탭·모달 즉시 전환)",
            "모든 도면·차트·3D 뷰어 [전체화면] / [원래대로] 토글 (F / ESC 단축키)",
            "localStorage / IndexedDB 오프라인 상태 저장 + CSV/JSON 내보내기",
        ],
        "security_rules": [
            "프론트엔드 HTML/JS에 Supabase service_role 키 노출 0건 (anon key만 허용)",
            "Supabase 모든 테이블 ENABLE ROW LEVEL SECURITY + 명시적 CREATE POLICY 필수",
            "node --check 0오류 · 브라우저 콘솔 에러 0건 · eval() 0건",
        ],
        "shield_engines": ["/zz36sota (/zzsota · /zz오픈탑)", "/zz19opensource (/zzopensource · /zz오픈소스)"],
        "stages": [{"id": s[0], "title": s[1], "spec": s[2], "status": "PENDING"} for s in STAGES],
    }

    if args.dir:
        td = pathlib.Path(args.dir).resolve()
        s_out = next_numbered_path(td, "craft_dhtml_spec", ".json")
        s_out.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("[ZZ-OS 45 /zz45craft(d.html) PLAN] 동적 HTML 설계 명세서 생성 완료:")
        print(f"  -> Spec JSON   : {s_out} ({s_out.stat().st_size:,} bytes)")
        if use_sb:
            sql_out = next_numbered_path(td, "craft_dhtml_supabase_schema", ".sql")
            sql_out.write_text(build_supabase_schema_sql(args.task), encoding="utf-8")
            print(f"  -> Supabase SQL: {sql_out} ({sql_out.stat().st_size:,} bytes, RLS enforced)")
    else:
        print(json.dumps(spec, ensure_ascii=False, indent=2))


def cmd_qa(args):
    root = pathlib.Path(args.dir).resolve()
    if not root.exists():
        print(f"[ERROR] 대상 폴더를 찾을 수 없습니다: {root}")
        sys.exit(1)

    node_bin = shutil.which("node")
    htmls = sorted(
        p for p in root.rglob("*")
        if p.is_file() and p.suffix.lower() in {".html", ".htm"}
        and not any(part in {"node_modules", ".git", "__pycache__", ".venv", "dist", ".next"} for part in p.parts)
    )
    sqls = sorted(
        p for p in root.rglob("*.sql")
        if p.is_file() and not any(part in {"node_modules", ".git", "__pycache__", ".venv"} for part in p.parts)
    )

    passed = 0
    failed = 0
    print("=" * 104)
    print(f"  [ZZ-OS 45 /zz45craft(d.html) QA] 동적 HTML & Supabase RLS 정량·보안 실측 (offline={args.offline}, node={'ON' if node_bin else 'OFF'})")
    print(f"  대상: {root}")
    print("=" * 104)
    if not htmls and not sqls:
        print("  [INFO] 검사 대상 동적 HTML(.html/.htm) 또는 Supabase(.sql) 0건")
    for p in htmls:
        res = inspect_dynamic_html(p, args.offline, node_bin)
        if res["ok"]:
            passed += 1
            badge = "PASS"
        else:
            failed += 1
            badge = "FAIL"
        print(f"  [{badge}] {str(p.relative_to(root)):<38} | {res['detail']}")
    for p in sqls:
        res = inspect_supabase_sql(p)
        if res["ok"]:
            passed += 1
            badge = "PASS"
        else:
            failed += 1
            badge = "FAIL"
        print(f"  [{badge}] {str(p.relative_to(root)):<38} | {res['detail']}")
    print("-" * 104)
    print(f"  [요약] 총 {len(htmls) + len(sqls)}건 | PASS: {passed} | FAIL: {failed}")
    print("=" * 104)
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
        description="ZZ-OS [45] /zz45craft(d.html) — Traditional Master-Craft Dynamic Interactive HTML + Optional Supabase Engine"
    )
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("pipeline", help="Show 7-stage craftsman Dynamic HTML + 2-Tier Supabase pipeline")
    sub.add_parser("stack", help="Show 6-area $0 SOTA Permissive open-source Dynamic HTML + Supabase stack")
    sub.add_parser("sbom", help="Print Clean-Room SBOM legal document")

    p_plan = sub.add_parser("plan", help="Generate DHTML_SPEC.json (+ optional Supabase RLS schema.sql)")
    p_plan.add_argument("--task", required=True, help="Dynamic HTML hub task description")
    p_plan.add_argument("--type", default="offline_master_hub", choices=list(DHTML_TYPES.keys()), help="Dynamic HTML type")
    p_plan.add_argument("--with-supabase", action="store_true", help="Enable Tier 2 Supabase PostgreSQL + RLS schema scaffold")
    p_plan.add_argument("--dir", default="", help="Optional workspace directory to save Zero-Overwrite files")

    p_qa = sub.add_parser("qa", help="Quantitative & security inspection of Dynamic HTML and Supabase SQL")
    p_qa.add_argument("--dir", default=".", help="Directory containing Dynamic HTML / SQL outputs")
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
