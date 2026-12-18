---
name: zz19opensource
description: "ZZ-OS [19] 공식 SOTA 오픈소스 최우선·토큰 최소화·결과 극대화 엔진(/zz19opensource · /zzopensource · /zz오픈소스). 딥마인드·글로벌 최정상 연구진의 Tier-1 딥러닝·3D/VR·월드모델·음성·영상·문서 오픈소스와 로컬/무료 GPU 파이프라인을 최우선 적용하여 유료 API 과금($0)과 LLM 토큰 소모를 최소화하고 상업용 최상급 품질을 극대화한다. [4조1셋트: /zz19opensource · /zzopensource · /zz오픈소스 · /zz오픈소스_적용기법]"
---

# /zz19opensource (= /zzopensource · /zz오픈소스) — SOTA 오픈소스 최우선 · 토큰 최소화 · 결과 극대화 엔진 (`v2.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz19opensource`**
> - **영문형**: **`/zzopensource`**
> - **한글형**: **`/zz오픈소스`** *(통용 별칭: `/zz오픈우선`, `/zz무료우선`)*
> - **자립 실행 엔진**: `./scripts/zzopensource_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*

---

## 1. 절대 철학 (Anti-Low-Quality & Tier-1 SOTA Open-Source First)
1. **저품질 타협 0% (No Cheap Shortcuts)**:
   - "무료니까 대충" 하는 저품질 우회를 엄격히 배격하고, **Google DeepMind · Hugging Face · Meta AI · PyTorch · Three.js 등 세계 최정상 SOTA 오픈소스** 자체를 1순위로 적용해 **상업용 Tier-1 품질**을 달성한다.
2. **토큰 다이어트 & 결정론적 오프로드 (85~100% 로컬·오픈소스 처리)**:
   - 대량 파싱·변환·영상/음성 합성·3D/VR 렌더링·집계는 LLM 토큰이 아닌 **Python/CLI/오픈소스 엔진 스크립트 1회 작성 후 로컬·브라우저 실행**으로 오프로드한다.
   - LLM 프리미엄 토큰은 **고차원 아키텍처 설계·핵심 코드·최종 검수(0~15%)**에만 핀포인트 투입한다.
3. **강사·수강생 100% 재현성 & 하이브리드 에스컬레이션 게이트**:
   - 무료/프로 요금제 사용자 누구나 `$0`로 100% 따라할 수 있는 자립 스택을 기본선으로 구축한다.
   - 오픈소스로 대체 불가능한 핵심 구간이나 유료 구독 자산(예: Google AI Ultra Project Genie/Veo)이 있을 경우, 기본 `$0` 버전을 깨뜨리지 않는 **선택적 플러그인·드래그&드롭 슬롯**으로만 결합한다.

---

## 2. 11대 분야 SOTA 오픈소스 최우선 매트릭스

| 분야 | 1순위 SOTA 오픈소스 / 로컬·무료 GPU 엔진 | 비용·토큰 절감 효과 |
| :--- | :--- | :--- |
| **1. 3D/VR · 월드모델** | `Three.js` + `WebXR`, `GaussianSplats3D`, `SuperSplat`, `HY-World 2.0`, `Matrix-Game 4.0`, `WorldGen`, `Web Audio 3D HRTF` | Genie 4 종량제(`~$0.10/초`) 대비 `$0` · 60fps 무제한 VR |
| **2. 음성 인식 (ASR)** | `faster-whisper` (`Whisper large-v3-turbo`), `WhisperX` | API 과금 `$0` · 0.00ms 음소 정밀 정렬 |
| **3. 음성 합성 (TTS)** | `edge-tts`, `F5-TTS`, `CosyVoice 2`, `Kokoro`, `XTTS-v2` | 다중 성우·감정 제어 `$0` 무제한 |
| **4. 영상 · 립싱크 · 모션** | `MuseTalk 1.5`, `LivePortrait`, `Wan2.1/2.2`, `FFmpeg`, `OpenCV`, `Remotion` (+ Colab T4) | 85% 구간 `$0` 대량생산 |
| **5. 문서 · PDF · HWPX** | `PyMuPDF(fitz)`, `Docling`, `Marker`, `PaddleOCR`, `python-docx`, `lxml` | 레이아웃 Zero-Drift · 토큰 95% 절감 |
| **6. 비전 · 객체 · 세그멘테이션** | `SAM 2`, `YOLO11`, `rembg`, `Pillow`, `InsightFace(ArcFace)` | 100% 로컬 정량 측정 · `$0` |
| **7. 로컬 LLM · 임베딩 · RAG** | `Gemma 3`, `Qwen 2.5/3`, `BGE-M3`, `FAISS`, `SQLite FTS5` (`Ollama`/`vLLM`) | 대량 분류·임베딩 토큰 0 소모 |
| **8. 데이터 · ML · 시각화** | `DuckDB`, `Polars`, `PyTorch`, `LightGBM`, `scikit-learn`, `ECharts`/`Plotly` | 초고속 로컬 연산 · 0-토큰 분석 |
| **9. 3D CAD · 전자도면** | `CadQuery`, `OpenSCAD`, `Blender CLI`, `KiCad CLI`, `Trimesh`, `Rhino Python` | 정밀 공학 모델 자동 생성 |
| **10. 웹앱 · 무료 배포** | `Vite`/`React`/단일 HTML, `Tailwind CSS`, `Vercel Hobby($0)`, `GitHub Pages` | 동시접속 무제한 `$0` 배포 |
| **11. 이미지 생성 · 레이어 스튜디오 (`/zz나노바나나3`)** | `FLUX.1-schnell` (HF 무료/Colab 4-bit NF4), `Z-Image-Turbo`, `SDXL-Turbo`, `diffusers`+`bitsandbytes`, `OpenCV`(Inpaint·GrabCut·CIE-Lab), `RapidOCR`(ONNX `<text>` SVG), `psd-tools`(`.PSD`), `python-pptx`(`.PPTX`), `FastAPI`+`cloudflared` | 무료 수강생 쿼터 0% · `$0` 생성·4-Layer·PSD/PPTX 완결 |

---

## 3. 호출 즉시 실행 프로토콜

```powershell
# 1) 11대 분야 SOTA 오픈소스 전체 매트릭스 조회
python "<본_스킬폴더>\scripts\zzopensource_engine.py" matrix

