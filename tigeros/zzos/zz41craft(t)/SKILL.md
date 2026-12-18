---
name: zz41craft(t)
description: "ZZ-OS [41] 공식 전통 장인 방식 최고급 텍스트·문서·보고서·출판 마스터 엔진(/zz41craft(t) · /zzcraft(t) · /zz장인정신(t) · /zz장인정신(t)_적용기법). 원고·기획서(Text)·공공한글(HWPX)·MS Word(DOCX OOXML)·ISO PDF/A-2a+PDF/UA-1 출판 보고서(Report)·KS A3/A4 공학문서 전 영역을 7단계 결정론 파이프라인과 /zzsota & /zzopensource 최정상 $0 오픈소스 풀스택으로 제작하여 레이아웃 Zero-Drift·0-Tofu·불법복제 시비 0% Clean-Room 납품 품질을 달성한다. [4조1셋트: /zz41craft(t) · /zzcraft(t) · /zz장인정신(t) · /zz장인정신(t)_적용기법]"
---

# /zz41craft(t) (= /zzcraft(t) · /zz장인정신(t) · /zz장인정신(t)_적용기법) — 전통 장인 문서·보고서·출판 마스터 엔진 (`v1.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz41craft(t)`**
> - **영문형**: **`/zzcraft(t)`**
> - **한글형**: **`/zz장인정신(t)`**
> - **적용기법·법적근거형**: **`/zz장인정신(t)_적용기법`**
> - **영역 정의 (`t`)**: Text(기획서·제안서·원고·교재·논문·매뉴얼) · Document(공공한글 `HWPX` · MS Word `DOCX` OOXML 무손실 외과복제 · Markdown) · Report(ISO `PDF/A-2a + PDF/UA-1` 전자태그 출판 보고서 · KS A3/A4 공학·정부 보고서 · 인터랙티브 AcroForm PDF) 총괄
> - **스카이다이브 트랙과의 명확한 구분**:
>   - **`/zz27direct(t)`** = 실시간 텍스트 초안·즉석 문서 조립·빠른 편집 (비율 1~2)
>   - **`/zz41craft(t)`** = **7단계 전통 장인 결정론 문서·보고서·출판 마스터 파이프라인** (비율 10 · 주력 프로덕션 · 필요 시 `/zz27direct(t)` 초안을 공공한글 `HWPX`·`DOCX`·ISO `PDF/A` 정식 납품본으로 승격)
> - **자립 실행 엔진**: `./scripts/zzcraft_t_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*

---

## 1. 전통 장인 7단계 결정론 문서·보고서·출판 파이프라인 (Zero-Drift Publishing)

```text
[Stage 1] 문서 기획·서식 표준·SOW 고정 (/zz11sow) — 유형(HWPX·ISO PDF/A·DOCX·매뉴얼)·용지(A4/KS A3)·금지선 DOC_SPEC.json 확정
    │
[Stage 2] 원천 자료 역공학 & 단일 데이터 바인딩 — PyMuPDF·Docling·Marker·PaddleOCR·lxml 파싱 → 수치/표/출처 CONTENT_DATA.json 고정
    │
[Stage 3] 장인 집필·논리 구조화 & 300-DPI 도해 — 결론선행(BLUF)·공공/기업 표준 어조 · Matplotlib/Typst/zz37craft(d) 고해상도 차트·도해 생성
    │
[Stage 4] 4대 표준 포맷 결정론 컴파일 — Typst(PDF/A-2a+UA-1) · lxml(공공한글 HWPX OWPML) · python-docx(DOCX OOXML) · ReportLab AcroForm
    │
[Stage 5] 타이포그래피·페이지네이션·전자태그 검증 — OFL 한글 폰트 임베딩 · 고아줄/표 잘림 차단 · /StructTreeRoot·/Marked·/OutputIntents 확인
    │
[Stage 6] 장인 전수 정량·시각 QA — zzcraft_t_engine.py qa(HWPX/DOCX XML·PDF 태그·0-Tofu 실측) + 핵심 페이지 PNG 육안 검수
    │
