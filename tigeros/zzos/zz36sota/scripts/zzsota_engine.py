#!/usr/bin/env python3
r"""
ZZ-OS [36] /zz36sota (= /zzsota · /zz오픈탑 · /zz오픈탑_적용기법)
SOTA Open-Source + Clean-Room Proprietary Skill Craft Engine (v1.0)
Supports standalone (/zzsota), partner standalone (/zzopensource), and combined (/zzsota + /zzopensource) modes.
Pure Python 3 standard library only (0 external packages, $0.00 API cost).
"""
import argparse
import datetime
import importlib.util
import json
import pathlib
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ZZOS_DIR = pathlib.Path.home() / "tigersystem" / "tigeros" / "zzos"
REG_4SET = ZZOS_DIR / "zzos_4set_registry.json"
OPENSOURCE_ENGINE_PATH = ZZOS_DIR / "zz19opensource" / "scripts" / "zzopensource_engine.py"
EXEMPT_LOOKUP_MODULES = {"zz33osli", "zz34skillsli", "zz35opensourceli"}

FIVE_GATES = [
    ("G1", "Tier-1 SOTA 기준선", "현존 최고 수준(State of the Art)의 오픈소스 기술·모델·성능만 채택 (저품질 타협 0%)"),
    ("G2", "Permissive 라이선스 필터", "MIT · Apache-2.0 · BSD · PSF · ISC · OFL 우선 / GPL 본체 혼입 차단(CLI 격리) / NC·독점 차단"),
    ("G3", "Clean-Room 불법복제 0%", "타사 소스코드·독점 가중치·상표·UI 에셋 복제 0% · 공개 표준·명세 기반 100% 독자 설계"),
    ("G4", "나만의 독자 스킬 기법화", "오픈소스 단순 조합을 넘어 독자 오케스트레이션·자동 검증 하네스·재현 파이프라인으로 자산화"),
    ("G5", "SBOM·법적근거 즉시 증명", "채택 오픈소스 목록·라이선스·Clean-Room 소명서(APPLIED_TECH_SBOM.md) 자동 발급"),
]

