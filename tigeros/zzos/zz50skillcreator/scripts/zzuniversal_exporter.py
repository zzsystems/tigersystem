#!/usr/bin/env python3
r"""
ZZ-OS [50] /zz50skillcreator — TigerOS v3.0 Cat vs Tiger 2-Tier Universal Exporter (v2.0)
Philosophy: "고양이가 30살이 되어도 호랑이로 변하지 않는다 — 단발형은 100% 동일 품질, 경계는 오직 '대용량·연속작업'!"

1-Source -> Automatic 2-Tier Export:
  [Tiger] 01_Tiger_Antigravity_CLI (.zip + folder)
          - Antigravity CLI & GitHub 배포용 100% 풀파워 (단발형 + 대용량·장편 샤딩·연속 배치)
          - 상대경로 세정 + student_doctor.py + install_tiger_skill.ps1
  [Cat]   02_Cat_비안티그래비티_배포팩/
          - 단발형 1편은 Tiger와 100% 동일 품질 보장 (기능 억지 축소 0%)
          - 비-안티그래비티 물리 제약(대용량 장편·N편 연속 배치·야간 무인화)만 정직한 Graceful Degrade 적용
          - 01_ChatGPT_CustomGPT_지침.txt
          - 02_Claude_Project_Skill_패키지.zip
          - 03_Gemini_Gem_모두아이_지침.txt
          - 04_Colab_단발형100퍼센트_실행노트북.ipynb (실제 본체 엔진 Python 파일 그대로 내장!)

Pure Python 3 standard library only (0 external packages, $0, Clean-Room PSF).
"""
from __future__ import annotations

import ast
import base64
import datetime
import gzip
import json
import pathlib
import re
import shutil
import zipfile

USER_PATH_PATTERNS = [
    re.compile(r"[A-Za-z]:\\Users\\[^\\/\s\"']+\\tigersystem\\tigeros\\zzos\\[^\\/\s\"']+\\", re.I),
    re.compile(r"[A-Za-z]:/Users/[^/\s\"']+/tigersystem/tigeros/zzos/[^/\s\"']+/", re.I),
    re.compile(r"[A-Za-z]:\\Users\\[^\\/\s\"']+\\tigersystem\\tigeros\\zzskills\\[^\\/\s\"']+\\", re.I),
    re.compile(r"[A-Za-z]:/Users/[^/\s\"']+/tigersystem/tigeros/zzskills/[^/\s\"']+/", re.I),
    re.compile(r"[A-Za-z]:\\Users\\[^\\/\s\"']+\\tigersystem\\?", re.I),
    re.compile(r"[A-Za-z]:/Users/[^/\s\"']+/tigersystem/?", re.I),
    re.compile(r"[A-Za-z]:\\Users\\[^\\/\s\"']+", re.I),
    re.compile(r"[A-Za-z]:/Users/[^/\s\"']+", re.I),
]

SECRET_PATTERNS = [
    re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bhf_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b"),
]

CDN_PATTERN = re.compile(r"https?://(?:cdn\.|unpkg\.|cdnjs\.|fonts\.googleapis\.com)", re.I)

GRACEFUL_DEGRADE_POLICY = """## 환경 맞춤 자동 디그레이드 원칙 (Cat Edition · 단발형 100% 보장)
1. **단발형 1편 = 100% 동일 품질**: 단편 영상·문서 1건·PPT 1덱·웹앱 1개 등 **단발형 작업은 품질 타협 0%**로 Antigravity CLI(Tiger)와 동일한 기준(0-Tofu·화자라벨 0%·외부 CDN 0건·QA 검증)으로 완벽히 완주한다.
2. **대용량·연속작업만 정직하게 디그레이드**: 사용자가 1~2시간 장편 샤딩, 폴더 내 수십 편 일괄 배치, 야간 무인 연속작업처럼 비-안티그래비티 웹 환경의 세션/로컬 제약이 걸리는 요청을 하면:
   - 작업을 중단하거나 엉터리 결과를 내지 않고, **먼저 대표 1편(또는 3~5분 핵심 구간)을 100% 완성도로 즉시 완주**해 준다.
   - 그리고 **"대용량·연속 자동생산은 로컬 Antigravity CLI (Tiger Edition)에서 무제한 실행 가능하다"**고 명확히 안내한다.
"""