[Stage 7] 편집본+배포본 동시 출고 & 봉인 — result/[001]~[999] (HWPX/DOCX/TYP/MD + PDF/A) + /zz36sota verify + /zz12dod 성적서
```

---

## 2. 6대 영역 최고급 `$0` SOTA 오픈소스 풀스택 (공공·기업·ISO 출판 표준)

| 영역 | 장인 품질 기준 | 채택 `$0` SOTA Permissive 오픈소스 스택 | 라이선스 |
| :--- | :--- | :--- | :---: |
| **1. 대규모 PDF·문서 역공학** | 다단/표/수식/스캔 무손실 구조 추출 | `Docling` · `Marker` · `PaddleOCR` · `PyMuPDF(fitz)` *(AGPL 주의 시 CLI 격리 또는 `pypdf`/`pdfplumber` MIT 치환)* | **MIT / Apache-2.0 / CLI격리** |
| **2. ISO 출판·KS A3/A4 PDF** | `PDF/A-2a + PDF/UA-1` · 0경고 컴파일 | `Typst` (`--pdf-standard a-2a,ua-1`) · `WeasyPrint` · `ReportLab` (AcroForm 동적 버튼 PDF) | **Apache-2.0 / BSD-3** |
| **3. 대한민국 공공한글 (`HWPX`)** | KS X 6101 OWPML 표준 무인 컴파일 | `lxml` · Python `zipfile`/`xml.etree` (OWPML `Contents/section*.xml` 무손실 생성) | **BSD-3 / PSF** |
| **4. MS Word (`DOCX`) 외과복제** | ISO9001/37001 서식·표·스타일 100% 보존 | `python-docx` · `lxml` (ECMA-376 OOXML 레벨 무손실 편집) | **MIT / BSD-3** |
| **5. 300-DPI 도해·차트·마크다운** | 수치 100% 일치 차트 & 로컬 리더 연동 | `Matplotlib` · `ECharts` · `Pandoc`(CLI 격리) · `/zz18mdreader` · `Noto Sans KR`/`Pretendard` | **PSF / Apache-2.0 / OFL** |
| **6. 전수 정량·시각 QA 하네스** | 깨진 글자 `0-Tofu` · XML/PDF 태그 실측 | `zzcraft_t_engine.py qa` (HWPX·DOCX·PDF·MD 자동 실측) + 페이지 PNG 육안 감사 + `/zz12dod` | **PSF (Python stdlib)** |

- **연계 실전 스킬 금고 (`zzskills`)**: `ts02_001`(PDF→HWPX 정밀복제) · `ts02_002`(공공한글 HWPX 제어) · `ts02_003`(DOCX 외과복제엔진) · `zzskill[0027]`(8-Part Typst ISO `PDF/A-2a+UA-1` 마스터북) · `zzskill[0028]`(286쪽 KS A3 PDF + 56쪽 1,328버튼 ReportLab 동적 PDF)

---

## 3. 절대 품질 금지선 (Craftsman Document Iron Rules)
1. **수치·팩트 단일 원천 (`0%` 불일치)**: 본문·표·차트·요약의 모든 숫자는 `CONTENT_DATA.json` 단일 원천에서 주입하고 합계·비율을 `assert`로 검증한다.
2. **Typst ISO `PDF/A-2a + PDF/UA-1` 4대 함정 차단**: ① `page.header`는 `/Artifact`이므로 링크 금지(본문 `heading` 배치) ② 인라인 백틱(`` `...` ``) 내부 `_` 이스케이프 금지 ③ 모든 `#image()`에 `alt:` 필수 ④ `<숫자` 표기 시 `≤` 사용.
3. **한글 `0-Tofu` & 레이아웃 Zero-Drift**: `OFL` 한글 폰트를 강제 임베딩하고, 핵심 페이지를 PNG로 렌더링해 표 넘침·글자 잘림·깨짐(`□`) `0건`을 육안 실측한다.
4. **편집본 + 배포본 동시 출고 & 무덮어쓰기**: 읽기 전용 PDF만 내지 않고 수정 가능한 원본(`HWPX`/`DOCX`/`TYP`/`MD`)을 `result/[001]~[999]`에 함께 납품한다.

---

## 4. 호출 즉시 실행 프로토콜

```powershell
# 1) 전통 장인 7단계 문서·보고서·출판 마스터 공정 및 /zz27direct(t) 2-Track 안내 (기본 실행)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz41craft(t)\scripts\zzcraft_t_engine.py"

# 2) 6대 영역 최고급 $0 SOTA Permissive 오픈소스 문서·출판 풀스택 & 라이선스 매트릭스 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz41craft(t)\scripts\zzcraft_t_engine.py" stack

# 3) 작업 목표 -> 7단계 장인 문서 설계 명세서(DOC_SPEC.json) 자동 생성 (Zero-Overwrite)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz41craft(t)\scripts\zzcraft_t_engine.py" plan `
  --task "2026 공공기관 AI 전환 종합보고서 (HWPX + ISO PDF/A 동시 출고)" `
  --type "gov_hwpx" `
  --paper "A4" `
  --formats "hwpx,pdf,md" `
  --dir "<대상폴더>"

# 4) 산출물 폴더 정량 QA 실측 (HWPX OWPML·DOCX OOXML·PDF 전자태그/PDF-A·MD/TYP 0-Tofu 검사)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz41craft(t)\scripts\zzcraft_t_engine.py" qa --dir "<산출물폴더>"

# 5) /zz36sota & /zz19opensource 이중 방어막 Clean-Room + $0 무결성 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz41craft(t)\scripts\zzcraft_t_engine.py" audit --dir "<대상폴더>"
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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz41craft(t)" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz41craft(t)`** (번호형) · **`/zzcraft(t)`** (영문형) · **`/zz장인정신(t)`** (한글형) · **`/zz장인정신(t)_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz장인정신(t)_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
