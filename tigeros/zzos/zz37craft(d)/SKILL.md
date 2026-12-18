---
name: zz37craft(d)
description: "ZZ-OS [37] 공식 전통 장인 방식 최고급 디자인·드로잉·이미지 마스터 엔진(/zz37craft(d) · /zzcraft(d) · /zz장인정신(d) · /zz장인정신(d)_적용기법). 디자인(Design)·드로잉(Drawing)·실사/일러스트/벡터/레이어 편집 전 영역을 7단계 결정론 파이프라인과 /zzsota & /zzopensource 최정상 $0 오픈소스 풀스택으로 구축하여 상용 최고급 AI 이미지·그래픽 도구(Flow·Nano Banana 3·ImageFX·Photoshop·Illustrator 등)와 동등하거나 상회(>=100%)하는 결과물을 불법복제 시비 0% Clean-Room으로 생산한다. [4조1셋트: /zz37craft(d) · /zzcraft(d) · /zz장인정신(d) · /zz장인정신(d)_적용기법]"
---

# /zz37craft(d) (= /zzcraft(d) · /zz장인정신(d) · /zz장인정신(d)_적용기법) — 전통 장인 디자인·드로잉·이미지 마스터 엔진 (`v1.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz37craft(d)`**
> - **영문형**: **`/zzcraft(d)`**
> - **한글형**: **`/zz장인정신(d)`**
> - **적용기법·법적근거형**: **`/zz장인정신(d)_적용기법`**
> - **영역 정의 (`d`)**: Design(디자인) · Drawing(드로잉·작도) · Image Drawing(실사·일러스트·아트워크) · Vector(벡터·인포그래픽) · Layer/Photo Editing(정밀 레이어·픽셀 편집) 총괄
> - **품질 목표선**: 상용 최고급 AI 생성·그래픽 도구(Flow · Nano Banana 3 · ImageFX · Photoshop · Illustrator 등) 대비 **동등 또는 상회(`≥100%`)하는 프로덕션 완제품 수준**
> - **스카이다이브 트랙과의 명확한 구분**:
>   - **`/zz23direct(d)`** = 초고속 실시간 캔버스 스케치·시안·즉흥 개입 (비율 1~2)
>   - **`/zz37craft(d)`** = **7단계 전통 장인 결정론 마스터 파이프라인** (비율 10 · 주력 실무 생산 엔진)
> - **자립 실행 엔진**: `./scripts/zzcraft_d_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*

---

## 1. 전통 장인 7단계 결정론 디자인·드로잉 파이프라인 (Zero-Shortcut Craft)

```text
[Stage 1] 기획·아트디렉션·SOW 고정 (/zz11sow) — 용도·해상도(2K/4K/8K·300DPI)·화풍·금지선 DESIGN_SPEC.json 확정
    │
[Stage 2] 구도·그리드·정본 캐릭터/팔레트 설계 — 황금비/타이포 그리드 좌표·HEX 팔레트·ControlNet 가이드맵 고정
    │
[Stage 3] Tier-1 $0 SOTA 생성 (Flow·Nano Banana 3·ImageFX 동등·초월) — FLUX.1-schnell·Z-Image-Turbo·ControlNet·IP-Adapter
    │
[Stage 4] Photoshop 동등·초월 정밀 픽셀·레이어 외과 편집 — SAM 2/BiRefNet RGBA 누끼·4-Layer 배경복원·하드마스크 0% 픽셀락·CIE-Lab/HSV 휘도보존 리컬러·2중 접지 그림자·Real-ESRGAN 4K/8K
    │
[Stage 5] Illustrator 동등·초월 정밀 벡터·타이포 작도 — 코드 SVG·VTracer 클린 벡터화·Rough.js·OFL 한글 라이브 <text> (0-Tofu)
    │
[Stage 6] 5종 무손실 프로덕션 멀티포맷 출고 — RGBA PNG(300DPI) · Layered SVG · 네이티브 .PSD · 수정가능 .PPTX · 벡터 PDF
    │