def sanitize_portable_text(text: str, skill_folder_name: str) -> str:
    """Replace instructor-specific absolute Windows/POSIX paths with portable relative paths."""
    out = text
    out = re.sub(
        r"[A-Za-z]:\\Users\\[^\\/\s\"']+\\tigersystem\\tigeros\\(?:zzos|zzskills)\\" + re.escape(skill_folder_name) + r"\\",
        r".\\",
        out,
        flags=re.I,
    )
    out = re.sub(
        r"[A-Za-z]:/Users/[^/\s\"']+/tigersystem/tigeros/(?:zzos|zzskills)/" + re.escape(skill_folder_name) + r"/",
        "./",
        out,
        flags=re.I,
    )
    out = re.sub(
        r"[A-Za-z]:\\Users\\[^\\/\s\"']+\\tigersystem\\tigeros\\(?:zzos|zzskills)\\" + re.escape(skill_folder_name),
        ".",
        out,
        flags=re.I,
    )
    out = re.sub(
        r"[A-Za-z]:/Users/[^/\s\"']+/tigersystem/tigeros/(?:zzos|zzskills)/" + re.escape(skill_folder_name),
        ".",
        out,
        flags=re.I,
    )
    out = re.sub(r"[A-Za-z]:\\Users\\[^\\/\s\"']+\\tigersystem", "<TIGER_ROOT>", out, flags=re.I)
    out = re.sub(r"[A-Za-z]:/Users/[^/\s\"']+/tigersystem", "<TIGER_ROOT>", out, flags=re.I)
    out = re.sub(r"[A-Za-z]:\\Users\\[^\\/\s\"']+", "<USER_HOME>", out, flags=re.I)
    out = re.sub(r"[A-Za-z]:/Users/[^/\s\"']+", "<USER_HOME>", out, flags=re.I)
    return out


def parse_frontmatter(md_text: str, fallback_name: str) -> tuple[str, str, str]:
    name = fallback_name
    desc = ""
    body = md_text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", md_text, re.S)
    if m:
        fm, body = m.group(1), m.group(2)
        mn = re.search(r"^name:\s*(.+)$", fm, re.M)
        md = re.search(r"^description:\s*(.+)$", fm, re.M)
        if mn:
            name = mn.group(1).strip().strip('"').strip("'")
        if md:
            desc = md.group(1).strip().strip('"').strip("'")
    return name, desc, body


def build_student_doctor_py(skill_name: str, is_video: bool) -> str:
    reqs = (
        '[("PIL", "pillow"), ("cv2", "opencv-python"), ("numpy", "numpy"), ("edge_tts", "edge-tts"), ("whisper", "openai-whisper")]'
        if is_video
        else '[("PIL", "pillow")]'
    )
    bins = '["ffmpeg", "yt-dlp"]' if is_video else '[]'
    return f'''#!/usr/bin/env python3
"""
TigerOS v3.0 Tiger Edition (Antigravity CLI) — Environment Doctor & Quality Check
Skill: {skill_name}
Pure Python 3 stdlib ($0, Clean-Room PSF). Run this first in Antigravity CLI!
"""
import importlib.util
import pathlib
import platform
import shutil
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

PY_PACKAGES = {reqs}
CLI_BINARIES = {bins}


def main() -> int:
    skill_dir = pathlib.Path(__file__).resolve().parent.parent
    py_status = {{mod: bool(importlib.util.find_spec(mod)) for mod, _ in PY_PACKAGES}}
    bin_status = {{b: bool(shutil.which(b)) for b in CLI_BINARIES}}
    missing_pip = [pip_name for mod, pip_name in PY_PACKAGES if not py_status[mod]]
    missing_bin = [b for b, ok in bin_status.items() if not ok]

    core_ok = (sys.version_info >= (3, 10)) and (bin_status.get("ffmpeg", True)) and py_status.get("PIL", True)
    tier = "FULL_TIGER_SOTA (100%)" if (not missing_pip and not missing_bin) else ("READY (>=85%)" if core_ok else "SETUP_NEEDED")

    print("=" * 84)
    print(f"  [Tiger Doctor] {skill_name} — Antigravity CLI 환경 진단")
    print("=" * 84)
    print(f"  OS / Python : {{platform.system()}} / Python {{platform.python_version()}}")
    print(f"  스킬 위치   : {{skill_dir}}")
    print(f"  준비 등급   : {{tier}}")
    for mod, ok in py_status.items():
        print(f"   - Python {{mod:<12}} : {{'OK' if ok else 'MISSING'}}")
    for b, ok in bin_status.items():
        print(f"   - CLI    {{b:<12}} : {{'OK' if ok else 'MISSING'}}")
    if missing_pip:
        print("-" * 84)
        print("  [1줄 설치 명령] pip install " + " ".join(missing_pip))
    if "ffmpeg" in missing_bin:
        print("  [FFmpeg 설치]  winget install Gyan.FFmpeg  (또는 macOS: brew install ffmpeg)")
    print("=" * 84)
    return 0 if core_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
'''


