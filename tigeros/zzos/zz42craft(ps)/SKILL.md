---
name: zz42craft(ps)
description: "ZZ-OS [42] 공식 전통 장인 방식 최고급 PPT 슬라이드·프레젠테이션 마스터 엔진(/zz42craft(ps) · /zzcraft(ps) · /zz장인정신(ps) · /zz장인정신(ps)_적용기법). PowerPoint 기반 100% 수정가능 네이티브 PPTX·DOCX 교안·PDF Slide·HTML Slide 전 영역을 7단계 결정론 파이프라인과 /zzsota & /zzopensource 최정상 $0 오픈소스 풀스택으로 제작하여 텍스트 겹침 0건·전수 시각 QA·불법복제 시비 0% Clean-Room 최고급 발표 덱을 생산한다. [4조1셋트: /zz42craft(ps) · /zzcraft(ps) · /zz장인정신(ps) · /zz장인정신(ps)_적용기법]"
---

# /zz42craft(ps) (= /zzcraft(ps) · /zz장인정신(ps) · /zz장인정신(ps)_적용기법) — 전통 장인 PPT 슬라이드 마스터 엔진 (`v1.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz42craft(ps)`**
> - **영문형**: **`/zzcraft(ps)`**
> - **한글형**: **`/zz장인정신(ps)`**
> - **적용기법·법적근거형**: **`/zz장인정신(ps)_적용기법`**
> - **영역 정의 (`ps`)**: PowerPoint 기반 100% 수정가능 네이티브 `.PPTX` 슬라이드 + 포괄 멀티포맷(`DOCX PPT` 핸드아웃/교안 · `PDF Slide` 배포본 · `HTML Slide` Marp/Reveal.js/동적 HTML 덱 · 발표자 노트/내레이션/트랜지션 OOXML 강화) 총괄
> - **스카이다이브 트랙과의 명확한 구분**:
>   - **`/zz28direct(ps)`** = 실시간 슬라이드 초안·즉석 레이아웃·빠른 스케치 (비율 1~2)
>   - **`/zz42craft(ps)`** = **7단계 전통 장인 결정론 PPT 슬라이드 마스터 파이프라인** (비율 10 · 주력 프로덕션 · 필요 시 `/zz28direct(ps)` 초안을 `DESIGN.md`/`BUSINESS_DNA.md` 기반 40~80장 네이티브 완제품으로 승격)
> - **자립 실행 엔진**: `./scripts/zzcraft_ps_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*

---

## 1. 전통 장인 7단계 결정론 PPT 슬라이드 파이프라인 (Zero-Overlap Deck Craft)

```text
[Stage 1] 발표 기획·DNA·SOW 고정 (/zz11sow) — 청중·16:9 규격·장수·DESIGN.md/BUSINESS_DNA.md 색·폰트·그리드 SLIDE_SPEC.json 확정
    │
[Stage 2] 스토리라인·와이어프레임·데이터 JSON — 1슬라이드 1메시지(Action Title)·시각60%:텍스트40%·레이아웃 타입별 DECK_OUTLINE.json 고정
    │
[Stage 3] 300-DPI 데이터 차트 & 장인 비주얼 에셋 — Matplotlib 300-DPI/ECharts 투명 차트 + /zz37craft(d) 일관 화풍 일러스트·다이어그램
    │
[Stage 4] 4대 슬라이드 포맷 결정론 빌드 — python-pptx 네이티브 .PPTX(100% 수정가능 개체) · OOXML 노트/내레이션 · PDF Slide · HTML Slide · DOCX 교안
    │
[Stage 5] 타이포그래피·여백·정렬·오버플로우 차단 — OFL 한글 폰트(본문 >=14pt) · 경계 침범/텍스트 겹침 0건 · 슬라이드 마스터 통일
    │
[Stage 6] 장인 전수 정량·시각 QA — zzcraft_ps_engine.py qa(PPTX 16:9·XML·노트·미디어·과밀경고·0-Tofu) + 전수 슬라이드 PNG 컨택트시트 육안 검수
    │
[Stage 7] 멀티포맷 출고 & 봉인 — result/[001]~[999] (PPTX + PDF Slide + HTML Slide + DOCX 교안) + /zz36sota verify + /zz12dod 성적서
```

---

## 2. 6대 영역 최고급 `$0` SOTA 오픈소스 풀스택 (상업·공공·강의 최고급 덱 기준)

| 영역 | 장인 품질 기준 | 채택 `$0` SOTA Permissive 오픈소스 스택 | 라이선스 |
| :--- | :--- | :--- | :---: |
| **1. 네이티브 PowerPoint (`.PPTX`)** | 100% 수정가능 텍스트·도형·표·차트 (이미지 통짜 금지) | `python-pptx` · `lxml` (ECMA-376 PresentationML/DrawingML 직결) | **MIT / BSD-3** |
| **2. OOXML 발표자 노트·음성·전환** | 기존 레이아웃 유지하며 노트·내레이션·자동전환 삽입 | `lxml` + `zipfile` OOXML 직결 강화 · `edge-tts`/`Kokoro` 오디오 | **BSD-3 / MIT / Apache-2.0** |
| **3. 300-DPI 차트·도해·비주얼** | 수치 100% 연동 고선명 차트 & 통일 화풍 그래픽 | `Matplotlib 300-DPI` · `ECharts` · `Pillow` · `/zz37craft(d)` 벡터/일러스트 | **PSF / Apache-2.0 / MIT** |
| **4. PDF Slide · HTML Slide** | 16:9 인쇄/배포 PDF & 라이브 인터랙티브 HTML 덱 | `Typst` (16:9 슬라이드 PDF) · `Marp` · `Reveal.js` · `LibreOffice CLI`(격리) | **Apache-2.0 / MIT / CLI격리** |
| **5. DOCX PPT 유인물·교안** | 발표 덱과 1:1 동기화된 인쇄용 교안·스크립트 | `python-docx` · `Noto Sans KR` / `Pretendard` / `NanumSquare` | **MIT / SIL OFL 1.1** |
| **6. 전수 정량·시각 QA 하네스** | 겹침·잘림·과밀·`0-Tofu` `0건` 수학적+육안 실측 | `zzcraft_ps_engine.py qa` (PPTX XML/노트/과밀 자동 실측) + 슬라이드 PNG 육안 감사 | **PSF (Python stdlib)** |

- **연계 실전 자산**: `zzskill[0024]`(200분 영상→40장 교육 PPT E2P) · `zzskill[0026]`(정부·기관 프리미엄 PPT `DESIGN.md`/`BUSINESS_DNA.md` 팩토리) · `ppt-master` · `native-enhance-pptx`

---

## 3. 절대 품질 금지선 (Craftsman Slide Iron Rules)
1. **이미지 통짜 덤프 금지 (`100%` 네이티브 수정가능)**: `.PPTX` 슬라이드를 통짜 이미지로 덮지 않고, 모든 제목·본문·표·도형·발표자 노트를 PowerPoint에서 직접 편집 가능한 네이티브 OOXML 개체로 생성한다.
2. **1슬라이드 1메시지 & 텍스트 과밀 차단**: 슬라이드당 Action Title 1개, 여백·정렬 그리드 엄수, 본문 최소 `14pt` 이상 유지, 텍스트 과밀(과도한 줄글 덤프)을 자동 감지해 도해·카드·표로 분해한다.
3. **전수 슬라이드 육안 검수 필수**: `.PPTX` 생성만으로 끝내지 않고 PDF/PNG 렌더링 후 **모든 슬라이드 썸네일 컨택트시트**에서 텍스트 겹침·박스 탈출·`0-Tofu` `0건`을 확인한다.
4. **무덮어쓰기 & 멀티포맷 동시 납품**: `result/[001]~[999]`에 수정용 `.PPTX` + 배포용 `PDF Slide` + 필요 시 `HTML Slide`/`DOCX 교안`을 함께 출고한다.

---

## 4. 호출 즉시 실행 프로토콜

```powershell
# 1) 전통 장인 7단계 PPT 슬라이드 마스터 공정 및 /zz28direct(ps) 2-Track 안내 (기본 실행)
python "C:\Users\note\tigersystem\tigeros\zzos\zz42craft(ps)\scripts\zzcraft_ps_engine.py"

# 2) 6대 영역 최고급 $0 SOTA Permissive 오픈소스 슬라이드 풀스택 & 라이선스 매트릭스 조회
python "C:\Users\note\tigersystem\tigeros\zzos\zz42craft(ps)\scripts\zzcraft_ps_engine.py" stack

# 3) 작업 목표 -> 7단계 장인 슬라이드 설계 명세서(SLIDE_SPEC.json + 슬라이드 목차 스켈레톤) 생성
python "C:\Users\note\tigersystem\tigeros\zzos\zz42craft(ps)\scripts\zzcraft_ps_engine.py" plan `
  --task "2026 AI 최신트렌드 30장 강의 마스터 PPT + PDF/HTML 슬라이드 제작" `
  --type "lecture_textbook" `
  --slides 30 `
  --formats "pptx,pdf,html,docx" `
  --dir "<대상폴더>"

# 4) 산출물 폴더 정량 QA 실측 (PPTX 16:9 규격·슬라이드 XML·발표자노트·과밀도·0-Tofu + PDF/HTML/DOCX 검증)
python "C:\Users\note\tigersystem\tigeros\zzos\zz42craft(ps)\scripts\zzcraft_ps_engine.py" qa --dir "<산출물폴더>"

# 5) /zz36sota & /zz19opensource 이중 방어막 Clean-Room + $0 무결성 감사
python "C:\Users\note\tigersystem\tigeros\zzos\zz42craft(ps)\scripts\zzcraft_ps_engine.py" audit --dir "<대상폴더>"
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
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz42craft(ps)" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz42craft(ps)`** (번호형) · **`/zzcraft(ps)`** (영문형) · **`/zz장인정신(ps)`** (한글형) · **`/zz장인정신(ps)_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz장인정신(ps)_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