[Stage 7] 장인 전수 정량·시각 QA & 봉인 — PNG IHDR/RGBA·SVG/PSD/PPTX 자동 실측 + 컨택트시트 육안 감사 + /zz36sota verify + /zz12dod 성적서
```

---

## 2. 6대 영역 최고급 `$0` SOTA 오픈소스 풀스택 (상용 도구 동등·초월 대응표)

| 영역 | 벤치마크 대상 수준 | 채택 `$0` SOTA Permissive 오픈소스 스택 | 라이선스 |
| :--- | :--- | :--- | :---: |
| **1. AI 실사·아트·일러스트 생성** | Flow · ImageFX · Nano Banana 3 | `FLUX.1-schnell` · `Tongyi-MAI/Z-Image-Turbo` · `SDXL-Turbo` · `diffusers`+`bitsandbytes(NF4)` (+ `/zz31nanobanana3` · `/zz32modalzero` GPU) | **Apache-2.0 / MIT** |
| **2. 구도·캐릭터 100% 일관 제어** | 멀티컷 캐릭터·포즈·화풍 고정 | `ControlNet` (Canny·Depth·Lineart·Pose) · `IP-Adapter` · 정본 레퍼런스 시드/프롬프트 고정 | **Apache-2.0 / MIT** |
| **3. 정밀 누끼·4-Layer·픽셀 외과편집** | Photoshop 고급 레이어·마스크 | `SAM 2` · `BiRefNet`/`rembg` · `LaMa`/`OpenCV Inpaint` · **하드마스크 0% 픽셀락** · CIE-Lab/HSV 휘도보존 리컬러 · 물리 접지 2중 그림자 | **Apache-2.0 / MIT** |
| **4. 초해상도·색보정·마스터링** | 상업 인쇄 300-DPI · 4K/8K | `Real-ESRGAN` · `SwinIR` · `Pillow`/`OpenCV` 국소 환경조명 색온도 조화(`Ambient Grading`) | **BSD-3 / Apache-2.0** |
| **5. 정밀 벡터·타이포·인포그래픽** | Illustrator 벡터·편집 디자인 | 코드 기반 `SVG` · `VTracer`(클린 다색 벡터화) · `Rough.js` · `RapidOCR(ONNX)` 라이브 `<text>` · `Noto/Pretendard` 한글 폰트 · `Typst`/`CairoSVG` | **MIT / Apache-2.0 / OFL** |
| **6. 5종 프로덕션 출고·자동 QA** | 디자인 스튜디오 최종 납품 | `RGBA PNG` · `Layered SVG` · `psd-tools`(`.PSD`) · `python-pptx`(`.PPTX`) · 벡터 `PDF` + `zzcraft_d_engine.py qa` 정량 실측 | **MIT / PSF** |

- **선택적 하이브리드 플러그인 슬롯**: 기본 `$0` SOTA 오픈소스 파이프라인을 100% 자립 유지하되, 본부장님이 보유한 상용 고화질 원본(Flow·ImageFX·Nano Banana 3 등)을 입력하면 Stage 4~7 정밀 레이어·벡터·업스케일·5종 출고·QA 공정에 무손실 결합 가능.

---

## 3. 절대 품질 금지선 (Craftsman Iron Rules)
1. **강제 화풍 왜곡 `0%`**: 한국 수채·잉크·벡터·도면 요청 시 AI가 마음대로 사진풍으로 뭉개지 않도록 6대 화풍 프리셋과 네거티브 제약을 코드로 고정한다.
2. **하드마스크 오차 `0` & 입간판 합성 `0건`**: 부분 수정 시 비마스크 픽셀 최대 오차 `0`을 수학적으로 보증하며, 어색한 컷아웃(입간판) 대신 물리 접지 2중 그림자 + 환경조명 조화를 강제한다.
3. **한글 깨짐(`0-Tofu`) & 텍스트 겹침 `0건`**: 모든 텍스트는 `OFL` 한글 폰트 기반 라이브 `<text>` 또는 고해상도 벡터 렌더링 후 실제 출력 이미지 육안 검수를 통과해야 납품한다.
4. **무덮어쓰기 & 실측 QA 필수**: 모든 산출물은 `result/[001]~[999]` 자동 채번 저장하며, `zzcraft_d_engine.py qa` 실측 및 `/zz12dod` 합격 없이 완료 선언을 금지한다.

---

## 4. 호출 즉시 실행 프로토콜

```powershell
# 1) 전통 장인 7단계 디자인·드로잉 마스터 공정 및 /zz23direct(d) 대비 안내 (기본 실행)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zzcraft_d_engine.py"

# 2) 6대 영역 최고급 $0 SOTA 오픈소스 풀스택 & 라이선스 매트릭스 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zzcraft_d_engine.py" stack

# 3) 작업 목표 -> 7단계 장인 설계 명세서(DESIGN_SPEC.json) 자동 생성 (Zero-Overwrite)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zzcraft_d_engine.py" plan `
  --task "4K 상업 포스터 및 레이어 분리 PSD·SVG 제작" `
  --style "editorial_illustration" `
  --formats "png,svg,psd,pptx" `
  --dir "<대상폴더>"

# 4) 산출물 폴더 정량 QA 실측 (PNG 실제 해상도·RGBA 채널·SVG viewBox/<text>·PSD 8BPS·PPTX 무결성)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zzcraft_d_engine.py" qa --dir "<산출물폴더>"

# 5) /zz36sota & /zz19opensource 이중 방어막 Clean-Room + $0 무결성 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zzcraft_d_engine.py" audit --dir "<대상폴더>"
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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz37craft(d)`** (번호형) · **`/zzcraft(d)`** (영문형) · **`/zz장인정신(d)`** (한글형) · **`/zz장인정신(d)_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz장인정신(d)_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
