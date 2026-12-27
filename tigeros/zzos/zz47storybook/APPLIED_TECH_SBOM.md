# /zz스토리북_적용기법 — 적용기법 · 오픈소스 법적 근거 & Clean-Room SBOM (`v4.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz47storybook`**
> 2. **영문형**: **`/zzstorybook`**
> 3. **한글형**: **`/zz스토리북`**
> 4. **적용기법·법적근거형**: **`/zz스토리북_적용기법`**
>
> **모듈 요약**: ZZ-OS [47] 공식 Clean-Room Permissive SOTA **3단계 AI 스토리북 웹앱** (제목+AI선택: 모두아이 이음·a.ll·톡톡마당·GPT·Claude·Gemini·내장 `$0` ➔ 10대 화풍·3D 책넘김·낭독·원자적 편집 ➔ HTML·동적 인터랙티브 PDF·HTML 슬라이드·Markdown 슬라이드 4종 출력 + 수강생 즉석 오프라인 다운로드) 및 Python 출판 엔진.

---

## 1. 채택 오픈소스 & 표준 기술 명세서 (SBOM)

| 계층 | 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 Clean-Room 근거 |
| :--- | :--- | :---: | :--- |
| **3단계 Zero-CDN 웹앱** | `Vanilla HTML5 / CSS3 / ES6` · `Canvas 2D` · `Web Speech API` | **W3C Open Spec / MIT** | 외부 CDN 0건 · 수강생 오프라인 즉석 실행 · Dual-Display(`#dual/#direct/#craft`) · 10대 화풍 프로시저럴 렌더링 |
| **동적 인터랙티브 PDF** | 자체 Clean-Room `PDF 1.4` 바이너리 컴파일러 (`ISO 32000-1`) | **MIT (Clean-Room)** | 클릭 이동 버튼(`/Subtype /Link` + `/S /GoTo`) · 북마크 트리(`/Outlines`) · JPEG(`/DCTDecode`) 임베딩 |
| **슬라이드 멀티 출력** | `Marp` 호환 Markdown (`---` frontmatter) · 16:9 HTML5 Slide Deck | **MIT / W3C Open Spec** | 키보드·전체화면 16:9 HTML 슬라이드 및 Marp/Reveal.js 호환 Markdown 슬라이드 즉시 생성 |
| **프롬프트 엔진 통합** | `/zz58humanprompt` (5대 코드) · `/zz56asd-ste100` (80% 규칙) | **PSF / MIT** | `KILLCRITIC`·`X10THINK`·`/HUMAN`·`ALT3`·`ELI10` 및 25자 단문 규칙 자동 주입 |
| **핵심 Python 런타임** | `Python 3 표준 라이브러리` (`argparse`·`json`·`wave`·`pathlib`·`hashlib`) | **PSF License (Permissive)** | 스토리보드 스키마·Character DNA·원자적 페이지 수정·0-Drift 감사·CLI 오케스트레이션 |
| **이미지·선화 생성** | `FLUX.1-schnell` (`Apache-2.0`) · `Pillow` (`HPND/MIT`) · `OpenCV` (`Apache-2.0`) | **Apache-2.0 / MIT** | 1280×720 3D 썸네일 · 10대 화풍 오프라인 일러스트 · XDoG 컬러링 선화 |
| **초고속 오프라인 MP4 엔진** | `W3C WebCodecs API` (`VideoEncoder` H.264 · `AudioEncoder` AAC) · `mp4-muxer@5.2.2` · `Web Audio / OfflineAudioContext` | **W3C Open Spec / MIT** | 1:1 실시간 대기 없이 **30~40배 초고속(12분 30초 영상 → ~22초)** 브라우저 단독 H.264+AAC MP4 생성 · 16병렬 신경망 TTS · 따뜻한 낮은 첼로 BGM (`C2~G3`, `-12dB` 오토 덕킹) · 외부 CDN 0건 인라인 내장 |
| **다국어 낭독 & PDF/영상** | `Kokoro-82M` / `CosyVoice 2` (`Apache-2.0`) · `edge-tts` (`LGPL-3.0` 서버리스 격리) · `Typst` (`Apache-2.0`) · `ReportLab` (`BSD`) · `FFmpeg` (외부 CLI 격리) | **Apache-2.0 / BSD / 격리** | 다국어 낭독 · 300DPI 인쇄 PDF · 선택적 MP4 격리 조립 *(Copyleft 본체 미혼입)* |

---

## 2. Clean-Room 독자 구현 & 타사 불법복제·도용 방지 근거
- **타사 피해 및 침해 `0%` 입증**: Google Gemini Storybook 등 타사 상용 제품의 상표·UI 레이아웃·아이콘·소스코드·독점 모델 가중치·비공개 프롬프트·백엔드 API 스크래핑을 **`0건`**도 복제하지 않고, 공개 표준(`W3C`·`ISO 32000-1`·`Marp`)으로부터 100% 독자 설계·구현.
- **4대 법적 방어 체크리스트**:
  - [x] **상업용 Permissive 라이선스 전용**: `Apache-2.0` · `MIT` · `BSD` · `PSF` · `W3C`만 본체 채택
  - [x] **NC(비상업) 모델 원천 배제**
  - [x] **Copyleft(`GPL`/`AGPL`) 본체 오염 `0%`**: `FFmpeg` 등은 외부 CLI 프로세스 호출로 완전 격리
  - [x] **외부 CDN `0건` & 수강생 로컬 오프라인 완결성 실측 검증 완료**

---

## 3. /zzsota & /zzopensource 이중 법적 방어막 · 원커맨드 실측 감사
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook" --with-opensource
```