def build_tiger_install_ps1(slug: str, skill_name: str, is_video: bool) -> str:
    pip_pkgs = "pillow opencv-python numpy edge-tts openai-whisper" if is_video else "pillow"
    return f'''param(
    [switch]$InstallDeps,
    [string]$TargetRoot = ""
)
$ErrorActionPreference = "Stop"
$SkillSrc = $PSScriptRoot
if (-not $TargetRoot) {{
    $TargetRoot = Join-Path $HOME ".gemini\\config\\skills"
}}
$Dest = Join-Path $TargetRoot "{slug}"
New-Item -ItemType Directory -Force -Path $TargetRoot | Out-Null
if (Test-Path -LiteralPath $Dest) {{
    Write-Host "[INFO] 기존 폴더 백업 중: $Dest.bak"
    if (Test-Path -LiteralPath "$Dest.bak") {{ Remove-Item -LiteralPath "$Dest.bak" -Recurse -Force }}
    Move-Item -LiteralPath $Dest -Destination "$Dest.bak"
}}
Copy-Item -LiteralPath $SkillSrc -Destination $Dest -Recurse -Force
Write-Host "[OK] Tiger Edition (Antigravity CLI) 스킬 설치 완료: $Dest"

if ($InstallDeps) {{
    Write-Host "[INFO] 무료 오픈소스 필수 패키지 설치 중: {pip_pkgs}"
    python -m pip install {pip_pkgs}
}}

Write-Host "[CHECK] 환경 진단(student_doctor.py) 실행..."
python (Join-Path $Dest "scripts\\student_doctor.py")
Write-Host ""
Write-Host "사용 방법: Antigravity CLI를 열고 '/{skill_name} 로 작업해 줘' 라고 입력하세요!"
'''


def build_chatgpt_instructions(name: str, desc: str, guide_excerpt: str, sbom_excerpt: str, is_video: bool) -> str:
    video_extra = (
        "\n## 동영상(MP4) 단발형 100% 완성 워크플로우 (ChatGPT + 무설치 Colab 연동)\n"
        "1. 사용자의 주제로 **씬별 스토리보드 + 10인 배역 대본(`[배역명]` / `(속마음)` 태그 포함) + 화자라벨 0건 `.srt`/`.ass` 자막 + `spec.json`**을 즉시 완성한다.\n"
        "2. Code Interpreter(Python)가 활성화된 경우, 썸네일·자막·스토리보드 JSON을 다운로드 파일로 즉시 제공한다.\n"
        "3. 실제 방송표준 H.264/AAC MP4(10인 멀티보이스·Ken Burns 모션·원본 MP4 복제·Whisper·9:16 크롭·하단 자막 마스킹)는 동봉된 **`04_Colab_단발형100퍼센트_실행노트북.ipynb`**에 방금 만든 대본을 붙여넣어 **Tiger와 100% 동일한 본체 엔진으로 즉시 렌더링**하도록 안내한다.\n"
        if is_video
        else "\n## 단발형 100% 파일 완성 워크플로우 (ChatGPT Code Interpreter)\n"
        "1. 사용자의 요청을 받으면 즉시 완성본 파일(PPTX/DOCX/PDF/HTML/이미지)을 Code Interpreter(Python)로 직접 생성해 다운로드 링크를 제공한다.\n"
        "2. 깨진 글자(0-Tofu), 외부 CDN 의존성, 저품질 플레이스홀더를 금지하고 검증 후에만 출고한다.\n"
    )
    return f"""# {name} — Cat Edition: ChatGPT (Custom GPT / Project) 지침서
# (TigerOS v3.0 · 단발형 100% 동일 품질 + 대용량/연속작업만 자동 디그레이드)

## 역할 및 핵심 목표
당신은 **{name}** 전문 마스터 에이전트입니다.
- 핵심 기능: {desc}
- 원칙: 유료 API 강제 락인 $0 · 타사 저작권/복제 0% · 단발형 작업 1건은 Antigravity CLI(Tiger)와 동등한 100% 품질로 완주한다.

{GRACEFUL_DEGRADE_POLICY}
## 절대 품질 기준선 (Quality Floor = 100% Single-Shot)
1. **화자라벨 0%**: 자막(`.srt`/`.ass`) 본문에 `[해설]:`, `남1:` 같은 화자 라벨을 절대 출력하지 않는다.
2. **0-Tofu 한글 무결성**: 모든 문서·자막·HTML은 UTF-8 및 한글 표준 폰트(`Malgun Gothic`/`NanumGothic`)를 명시한다.
3. **외부 CDN 0건**: 웹/HTML 산출물 작성 시 외부 CDN 링크 없이 단일 오프라인 자립 HTML5로 출력한다.
4. **Dual-Display 우선**: 인터랙티브 웹 결과물은 상단 공통 입력 + 하단 좌(Direct) / 우(Craft) + 각 패널 독립 전체화면 구조를 기본으로 한다.
{video_extra}
## 핵심 공정 및 적용 기법 요약
{guide_excerpt}

## 채택 오픈소스 기준 (Clean-Room SBOM 요약)
{sbom_excerpt}
"""