# 2) 작업 목표 분석 -> [A] 오픈소스 85~100% vs [B] LLM 0~15% 자동 라우팅 & $0 스택 추천
python "<본_스킬폴더>\scripts\zzopensource_engine.py" route --task "둥근 원반 3D VR 시뮬레이션과 음성 안내 구축"

# 3) 키워드별 SOTA 오픈소스 즉시 검색
python "<본_스킬폴더>\scripts\zzopensource_engine.py" search --query "vr"

# 4) 프로젝트 폴더 내 유료 API 종속 여부 및 $0 자립도 감사
python "<본_스킬폴더>\scripts\zzopensource_engine.py" audit --dir "<대상폴더>"

# 5) [/zzsota + /zzopensource 합동 실행] /zz36sota(/zz오픈탑) Clean-Room SOTA 설계·감사 동시 연동
python "<본_스킬폴더>\scripts\zzopensource_engine.py" route --task "둥근 원반 3D VR 시뮬레이션과 음성 안내 구축" --with-sota
python "<본_스킬폴더>\scripts\zzopensource_engine.py" audit --dir "<대상폴더>" --with-sota
```

---

## 4. `/zz36sota` (`/zzsota` · `/zz오픈탑`) 단독 · 합동 실행 규칙
- **`/zzopensource` 단독**: 본 모듈(ZZ-OS [19])의 11대 분야 `$0` 오픈소스 매트릭스·토큰 최소화·유료 API 감사만 독립 실행.
- **`/zzsota` 단독**: ZZ-OS [36] `/zz36sota`의 현존 최고 SOTA 선정·Clean-Room 불법복제 0% 방어·나만의 스킬 기법화·SBOM 발행을 독립 실행.
- **`/zzsota + /zzopensource` 합동**: `/zzopensource`의 `$0` 토큰 오프로드(85~100%)·유료 API 감사와 `/zzsota`의 최정상 SOTA Clean-Room 스킬 기법화·라이선스 검증·SBOM 증빙을 통합 파이프라인으로 동시 실행 (`--with-sota` 또는 `--with-opensource`).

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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz19opensource" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz19opensource`** (번호형) · **`/zzopensource`** (영문형) · **`/zz오픈소스`** (한글형) · **`/zz오픈소스_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz오픈소스_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