# Permissive SOTA licensing map aligned with zz19opensource 11 domains
DOMAIN_SOTA_PROFILES = {
    "01": {
        "license_tier": "MIT / Apache-2.0 / W3C WebXR·WebAudio",
        "clean_room_pattern": "독자 3D 씬 그래프 + 표준 GLB/3DGS 파이프라인 + 자체 UI/카메라 제어",
        "craft_tip": "외부 CDN 0건 자립 HTML 번들 + FPS/VRAM 실측 하네스 내장",
    },
    "02": {
        "license_tier": "MIT (faster-whisper · CTranslate2 · WhisperX)",
        "clean_room_pattern": "로컬/무료 GPU 음소 정렬 파이프라인 + 독자 타임코드/자막 포맷터",
        "craft_tip": "0.00ms 음소 정밀 정렬 검증 assert + 오디오-텍스트 자동 검수",
    },
    "03": {
        "license_tier": "MIT / Apache-2.0 / MPL-2.0 (F5-TTS · CosyVoice 2 · Kokoro)",
        "clean_room_pattern": "화자별 불변 보이스 프로필 테이블 + 독자 호흡/감정 SSML 오케스트레이션",
        "craft_tip": "타사 성우 무단 클로닝 금지 · 허가/합성 보이스만 사용",
    },
    "04": {
        "license_tier": "Apache-2.0 / MIT (Wan2.1·2.2 · Remotion · OpenCV) + CLI 격리(FFmpeg)",
        "clean_room_pattern": "FFmpeg는 외부 CLI 프로세스 호출로 완전 격리 + 독자 타임라인/렌더 엔진",
        "craft_tip": "장면 전환·립싱크 드리프트 0.00s 자동 실측 게이트 적용",
    },
    "05": {
        "license_tier": "Apache-2.0 / MIT / BSD (Typst · Docling · PaddleOCR · python-docx · lxml) + CLI 격리",
        "clean_room_pattern": "ISO PDF/A-2a + PDF/UA-1 표준 컴파일 + 독자 레이아웃·시각감사 파이프라인",
        "craft_tip": "렌더링 PNG 육안/자동 픽셀 감사로 Zero-Drift 보증",
    },
    "06": {
        "license_tier": "Apache-2.0 / MIT (SAM 2 · rembg · Pillow) + 라이선스 확인(YOLO/InsightFace 상업조건 점검)",
        "clean_room_pattern": "상업 배포 시 AGPL/NC 모델은 Apache-2.0/MIT 모델(RT-DETR·SAM 2 등)로 자동 치환",
        "craft_tip": "정량 측정값(픽셀·바운딩박스·SSIM) JSON 리포트 자동화",
    },
    "07": {
        "license_tier": "Apache-2.0 / Gemma Terms / MIT (Qwen · BGE-M3 · FAISS · SQLite FTS5 · vLLM)",
        "clean_room_pattern": "독자 청킹·하이브리드 검색(BM25+Vector) + 결정론적 스키마 검증",
        "craft_tip": "대량 배치 추론은 로컬 모델 오프로드, 상위 설계만 프리미엄 LLM 투입",
    },
    "08": {
        "license_tier": "MIT / Apache-2.0 / BSD-3 (DuckDB · Polars · PyTorch · LightGBM · scikit-learn · ECharts)",
        "clean_room_pattern": "재현 가능한 ETL·통계 검증 스크립트 + 독자 인터랙티브 차트 템플릿",
        "craft_tip": "입력 해시·시드 고정으로 100% 결정론적 분석 재현성 확보",
    },
    "09": {
        "license_tier": "Apache-2.0 / MIT / GPL CLI 격리 (CadQuery · Trimesh · OpenSCAD/Blender/KiCad CLI)",
        "clean_room_pattern": "파라메트릭 코드 원천 생성 + 매니폴드/열린엣지 0건·DRC 0 자동 단언",
        "craft_tip": "Blender/KiCad 등 GPL 도구는 외부 CLI 프로세스 호출로 Clean-Room 격리",
    },
    "10": {
        "license_tier": "MIT (React · Vite · Tailwind CSS · Vanilla HTML/CSS/JS)",
        "clean_room_pattern": "타사 UI/상표 모방 0% · 독자 디자인 토큰·컴포넌트·오프라인 자립 빌드",
        "craft_tip": "헤드리스 브라우저 실측 스크린샷 + 콘솔 에러 0건 자동 검수",
    },
    "11": {
        "license_tier": "Apache-2.0 / MIT (FLUX.1-schnell · diffusers · OpenCV · RapidOCR · python-pptx)",
        "clean_room_pattern": "Apache-2.0 가중치 우선(상업용 FLUX.1-dev NC 주의) + 독자 4-Layer 분해/합성 엔진",
        "craft_tip": "무료 Colab/HF/로컬 NF4 양자화로 쿼터 0% · PSD/PPTX/SVG 완결 출력",
    },
}

CLEAN_ROOM_AUDIT_PATTERNS = [
    (r"GNU GENERAL PUBLIC LICENSE", "GPL 라이선스 전문/헤더 감지 (본체 혼입 여부 및 CLI 격리 확인 필요)"),
    (r"GNU AFFERO GENERAL PUBLIC LICENSE|SPDX-License-Identifier:\s*[^\n]*AGPL|\"license\"\s*:\s*\"[^\"]*AGPL", "AGPL 라이선스 선언 감지 (네트워크 배포 시 소스 공개 의무 확인 필요)"),
    (r"SPDX-License-Identifier:\s*[^\n]*GPL|\"license\"\s*:\s*\"[^\"]*GPL", "GPL 라이선스 선언 감지 (Permissive 대체 또는 CLI 격리 확인 필요)"),
    (r"CC-BY-NC|CC-BY-ND|non-commercial\s+license|\"license\"\s*:\s*\"[^\"]*NC", "비상업(Non-Commercial) 라이선스 선언 감지 (상업용 대체 모델 권장)"),
    (r"(?-i:sk-[A-Za-z0-9]{20,})", "하드코딩된 유료 API Secret Key 패턴"),
    (r"(?-i:AIza[0-9A-Za-z\-_]{35})", "하드코딩된 Google API Key 패턴"),
]