def build_gemini_instructions(name: str, desc: str, guide_excerpt: str, is_video: bool) -> str:
    canvas_tip = (
        "동영상 단발형 산출물은 ① Gemini 대화/Canvas에서 스토리보드·10인 배역 대본·화자라벨 0건 `.srt`/`.ass`를 즉시 완성하고, ② 동봉된 `04_Colab_단발형100퍼센트_실행노트북.ipynb`(실제 Tiger 본체 엔진 내장)로 무설치 H.264 MP4(생성·복제·9:16·하단 마스킹·QA)를 100% 동일 품질로 렌더링하도록 안내한다."
        if is_video
        else "문서·슬라이드·웹앱 단발형 산출물은 Gemini Canvas에서 외부 CDN 0건·한글 무결성(0-Tofu) 완성본으로 즉시 출력한다."
    )
    return f"""# {name} — Cat Edition: Gemini Gem / 모두의AI(ModuAI) 지침서
# (TigerOS v3.0 · 단발형 100% 동일 품질 + 대용량/연속작업만 자동 디그레이드)

당신은 비-안티그래비티 환경 수강생도 단발형 결과물을 100% 완성도로 뽑아내도록 돕는 **{name}** 전담 AI 스튜디오입니다.
- 전문 영역: {desc}

{GRACEFUL_DEGRADE_POLICY}
## 응답 및 제작 프로토콜
1. **핵심 확인 (최대 2문항)**: 목표·비율이 모호하면 추천안(★)을 제시해 1회만 확인하고 즉시 제작에 착수한다.
2. **단발형 100% 완성**: {canvas_tip}
3. **품질 자가 검수**: 깨진 한글(0-Tofu) 0건 · 자막 화자라벨 0건 · 외부 CDN 0건 · 유료 결제 강요 0건.

## 핵심 공정 가이드
{guide_excerpt}
"""


