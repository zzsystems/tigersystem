---
name: zz31nanobanana3
description: "ZZ-OS [31] 공식 $0 SOTA 오픈소스 나노바나나3 동등·초월 이미지/레이어/SVG 스튜디오 v2.0(/zz31nanobanana3 · /zznanobanana3 · /zz나노바나나3). 무료 요금제 수강생도 쿼터 걱정 0%로 사용 가능한 3단 $0 아키텍처(① 무료 Google Colab T4 FLUX.1-schnell NF4 / Z-Image-Turbo GPU 터널 + /gpu/edit ② Colab 없이 10초 연결 Hugging Face 무료 FLUX.1-schnell 프리셋 ③ 로컬 CPU/ONNX 네이티브 RGBA 누끼·4-Layer 자동분해&배경복원·OCR 라이브 <text> SVG·하드마스크 0% 픽셀락·HEX 리컬러·Dense 3종맵·2K/4K/8K 업스케일·PSD/PPTX/SVG/PNG 4종 내보내기)를 즉시 실행·배포한다. [4조1셋트: /zz31nanobanana3 · /zznanobanana3 · /zz나노바나나3 · /zz나노바나나3_적용기법]"
---

# /zz31nanobanana3 (= /zznanobanana3 · /zz나노바나나3) — `$0` SOTA 오픈소스 스튜디오 (`v2.0 강의용 완전체`)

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

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource 동등·초월 품질 규격
- **적용 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`) — **단독·합동 실행 완전 호환**
- **동등·초월 품질 보증 (`G1 · SOTA ≥ Parity`)**: 저품질 타협 `0%` — 상용·기존 도구 대비 **동등 또는 동등 이상(`≥100%`)의 기술·모델·성능·출력 품질**을 기본 기준선으로 유지한다.
- **비용 `$0`·토큰 최소화 (`G2 · Open-Source First`)**: 유료 API 강제 락인 `0%` — 허용적(Permissive) SOTA 오픈소스와 로컬·결정론 스크립트 오프로드(`85~100%`)를 최우선 적용한다. *(유료 에셋은 기본 `$0` 버전을 훼손하지 않는 선택적 플러그인 슬롯으로만 분리)*
- **불법복제·도용 시비 `0%` (`G3 · Clean-Room 5중 방어`)**:
  1. 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋·비공개 프롬프트 복제 **`0건`**
  2. 공개 표준(`W3C`·`ISO`·`POSIX`·`SPDX`) 및 기능 명세로부터 **100% Clean-Room 독자 설계·구현**
  3. 상업·교육·재배포 허용 **Permissive 라이선스(`MIT`·`Apache-2.0`·`BSD`·`PSF`·`ISC`·`OFL`)** 전용 채택
  4. 강제 전파형 Copyleft(`GPL`/`AGPL`) 핵심 본체 미혼입 *(필요 시 외부 CLI 프로세스 호출로 완전 격리)*
  5. 본 모듈의 [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md) 및 아래 원커맨드 실측 감사로 언제든 법적 무결성 즉시 입증:
     ```powershell
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz31nanobanana3" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz31nanobanana3`** (번호형) · **`/zznanobanana3`** (영문형) · **`/zz나노바나나3`** (한글형) · **`/zz나노바나나3_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz나노바나나3_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