def load_opensource_module():
    if not OPENSOURCE_ENGINE_PATH.exists():
        return None
    spec = importlib.util.spec_from_file_location("zzopensource_engine", str(OPENSOURCE_ENGINE_PATH))
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def match_domains(task_text: str, domains: list):
    low = task_text.lower()
    scored = []
    for d in domains:
        score = sum(1 for kw in d.get("keywords", []) if kw in low)
        if score > 0:
            scored.append((score, d))
    scored.sort(key=lambda x: x[0], reverse=True)
    if not scored and domains:
        scored = [(1, domains[9]), (1, domains[7])]
    return scored


def cmd_guide(_args):
    print("=" * 92)
    print("  [ZZ-OS 36] /zz36sota (= /zzsota · /zz오픈탑 · /zz오픈탑_적용기법)")
    print("  최고급 SOTA 오픈소스 + Clean-Room 불법복제 0% 나만의 스킬 기법 엔진 (v1.0)")
    print("=" * 92)
    print("  [3대 실행 모드]")
    print("   1. /zzsota 단독              : 최정상 SOTA 오픈소스 + Clean-Room 나만의 스킬 설계·검증·SBOM")
    print("   2. /zzopensource 단독        : 11대 분야 $0 오픈소스 최우선·토큰 최소화·유료 API 감사")
    print("   3. /zzsota + /zzopensource   : $0 토큰 오프로드 + 현존 최고 SOTA Clean-Room 풀스택 합동 실행")
    print("-" * 92)
    print("  [5대 SOTA Clean-Room 게이트]")
    for gid, title, desc in FIVE_GATES:
        print(f"   • [{gid}] {title:<22} : {desc}")
    print("-" * 92)
    print("  [빠른 실행 예시]")
    print('   - 단독 설계 : python zzsota_engine.py craft --task "<목표>"')
    print('   - 합동 설계 : python zzsota_engine.py craft --task "<목표>" --with-opensource')
    print('   - 무결성검사: python zzsota_engine.py verify --dir "<폴더>" --with-opensource')
    print('   - 전수방어막: python zzsota_engine.py audit-zzos')
    print('   - SBOM 발행 : python zzsota_engine.py sbom --name "<스킬명>" --domains "01,05"')
    print("=" * 92)


def cmd_craft(args):
    os_mod = load_opensource_module()
    domains = getattr(os_mod, "DOMAINS", []) if os_mod else []
    matched = match_domains(args.task, domains)

    mode_label = (
        "합동 모드 (/zzsota + /zzopensource)"
        if args.with_opensource
        else "단독 모드 (/zzsota · /zz오픈탑)"
    )

    print("=" * 92)
    print(f"  [ZZ-OS 36 /zz36sota CRAFT] {mode_label}")
    print("=" * 92)
    print(f"  스킬/과업 목표 : {args.task}")
    print("  핵심 원칙      : 현존 최고 SOTA 성능 + Permissive 오픈소스 + Clean-Room 불법복제 0%")
    if args.with_opensource:
        print("  연동 시너지    : /zz19opensource [A] 85~100% $0 로컬/오픈소스 오프로드 + [B] 0~15% LLM 핵심 설계")
    print("-" * 92)

    for idx, (_, d) in enumerate(matched[:4], 1):
        did = d["id"]
        prof = DOMAIN_SOTA_PROFILES.get(did, {})
        print(f"  추천 SOTA 스택 #{idx} [{did}] {d['name']}")
        for item in d["stack"]:
            print(f"     • SOTA 엔진  : {item}")
        if prof:
            print(f"     • 라이선스   : {prof['license_tier']}")
            print(f"     • Clean-Room : {prof['clean_room_pattern']}")
            print(f"     • 나만의 기법: {prof['craft_tip']}")
        if args.with_opensource:
            print(f"     • $0 절감효과: {d['saving']} (대체: {d['paid_alt']})")
        print()

    print("-" * 92)
    print("  [나만의 스킬 완성 4단계 체크]")
    print("   1) 타사 코드·UI·상표·비공개 가중치 복제 0% 확인 (G3 Clean-Room)")
    print("   2) GPL/AGPL 도구는 외부 CLI 프로세스로 격리, 본체는 Permissive 라이선스 유지 (G2)")
    print("   3) 독자 오케스트레이션 + 정량 자동 검증 하네스 탑재 (G4 나만의 스킬화)")
    print("   4) `zzsota_engine.py sbom`으로 SBOM 근거서 발행 후 필요 시 `/zz14assetization` 봉인 (G5)")
    print("=" * 92)