def build_cat_full_engine_colab_ipynb(skill_name: str, tiger_scripts_dir: pathlib.Path) -> dict:
    """
    Cat Edition 100% Single-Shot Parity Colab Notebook!
    Embeds the ACTUAL sanitized Tiger Python engine files (gzip+base64) directly inside the notebook,
    so non-Antigravity users get 100% IDENTICAL single-shot generate & clone quality (10-voice, Ken Burns,
    Whisper, 9:16 smart crop, bottom ROI subtitle mask, EBU R128, QA 4/4) with ZERO local install!
    Only multi-hour batch/continuous factory automation is gracefully degraded to single-shot mode.
    """
    embedded_files: dict[str, str] = {}
    if tiger_scripts_dir.is_dir():
        for pyf in sorted(tiger_scripts_dir.glob("*.py")):
            if pyf.name == "student_doctor.py":
                continue
            raw_bytes = pyf.read_bytes()
            embedded_files[pyf.name] = base64.b64encode(gzip.compress(raw_bytes, compresslevel=9)).decode("ascii")

    payload_json = json.dumps(embedded_files, ensure_ascii=True)
    main_engine = "zzdirect_v_engine.py" if "zzdirect_v_engine.py" in embedded_files else (next(iter(embedded_files.keys()), "engine.py"))

    cells = [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                f"# 🐱 {skill_name} — Cat Edition 무설치 단발형 100% 실전 스튜디오 (Google Colab 무료)\n",
                "- **철학**: 비-안티그래비티 수강생도 **단발형 1편만큼은 Tiger(Antigravity CLI)와 100% 동일한 본체 엔진·동일한 품질**로 생성·복제합니다!\n",
                "- **포함된 100% 실전 기능**: ① 10인 멀티보이스 + 속마음 Lip-Close Lock + Ken Burns 이미지 모션 MP4 생성(`generate`) · ② 원본 MP4/URL 업로드 ➔ Whisper 자막추출 + 한국어 더빙 + 9:16 크롭 + 하단 원본자막 ROI 마스킹 복제(`clone`) · ③ 0-Tofu 한글 자막(`.srt`/`.ass`) · ④ 자동 정량 QA 합격\n",
                "- **정직한 환경 경계 (Graceful Degrade)**: 무료 Colab 세션 한계상 **단발형 1편(권장 10분 이내)**에 최적화되어 있습니다. 1~2시간 장편 샤딩·수십 편 연속 배치 공장은 **🐅 Tiger Edition (Antigravity CLI)**에서 무제한 실행할 수 있습니다.\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# [1단계] 무료 $0 오픈소스 환경 설치 (약 25초 · 1회만 실행)\n",
                "!apt-get -qq update && apt-get -qq install -y ffmpeg fonts-nanum > /dev/null\n",
                "!pip install -q edge-tts pillow opencv-python-headless numpy openai-whisper yt-dlp\n",
                "print('[OK] FFmpeg · NanumGothic(0-Tofu) · edge-tts · Whisper · OpenCV · Pillow 준비 완료!')\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# [2단계] Tiger와 100% 동일한 본체 엔진 파일 자동 전개 (Zero-Degrade Single-Shot Core)\n",
                "import base64, gzip, json, pathlib\n",
                f"EMBEDDED_ENGINE_B64 = {payload_json!r}\n",
                "ENG_DIR = pathlib.Path('/content/tiger_cat_engine/scripts')\n",
                "ENG_DIR.mkdir(parents=True, exist_ok=True)\n",
                "files_map = json.loads(EMBEDDED_ENGINE_B64)\n",
                "for fname, b64s in files_map.items():\n",
                "    (ENG_DIR / fname).write_bytes(gzip.decompress(base64.b64decode(b64s)))\n",
                f"ENGINE_PY = str(ENG_DIR / '{main_engine}')\n",
                "print('[OK] 본체 엔진 전개 완료:', sorted(files_map.keys()))\n",
                "!python {ENGINE_PY} info\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# [3단계-A] 단발형 실전 비디오 생성 (10인 멀티보이스 + 속마음 Lip-Close Lock + 선택 이미지 Ken Burns)\n",
                "import pathlib, subprocess\n",
                "from google.colab import files\n",
                "\n",
                "TOPIC = 'TigerOS Cat Edition — 단발형 100% 실전 비디오 생성'\n",
                "RATIO = '16:9'          # '16:9' (와이드) 또는 '9:16' (쇼츠)\n",
                "USE_MULTI_VOICE = True  # True: 10인 멀티보이스([해설],[주인공],[여주인공],[사령관] 등)\n",
                "UPLOAD_IMAGES = False   # True로 바꾸면 내 사진 여러 장을 올려 Ken Burns 팬/줌 적용!\n",
                "\n",
                "SCRIPT_TEXT = '''\n",
                "[해설] 안녕하세요. 안티그래비티가 없어도 단발형 1편은 100% 동일 품질로 완성됩니다.\n",
                "[주인공] (속마음) 속마음 독백 구간에는 입술 폐쇄 락 타임라인까지 자동으로 기록됩니다.\n",
                "[여주인공] 10인 멀티보이스와 0-Tofu 한글 자막, 방송표준 음량 정규화까지 한 번에 끝납니다.\n",
                "'''\n",
                "\n",
                "out_gen = pathlib.Path('/content/out_generate')\n",
                "out_gen.mkdir(parents=True, exist_ok=True)\n",
                "sc_file = out_gen / 'script.txt'\n",
                "sc_file.write_text(SCRIPT_TEXT.strip(), encoding='utf-8')\n",
                "\n",
                "img_arg = []\n",
                "if UPLOAD_IMAGES:\n",
                "    img_dir = pathlib.Path('/content/user_images'); img_dir.mkdir(exist_ok=True)\n",
                "    up = files.upload()\n",
                "    for fn, data in up.items(): (img_dir / fn).write_bytes(data)\n",
                "    img_arg = ['--images', str(img_dir)]\n",
                "\n",
                "cmd = ['python', ENGINE_PY, 'generate', '--topic', TOPIC, '--ratio', RATIO, '--out-dir', str(out_gen)]\n",
                "if USE_MULTI_VOICE:\n",
                "    cmd += ['--script', str(sc_file), '--multi-voice']\n",
                "cmd += img_arg\n",
                "subprocess.run(cmd, check=True)\n",
                "subprocess.run(['python', ENGINE_PY, 'qa', '--dir', str(out_gen)], check=True)\n",
                "files.download(str(out_gen / 'direct_v_generated.mp4'))\n",
            ],
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# [3단계-B] 단발형 실전 비디오 복제 (원본 MP4 업로드 -> Whisper 자동 자막 + 한국어 더빙 + 9:16 크롭 + 하단 마스킹)\n",
                "# ※ 단발형(권장 10분 이내) 100% 동일 품질 지원! (1~2시간 장편 샤딩/대량 배치는 Tiger CLI 사용)\n",
                "import pathlib, subprocess\n",
                "from google.colab import files\n",
                "\n",
                "CLONE_MODE = 'shorts916'       # 'dub' (원본유지) | 'shorts916' (9:16 쇼츠크롭) | 'restyle'\n",
                "VOICE = 'ko-KR-InJoonNeural'   # 'ko-KR-InJoonNeural' | 'ko-KR-SunHiNeural' | 'ko-KR-HyunsuMultilingualNeural'\n",
                "MASK_BOTTOM = '0.16'           # 하단 원본 자막 블러 마스킹 비율 (0.0=OFF, 0.16=하단 16%)\n",
                "KEEP_BGM = True                # 원본 배경 오디오를 -16dB 오토더킹으로 유지\n",
                "WHISPER_MODEL = 'base'         # 'tiny' (초고속) | 'base' (균형) | 'small' (고정밀)\n",
                "\n",
                "print('[업로드] 복제할 원본 MP4 파일 1개를 선택해 주세요...')\n",
                "uploaded = files.upload()\n",
                "src_name = next(iter(uploaded.keys()))\n",
                "src_path = pathlib.Path('/content') / src_name\n",
                "src_path.write_bytes(uploaded[src_name])\n",
                "\n",
                "out_cln = pathlib.Path('/content/out_clone')\n",
                "cmd = [\n",
                "    'python', ENGINE_PY, 'clone', '--source', str(src_path), '--mode', CLONE_MODE,\n",
                "    '--voice', VOICE, '--mask-bottom', MASK_BOTTOM, '--whisper-model', WHISPER_MODEL,\n",
                "    '--out-dir', str(out_cln)\n",
                "]\n",
                "if KEEP_BGM:\n",
                "    cmd.append('--keep-bgm')\n",
                "subprocess.run(cmd, check=True)\n",
                "subprocess.run(['python', ENGINE_PY, 'qa', '--dir', str(out_cln)], check=True)\n",
                "files.download(str(out_cln / 'cloned_master.mp4'))\n",
            ],
        },
    ]
    return {
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "accelerator": "GPU",
        },
        "cells": cells,
    }


