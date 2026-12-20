# /zz스토리북_적용기법 — 적용기법 · 오픈소스 법적 근거 & Clean-Room SBOM

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz47storybook`**
> 2. **영문형**: **`/zzstorybook`**
> 3. **한글형**: **`/zz스토리북`**
> 4. **적용기법·법적근거형**: **`/zz스토리북_적용기법`**
>
> **모듈 요약**: ZZ-OS [47] 공식 Clean-Room Permissive SOTA 인터랙티브 그림동화책·지식스토리북 생성·웹스튜디오·다중출판 엔진. 타사 상용 스토리북 서비스에 대한 피해·침해 `0%`를 철저히 준수하며 상업 이용이 자유로운 Permissive 오픈소스(`Apache-2.0` · `MIT` · `BSD` · `PSF`)와 3단 `$0` GPU 자동 폴백 아키텍처로 완결한다.

---

## 1. 채택 오픈소스 & 표준 기술 명세서 (SBOM)

| 계층 | 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 Clean-Room 근거 |
| :--- | :--- | :---: | :--- |
| **핵심 런타임** | `Python 3 표준 라이브러리` (`argparse`·`json`·`wave`·`pathlib`·`hashlib`·`urllib`) | **PSF License (Permissive)** | 스토리보드 스키마·Character DNA·원자적 페이지 수정·0-Drift 감사·CLI 오케스트레이션 |
| **스토리 기획 LLM** | `Qwen 2.5 / Qwen 3` (`Ollama` / `Modal` 어댑터) + 오프라인 결정론 블루프린트 | **Apache-2.0 / MIT** | 구조화 JSON 스토리보드·4단계 어휘 레벨러·한/영 이중언어 각색·Kid-Safe 가드 |
| **이미지 생성 (Tier 1/2)** | `Tongyi-MAI/Z-Image-Turbo` (Modal L40S) · `FLUX.1-schnell` (HF/Colab) · `diffusers` · `transformers` | **Apache-2.0 (상업 허용)** | Modal Scale-to-Zero L40S 및 HF/Colab GPU 일러스트 생성 *(비상업 NC 모델 배제)* |
| **로컬 화풍·선화 (Tier 3)** | `Pillow` · `OpenCV (opencv-python)` · `NumPy` | **HPND/MIT · Apache-2.0 · BSD-3** | 10대 화풍 오프라인 일러스트·참조 사진/그림 팔레트 추출·XDoG/Canny 인쇄용 컬러링북 선화 |
| **다국어 낭독 TTS** | `Kokoro-82M` · `CosyVoice 2` (Modal) · `Piper TTS` · OS Native SAPI | **Apache-2.0 · MIT · OS API** | 한/영 다국어 페이지별 낭독 + 문장 단위 카라오케 싱크 큐 *(상업 약관 이슈 도구 본체 배제)* |
| **웹 스튜디오 & 리더** | `FastAPI` · `Uvicorn` · `Pydantic` · Vanilla HTML5/CSS3/ES6 | **MIT · BSD · W3C Open Spec** | 3D 책넘김 인터랙티브 웹북·단일 페이지 수정 UI·외부 CDN 0건 자립 HTML 동화책 |
| **인쇄용 PDF 출판** | `Typst` (1순위) · `ReportLab` (폴백) | **Apache-2.0 · BSD** | 300DPI 제본·인쇄용 PDF 및 컬러링 활동지 PDF *(AGPL PDF 라이브러리 본체 미사용)* |
| **동영상 동화책 (선택)** | `FFmpeg` (**외부 CLI 서브프로세스 완전 격리**) | **외부 CLI 격리** | 본체 코드 링크 `0%` · 선택적 읽어주는 MP4 동영상 동화책 조립 |

---

## 2. Clean-Room 독자 구현 & 타사 불법복제·도용 방지 근거
- **타사 피해 및 침해 `0%` 입증**: Google Gemini Storybook 등 타사 상용 제품의 상표·UI 레이아웃·아이콘·소스코드·독점 모델 가중치·비공개 프롬프트·백엔드 API 스크래핑을 단 **`0건`**도 사용하지 않고, 보편적 그림책 출판 기능 명세로부터 100% 독자 설계·구현.
- **4대 법적 방어 체크리스트**:
  - [x] **상업용 Permissive 라이선스 전용**: `Apache-2.0` · `MIT` · `BSD` · `PSF` · `W3C`만 본체 채택
  - [x] **NC(비상업) 모델 원천 배제**: 상업 배포 시 법적 위험이 있는 비상업 가중치 미혼입
  - [x] **Copyleft(`GPL`/`AGPL`) 본체 오염 `0%`**: `FFmpeg` 등은 외부 CLI 프로세스 호출로 완전 격리
  - [x] **투명한 SBOM 및 원커맨드 검증**: 아래 명령으로 언제든 무결성 재검증 가능

---

## 3. /zzsota & /zzopensource 이중 법적 방어막 · 원커맨드 실측 감사
- **연동 방어 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`)
- **원커맨드 감사 명령**:
  ```powershell
  python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz47storybook" --with-opensource
  ```