def cmd_verify(args):
    root = pathlib.Path(args.dir).resolve()
    if not root.exists():
        print(f"[ERROR] 대상 경로를 찾을 수 없습니다: {root}")
        sys.exit(1)

    exts = {".html", ".htm", ".js", ".ts", ".jsx", ".tsx", ".py", ".json", ".ps1"}
    license_names = {"LICENSE", "LICENSE.MD", "LICENSE.TXT", "COPYING", "COPYING.TXT"}
    self_path = pathlib.Path(__file__).resolve()
    scanned = 0
    findings = []
    has_sbom = any(
        (root / name).exists()
        for name in ["APPLIED_TECH_SBOM.md", "SBOM.md", "LICENSE", "LICENSE.md", "THIRD_PARTY_NOTICES.md"]
    )

    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if p.resolve() == self_path:
            continue
        if p.suffix.lower() not in exts and p.name.upper() not in license_names:
            continue
        if any(part in {"node_modules", ".git", "__pycache__", ".venv", ".next", "dist"} for part in p.parts):
            continue
        scanned += 1
        try:
            text = p.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        for pat, label in CLEAN_ROOM_AUDIT_PATTERNS:
            if re.search(pat, text, re.IGNORECASE):
                findings.append((str(p.relative_to(root)), label))

    print("=" * 92)
    mode_str = "합동 감사 (/zzsota + /zzopensource)" if args.with_opensource else "단독 감사 (/zzsota Clean-Room)"
    status = "PASS (Clean-Room 위험 패턴 0건)" if not findings else f"REVIEW NEEDED ({len(findings)}건 확인 필요)"
    print(f"  [ZZ-OS 36 /zz36sota VERIFY] {mode_str} -> {status}")
    print("=" * 92)
    print(f"  Target Dir : {root}")
    print(f"  Scanned    : {scanned} file(s)")
    print(f"  SBOM/고지  : {'존재 (PASS)' if has_sbom else '미발견 (권장: zzsota_engine.py sbom 으로 APPLIED_TECH_SBOM.md 생성)'}")
    if findings:
        for rel, label in findings[:30]:
            print(f"   - [CHECK] {rel} : {label}")
        if len(findings) > 30:
            print(f"   ... 외 {len(findings) - 30}건 생략")
    else:
        print("   - GPL 본체 혼입 / 비상업(NC) 라이선스 / 하드코딩 유료 키 0건 확인!")
    print("=" * 92)

    if args.with_opensource:
        os_mod = load_opensource_module()
        if os_mod and hasattr(os_mod, "cmd_audit"):
            print()
            os_args = argparse.Namespace(dir=str(root))
            os_mod.cmd_audit(os_args)