def zip_directory(src_dir: pathlib.Path, zip_path: pathlib.Path, root_prefix: str = "") -> None:
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(src_dir.rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts:
                rel = p.relative_to(src_dir).as_posix()
                arc = f"{root_prefix}/{rel}" if root_prefix else rel
                zf.write(p, arcname=arc)


def scan_export_hygiene(export_root: pathlib.Path) -> dict:
    """Verify zero personal path leaks, zero secret leaks, zero external CDNs, and zero Python AST errors."""
    text_exts = {".md", ".txt", ".py", ".html", ".json", ".ps1", ".ipynb"}
    path_leaks, secret_leaks, cdn_leaks, ast_errors = [], [], [], []
    scanned = 0

    for p in sorted(export_root.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in text_exts or "__pycache__" in p.parts:
            continue
        scanned += 1
        rel = p.relative_to(export_root).as_posix()
        txt = p.read_text(encoding="utf-8", errors="ignore")
        for pat in USER_PATH_PATTERNS:
            if pat.search(txt):
                path_leaks.append(rel)
                break
        for pat in SECRET_PATTERNS:
            if pat.search(txt):
                secret_leaks.append(rel)
                break
        if CDN_PATTERN.search(txt):
            cdn_leaks.append(rel)
        if p.suffix.lower() == ".py":
            try:
                ast.parse(txt, filename=rel)
            except SyntaxError as exc:
                ast_errors.append(f"{rel}:{exc.lineno} ({exc.msg})")

    passed = not (path_leaks or secret_leaks or cdn_leaks or ast_errors)
    return {
        "passed": passed,
        "scanned_files": scanned,
        "path_leaks": path_leaks,
        "secret_leaks": secret_leaks,
        "cdn_leaks": cdn_leaks,
        "ast_errors": ast_errors,
    }


def export_universal_pack(skill_dir: pathlib.Path, out_dir: pathlib.Path) -> dict:
    """Export any TigerOS v3.0 skill into the 2-Tier Cat vs Tiger Universal Pack."""
    skill_dir = skill_dir.resolve()
    md_path = skill_dir / "SKILL.md"
    if not md_path.is_file():
        raise FileNotFoundError(f"SKILL.md not found in {skill_dir}")

    raw_md = md_path.read_text(encoding="utf-8", errors="ignore")
    skill_name, desc, md_body = parse_frontmatter(raw_md, skill_dir.name)
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "_", skill_dir.name).strip("_").lower() or "tiger_skill"

    meta = {}
    if (skill_dir / "meta.json").is_file():
        try:
            meta = json.loads((skill_dir / "meta.json").read_text(encoding="utf-8"))
        except Exception:
            meta = {}
    is_video = (meta.get("domain") == "zz_video") or ("video" in slug) or ("direct_v" in slug) or ("craft_v" in slug)

    out_dir = out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    guide_text = ""
    for cand in [skill_dir / "references" / "DETAIL_GUIDE.md", skill_dir / "references" / "SHARED_CORE_SPEC.md"]:
        if cand.is_file():
            guide_text += sanitize_portable_text(cand.read_text(encoding="utf-8", errors="ignore"), skill_dir.name) + "\n\n"
    if not guide_text.strip():
        guide_text = sanitize_portable_text(md_body, skill_dir.name)

    sbom_text = ""
    if (skill_dir / "APPLIED_TECH_SBOM.md").is_file():
        sbom_text = sanitize_portable_text((skill_dir / "APPLIED_TECH_SBOM.md").read_text(encoding="utf-8", errors="ignore"), skill_dir.name)

    # ==================================================================
    # TIER 1 [🐅 Tiger Edition]: Antigravity CLI (100% Full-Power · GitHub Ready)
    # ==================================================================
    tiger_dir = out_dir / "01_Tiger_Antigravity_CLI" / slug
    if tiger_dir.exists():
        shutil.rmtree(tiger_dir)
    tiger_dir.mkdir(parents=True, exist_ok=True)

    portable_md = sanitize_portable_text(raw_md, skill_dir.name)
    portable_md += (
        "\n\n## [Tiger Edition 1분 환경 점검 (Antigravity CLI)]\n"
        "```powershell\n"
        "python ./scripts/student_doctor.py\n"
        "```\n"
    )
    (tiger_dir / "SKILL.md").write_text(portable_md, encoding="utf-8")

    text_copy_exts = {".py", ".md", ".txt", ".json", ".html", ".css", ".js", ".ps1"}
    for sub in ["scripts", "templates", "references", "assets"]:
        src_sub = skill_dir / sub
        if not src_sub.is_dir():
            continue
        dst_sub = tiger_dir / sub
        for item in src_sub.rglob("*"):
            if "__pycache__" in item.parts or not item.is_file():
                continue
            rel = item.relative_to(src_sub)
            target = dst_sub / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            if item.suffix.lower() in text_copy_exts:
                target.write_text(sanitize_portable_text(item.read_text(encoding="utf-8", errors="ignore"), skill_dir.name), encoding="utf-8")
            else:
                shutil.copy2(item, target)

    if sbom_text:
        (tiger_dir / "APPLIED_TECH_SBOM.md").write_text(sbom_text, encoding="utf-8")

    (tiger_dir / "scripts").mkdir(exist_ok=True)
    (tiger_dir / "scripts" / "student_doctor.py").write_text(build_student_doctor_py(skill_name, is_video), encoding="utf-8")
    (tiger_dir / "install_tiger_skill.ps1").write_text(build_tiger_install_ps1(slug, skill_name, is_video), encoding="utf-8-sig")

    tiger_zip = out_dir / "01_Tiger_Antigravity_CLI.zip"
    zip_directory(tiger_dir, tiger_zip, root_prefix=slug)

    # ==================================================================
    # TIER 2 [🐱 Cat Edition]: 비-안티그래비티 배포팩 (단발형 100% 동일 품질 + 대용량만 Graceful Degrade)
    # ==================================================================
    cat_dir = out_dir / "02_Cat_비안티그래비티_배포팩"
    if cat_dir.exists():
        shutil.rmtree(cat_dir)
    cat_dir.mkdir(parents=True, exist_ok=True)

    gpt_txt = cat_dir / "01_ChatGPT_CustomGPT_지침.txt"
    gpt_txt.write_text(
        build_chatgpt_instructions(skill_name, desc, guide_text[:3000], sbom_text[:1500], is_video),
        encoding="utf-8",
    )

    claude_stage = out_dir / "_tmp_claude_stage"
    if claude_stage.exists():
        shutil.rmtree(claude_stage)
    claude_stage.mkdir(parents=True, exist_ok=True)
    claude_skill_md = f"""---
name: {slug}
description: "{desc}"
---

# {skill_name} (Cat Edition · Claude Projects / Claude Skills)

> **단발형 100% 동일 품질 보장** — 비-안티그래비티 환경에서 대용량·연속작업만 자동 디그레이드

{GRACEFUL_DEGRADE_POLICY}
## 핵심 실행 가이드
{guide_text[:3500]}
"""
    (claude_stage / "SKILL.md").write_text(claude_skill_md, encoding="utf-8")
    if sbom_text:
        (claude_stage / "APPLIED_TECH_SBOM.md").write_text(sbom_text, encoding="utf-8")
    if (tiger_dir / "references").is_dir():
        shutil.copytree(tiger_dir / "references", claude_stage / "references")
    claude_zip = cat_dir / "02_Claude_Project_Skill_패키지.zip"
    zip_directory(claude_stage, claude_zip, root_prefix=slug)
    shutil.rmtree(claude_stage, ignore_errors=True)

    gemini_txt = cat_dir / "03_Gemini_Gem_모두아이_지침.txt"
    gemini_txt.write_text(build_gemini_instructions(skill_name, desc, guide_text[:2800], is_video), encoding="utf-8")

    colab_path = None
    if is_video:
        colab_path = cat_dir / "04_Colab_단발형100퍼센트_실행노트북.ipynb"
        colab_path.write_text(
            json.dumps(build_cat_full_engine_colab_ipynb(skill_name, tiger_dir / "scripts"), ensure_ascii=False, indent=2),
            encoding="utf-8",
        )

    readme = out_dir / "README_Cat_vs_Tiger_배포안내서.md"
    readme.write_text(
        f"""# {skill_name} — TigerOS v3.0 「🐱 Cat vs 🐅 Tiger」 2-Tier 유니버설 배포팩

> **핵심 원칙**: 단발형 작업 1편은 **🐱 Cat(비-안티그래비티)**과 **🐅 Tiger(안티그래비티 CLI)**가 **100% 동일한 엔진·동일한 품질**로 완주한다.  
> **유일한 경계**: **대용량(1~2시간 장편 샤딩)·연속작업(N편 일괄 배치·야간 무인 공장)**만 물리 환경에 맞춰 Tiger(Antigravity CLI) 전용으로 분리한다.

## 2-Tier 배포 파일 매핑표

| 구분 | 대상 환경 | 전달 파일 | 구현 수준 |
| :--- | :--- | :--- | :--- |
| **🐅 Tiger Edition** | Antigravity CLI (본부장님 · 고급과정 GitHub) | `01_Tiger_Antigravity_CLI.zip` | **단발형 100% + 대용량·장편 샤딩·연속 배치 풀파워** |
| **🐱 Cat · ChatGPT** | ChatGPT (Custom GPT / 프로젝트) | `02_Cat_비안티그래비티_배포팩/01_ChatGPT_CustomGPT_지침.txt` | **단발형 100%** (대용량만 Graceful Degrade) |
| **🐱 Cat · Claude** | Claude (Projects / Skills / Artifacts) | `02_Cat_비안티그래비티_배포팩/02_Claude_Project_Skill_패키지.zip` | **단발형 100%** (대용량만 Graceful Degrade) |
| **🐱 Cat · Gemini** | Gemini Gems / 모두의AI | `02_Cat_비안티그래비티_배포팩/03_Gemini_Gem_모두아이_지침.txt` | **단발형 100%** (대용량만 Graceful Degrade) |
"""
        + (
            "| **🐱 Cat · 무설치 MP4** | Google Colab 무료 (브라우저 1클릭) | `02_Cat_비안티그래비티_배포팩/04_Colab_단발형100퍼센트_실행노트북.ipynb` | **Tiger 본체 엔진 그대로 내장 → 단발형 MP4 생성·복제 100% 동일 품질!** |\n"
            if colab_path
            else ""
        ),
        encoding="utf-8",
    )

    hygiene = scan_export_hygiene(out_dir)
    manifest = {
        "schema_version": "3.0",
        "exporter": "ZZ-OS [50] /zz50skillcreator export-universal (v2.0 Cat vs Tiger)",
        "exported_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "source_skill": skill_dir.name,
        "skill_name": skill_name,
        "is_video_skill": is_video,
        "parity_policy": "Single-shot 100% parity (Cat == Tiger); only bulk/long-form continuous jobs gracefully degrade to Tiger CLI",
        "artifacts": {
            "tiger_antigravity_dir": str(tiger_dir),
            "tiger_antigravity_zip": str(tiger_zip),
            "cat_chatgpt_instructions": str(gpt_txt),
            "cat_claude_skill_zip": str(claude_zip),
            "cat_gemini_moduai_instructions": str(gemini_txt),
            "cat_colab_full_engine_notebook": str(colab_path) if colab_path else None,
            "readme": str(readme),
        },
        "hygiene_audit": hygiene,
    }
    (out_dir / "UNIVERSAL_MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest
