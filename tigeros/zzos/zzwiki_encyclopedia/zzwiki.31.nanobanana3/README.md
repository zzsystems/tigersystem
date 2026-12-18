# 📖 `/zzwiki.31.nanobanana3` — ZZ-OS `[31]` `/zz31nanobanana3` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.30.brainstorming`](../zzwiki.30.brainstorming/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.32.modalzero`](../zzwiki.32.modalzero/README.md)  
> [원본 SKILL.md](../../zz31nanobanana3/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz31nanobanana3/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.31.nanobanana3`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 3) 특화 스튜디오 · 감사 · SOTA 방어막 (`30 ~ 36`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [31] 공식 $0 SOTA 오픈소스 나노바나나3 동등·초월 이미지/레이어/SVG 스튜디오 v2.0(/zz31nanobanana3 · /zznanobanana3 · /zz나노바나나3). 무료 요금제 수강생도 쿼터 걱정 0%로 사용 가능한 3단 $0 아키텍처(① 무료 Google Colab T4 FLUX.1-schnell NF4 / Z-Image-Turbo GPU 터널 + /gpu/edit ② Colab 없이 10초 연결 Hugging Face 무료 FLUX.1-schnell 프리셋 ③ 로컬 CPU/ONNX 네이티브 RGBA 누끼·4-Layer 자동분해&배경복원·OCR 라이브 <text> SVG·하드마스크 0% 픽셀락·HEX 리컬러·Dense 3종맵·2K/4K/8K 업스케일·PSD/PPTX/SVG/PNG 4종 내보내기)를 즉시 실행·배포한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz31nanobanana3`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zznanobanana3`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz나노바나나3`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz나노바나나3_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zznanobanana3 <원하는 작업 내용>` 또는 `/zz나노바나나3 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zznanobanana3 + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz31nanobanana3\scripts\zznanobanana3_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz31nanobanana3" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준**: **`/zz31nanobanana3`** · **`/zznanobanana3`** · **`/zz나노바나나3`**  
> **마스터 보관소**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz31nanobanana3`  
> **강의 교안(무료 수강생용 60분 커리큘럼)**: [LECTURE_GUIDE_FREE_TIER.md](./LECTURE_GUIDE_FREE_TIER.md)

---

## 0. 무료 요금제 수강생 절대 헌법 (`/zz19opensource` 직결)
- **무료·하위 요금제 수강생은 Antigravity 내장 이미지 생성 쿼터가 매우 적으므로**, 강의 및 실전 작업 시 유료/제한 쿼터에 의존하지 말고 본 스튜디오의 **3단 `$0` 오픈소스 엔진**을 최우선 가동한다:
  1. **Track 1 (가장 강력 · 무제한 무료 GPU)**: 동봉된 [zz_nanobanana3_colab_gpu_server.ipynb](./app/zz_nanobanana3_colab_gpu_server.ipynb)를 무료 Google Colab(T4 GPU 15GB)에서 실행 → **`FLUX.1-schnell (4-bit NF4)` / `Tongyi-MAI/Z-Image-Turbo`** 생성 + `/gpu/edit` 인페인팅
  2. **Track 2 (가장 간편 · Colab 없이 10초 연결)**: 상단 **[⚡ 무료 GPU 브리지 설정] → [⚡ HF FLUX.1 프리셋 채우기]** → 무료 Hugging Face 토큰(`hf_...`) 1개 입력 → **[🔍 연결 테스트]** 통과 즉시 저사양 노트북에서도 `FLUX.1-schnell` 생성
  3. **Track 3 (완전 오프라인 CPU `$0` 무제한)**: 외부 GPU 없이도 로컬에서 **RGBA 누끼 · 4-Layer 분해&배경복원 · 하드마스크 0% 픽셀락 · HEX 리컬러 · 라이브 `<text>` SVG · 2K/4K/8K 업스케일 · 네이티브 `.PSD`/`.PPTX` 내보내기** 100% 무제한 실행

---

## 1. 핵심 역량 (`v2.0` — Nano Banana 3 동등 + `+α` 초월)
1. **6대 화풍 프리셋 (강제 사진풍 왜곡 0%)**: 자동 · 한국 수채·잉크 일러스트(실사 오인 0%) · 상업 실사 · 그래픽노블 만화 · 은염 흑백 역사화보 · 미니멀 벡터
2. **네이티브 투명 RGBA 누끼 & 생성 즉시 투명화**: `background_mode=transparent` 선택 시 AI 생성 직후 로컬 `rembg`/GrabCut 자동 누끼 적용
3. **4-Layer 자동 분해 & 가려진 배경 복원**: 배경(OpenCV Inpaint) · 피사체(RGBA) · 그래픽 강조 · **OCR 라이브 `<text>` (`RapidOCR ONNX`)**
4. **진정한 하드마스크 0% 픽셀 잠금**: 비마스크 픽셀 최대 오차 `0` 수학적 보장 + HEX 컬러 정밀 교체(CIE-Lab 명암 보존) + Colab `/gpu/edit` 연동
5. **레이어드 SVG + 라이브 `<text>`** · **Dense Perception 3종 맵** · **2K/4K/8K 업스케일**
6. **`+α` 초월 4종 프로덕션 내보내기**: `RGBA PNG` · `Layered SVG` · **네이티브 `.PSD`** · **수정가능 `.PPTX`** → `result/[001]~[999]` 자동 채번 저장

---

## 2. 호출 즉시 실행 프로토콜

```powershell
# 1) 현재 작업 폴더 대상으로 zz나노바나나3 v2.0 로컬 웹 스튜디오 즉시 기동 (http://127.0.0.1:7860)
python "<본_스킬폴더>\scripts\zznanobanana3_engine.py" serve --dir "<대상폴더>" --port 7860

# 2) 대상 폴더의 result/[NNN]_zz31nanobanana3_studio/에 독립 실행 패키지(.bat + Colab v2.0 노트북 포함) 배포
python "<본_스킬폴더>\scripts\zznanobanana3_engine.py" generate --dir "<대상폴더>"

# 3) 마스터 앱 SHA-256 무결성 조회
python "<본_스킬폴더>\scripts\zznanobanana3_engine.py" info
```

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `FLUX.1-schnell (HF 무료 / Colab 4-bit NF4) · Tongyi-MAI/Z-Image-Turbo` | **Apache-2.0** | 유료 API·내장 쿼터 0% 독립 SOTA 이미지 생성 및 인페인팅 |
| `diffusers · transformers · bitsandbytes (NF4) · PyTorch` | **Apache-2.0 / MIT / BSD-3** | 무료 Colab T4 15GB VRAM 4-bit 양자화 구동 |
| `OpenCV · rembg · Pillow · RapidOCR(ONNX) · psd-tools · python-pptx` | **Apache-2.0 / MIT** | RGBA 누끼·4-Layer 분해·배경복원·하드마스크 0% 픽셀락·.PSD/.PPTX 내보내기 |
| `FastAPI · Uvicorn · httpx · cloudflared` | **MIT / BSD / Apache-2.0** | 로컬 웹 스튜디오 및 $0 무료 GPU 터널 브리지 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz나노바나나3_적용기법` (APPLIED_TECH_SBOM.md)](../../zz31nanobanana3/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 31 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [31] `/zz31nanobanana3` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 31 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-31-001"
> ```