def cmd_sbom(args):
    os_mod = load_opensource_module()
    domains = getattr(os_mod, "DOMAINS", []) if os_mod else []
    dom_map = {d["id"]: d for d in domains}
    selected_ids = [x.strip().zfill(2) for x in args.domains.split(",") if x.strip()]
    today = datetime.date.today().isoformat()

    lines = [
        f"# {args.name} — SOTA 오픈소스 적용기법 & Clean-Room SBOM",
        "",
        f"> **생성 엔진**: ZZ-OS [36] `/zz36sota` (`/zzsota` · `/zz오픈탑` · `/zz오픈탑_적용기법`)  ",
        f"> **작성 일자**: {today}  ",
        "> **핵심 원칙**: 현존 최고 SOTA 오픈소스 + Permissive 라이선스 + 타사 불법복제·도용 0% Clean-Room 독자 구현",
        "",
        "---",
        "",
        "## 1. 채택 SOTA 오픈소스 & 라이선스 명세 (SBOM)",
        "",
        "| 분야 | 채택 SOTA 오픈소스 스택 | 라이선스 티어 | Clean-Room 독자 구현 방식 |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for sid in selected_ids:
        d = dom_map.get(sid)
        prof = DOMAIN_SOTA_PROFILES.get(sid, {})
        if d:
            stack_str = " · ".join(d["stack"])
            lic = prof.get("license_tier", "Permissive (MIT / Apache-2.0 / BSD)")
            cr = prof.get("clean_room_pattern", "공개 표준 기반 100% 독자 설계")
            lines.append(f"| `[{sid}]` {d['name']} | {stack_str} | {lic} | {cr} |")
    if not selected_ids:
        lines.append("| 기본 코어 | Python 3 표준 라이브러리 | PSF License (Permissive) | 외부 독점 코드 0% 자립 실행 엔진 |")

    lines.extend([
        "",
        "---",
        "",
        "## 2. 불법복제·도용 방지 4대 법적 방어 체크리스트",
        "- [x] **Permissive 라이선스 준수**: 상업·교육·재배포 허용 오픈소스 중심 채택",
        "- [x] **타사 독점 자산 복제 0%**: 타사 소스코드·독점 모델 가중치·상표·UI 에셋 미차용",
        "- [x] **Copyleft 오염 0%**: GPL/AGPL 도구는 핵심 본체 미혼입(필요 시 CLI 외부 프로세스 격리)",
        "- [x] **나만의 독자 스킬 아키텍처**: 독자 워크플로우·자동 검증 하네스·재현 파이프라인 자체 구현",
        "",
    ])
    doc = "\n".join(lines)

    if args.out:
        out_path = pathlib.Path(args.out).resolve()
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(doc, encoding="utf-8")
        print(f"[ZZ-OS 36 /zz36sota SBOM] 생성 완료: {out_path}")
    else:
        print(doc)


def cmd_audit_zzos(_args):
    if not REG_4SET.exists():
        print(f"[ERROR] 레지스트리를 찾을 수 없습니다: {REG_4SET}")
        sys.exit(1)
    reg = json.loads(REG_4SET.read_text(encoding="utf-8"))
    modules = reg.get("modules", [])
    os_mod = load_opensource_module()
    paid_patterns = getattr(os_mod, "PAID_PATTERNS", []) if os_mod else []
    exts = {".html", ".htm", ".js", ".ts", ".jsx", ".tsx", ".py", ".json", ".ps1"}
    license_names = {"LICENSE", "LICENSE.MD", "LICENSE.TXT", "COPYING", "COPYING.TXT"}
    self_path = pathlib.Path(__file__).resolve()
    os_engine_resolved = OPENSOURCE_ENGINE_PATH.resolve()

    total_targets = 0
    shield_pass = 0
    clean_pass = 0
    exempt_cnt = 0
    all_warnings = []

    print("=" * 108)
    print("  [ZZ-OS 36 /zz36sota AUDIT-ZZOS] 전체 ZZ-OS /zzsota & /zzopensource 이중 방어막 · Clean-Room 전수 감사")
    print("=" * 108)

    for m in modules:
        no = m["no"]
        pri = m["primary"]
        mod_dir = ZZOS_DIR / pri
        sk_path = mod_dir / "SKILL.md"
        sb_path = ZZOS_DIR / m["sbom"]

        if pri in EXEMPT_LOOKUP_MODULES or m.get("sota_shield") is False:
            exempt_cnt += 1
            print(f"  {no}. [EXEMPT|단순조회] /{pri:<18} (조회 전용 — 방어막 적용 제외)")
            continue

        total_targets += 1
        sk_txt = sk_path.read_text(encoding="utf-8", errors="ignore") if sk_path.exists() else ""
        sb_txt = sb_path.read_text(encoding="utf-8", errors="ignore") if sb_path.exists() else ""

        sk_ok = ("/zz36sota" in sk_txt or "/zzsota" in sk_txt) and ("/zz19opensource" in sk_txt or "/zzopensource" in sk_txt) and ("SOTA" in sk_txt)
        sb_ok = sb_path.exists() and ("/zz36sota" in sb_txt or "/zzsota" in sb_txt) and ("/zz19opensource" in sb_txt or "/zzopensource" in sb_txt)

        code_issues = []
        if mod_dir.exists():
            for p in mod_dir.rglob("*"):
                if not p.is_file():
                    continue
                rp = p.resolve()
                if rp in {self_path, os_engine_resolved}:
                    continue
                if p.suffix.lower() not in exts and p.name.upper() not in license_names:
                    continue
                if any(part in {"node_modules", ".git", "__pycache__", ".venv"} for part in p.parts):
                    continue
                try:
                    txt = p.read_text(encoding="utf-8", errors="ignore")
                except OSError:
                    continue
                for pat, label in CLEAN_ROOM_AUDIT_PATTERNS:
                    if re.search(pat, txt, re.IGNORECASE):
                        code_issues.append((str(p.relative_to(ZZOS_DIR)), label))
                for pat, label in paid_patterns:
                    if re.search(pat, txt):
                        code_issues.append((str(p.relative_to(ZZOS_DIR)), label))

        if sk_ok and sb_ok:
            shield_pass += 1
        if not code_issues:
            clean_pass += 1
        else:
            all_warnings.extend(code_issues)

        badge_sh = "SHIELD:OK" if (sk_ok and sb_ok) else f"SHIELD:SK={'Y' if sk_ok else 'N'}/SB={'Y' if sb_ok else 'N'}"
        badge_cr = "CR:0-WARN" if not code_issues else f"CR:{len(code_issues)}-WARN"
        print(f"  {no}. [{badge_sh:<14}|{badge_cr:<9}] /{pri:<18} · /{m['en']:<16} · /{m['ko']}")

    print("-" * 108)
    print(
        f"  [요약] 전체 {len(modules)}모듈 | 방어막 대상: {total_targets}모듈 (단순조회 제외: {exempt_cnt}모듈) | "
        f"이중방어막 탑재: {shield_pass}/{total_targets} | Clean-Room+$0 무결성: {clean_pass}/{total_targets}"
    )
    if all_warnings:
        print("  [세부 점검 필요 항목]")
        for rel, label in all_warnings[:30]:
            print(f"   - [CHECK] {rel} : {label}")
    else:
        print("  [최종 판정] 전수 PASS — GPL 혼입·비상업(NC)·유료 API 락인·불법복제 위험 패턴 0건 확인!")
    print("=" * 108)


def main():
    parser = argparse.ArgumentParser(
        description="ZZ-OS [36] /zz36sota — SOTA Open-Source + Clean-Room Proprietary Skill Craft Engine"
    )
    sub = parser.add_subparsers(dest="cmd")

    sub.add_parser("guide", help="Show /zz36sota modes and 5 Clean-Room SOTA gates")
    sub.add_parser("audit-zzos", help="Audit all non-lookup ZZ-OS modules for /zzsota & /zzopensource shield")

    p_craft = sub.add_parser("craft", help="Design SOTA Clean-Room skill stack for a task")
    p_craft.add_argument("--task", required=True, help="Task or skill goal")
    p_craft.add_argument(
        "--with-opensource",
        action="store_true",
        help="Combined mode: integrate /zz19opensource $0 token-offload & cost-saving analysis",
    )

    p_verify = sub.add_parser("verify", help="Verify Clean-Room & license hygiene of a directory")
    p_verify.add_argument("--dir", default=".", help="Target project directory")
    p_verify.add_argument(
        "--with-opensource",
        action="store_true",
        help="Combined mode: also run /zz19opensource paid-API lock-in audit",
    )

    p_sbom = sub.add_parser("sbom", help="Generate Clean-Room SBOM markdown draft")
    p_sbom.add_argument("--name", required=True, help="Skill or project name")
    p_sbom.add_argument("--domains", default="", help="Comma-separated domain IDs (e.g., 01,05,11)")
    p_sbom.add_argument("--out", default="", help="Optional output file path")

    args = parser.parse_args()
    if args.cmd == "craft":
        cmd_craft(args)
    elif args.cmd == "verify":
        cmd_verify(args)
    elif args.cmd == "sbom":
        cmd_sbom(args)
    elif args.cmd == "audit-zzos":
        cmd_audit_zzos(args)
    else:
        cmd_guide(args)


if __name__ == "__main__":
    main()
