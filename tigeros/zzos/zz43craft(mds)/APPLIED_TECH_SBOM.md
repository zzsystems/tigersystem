# /zz장인정신(mds)_적용기법 — 적용기법 · 오픈소스 법적 근거 & Clean-Room SBOM

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz43craft(mds)`**
> 2. **영문형**: **`/zzcraft(mds)`**
> 3. **한글형**: **`/zz장인정신(mds)`**
> 4. **적용기법·법적근거형**: **`/zz장인정신(mds)_적용기법`**
>
> **모듈 요약**: ZZ-OS [43] 공식 전통 장인 방식 최고급 마크다운 슬라이드(Markdown Slide · Marp · StackEdit 호환) 마스터 엔진(`/zz43craft(mds)` · `/zzcraft(mds)` · `/zz장인정신(mds)` · `/zz장인정신(mds)_적용기법`). 단일 `.md` 원천에서 Marp·Slidev·Reveal.js·`/zz18mdreader` 호환 커스텀 CSS·Mermaid·KaTeX를 결합해 HTML·PDF·PPTX 4종을 결정론적으로 컴파일하며 `/zzsota` + `/zzopensource` 이중 방어막으로 불법복제 시비 `0%` Clean-Room을 달성한다.

---

## 1. 채택 오픈소스 & 표준 기술 명세서 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·pathlib·re·zipfile)` | **PSF License (Permissive)** | Marp 장인 마크다운 슬라이드 스캐폴딩 · `---` 슬라이드 분할/과밀/깨진 로컬 이미지/Mermaid 정량 QA 실측 |
| `@marp-team/marp-cli · @marp-team/marp-core · Marpit` | **MIT** | `marp: true` 단일 `.md` → 16:9 HTML·PDF·PPTX 결정론 멀티포맷 컴파일 |
| `CommonMark · GitHub Flavored Markdown (GFM) · /zz18mdreader` | **Open Spec / MIT / PSF** | StackEdit·Marp 호환 마크다운 문법 및 로컬 전용 4대 뷰 즉시 실행 |
| `Slidev · Reveal.js · Shiki` | **MIT** | 인터랙티브 웹 슬라이드 확장 및 고품질 코드 구문 하이라이팅 |
| `Mermaid.js · KaTeX · W3C CSS3 / SVG 2` | **MIT / W3C Standard** | 텍스트 코드 기반 다이어그램·수학 수식·커스텀 테마 그리드 레이아웃 |
| `Pretendard · Noto Sans KR · D2Coding` | **SIL OFL 1.1** | 한글·코드 `0-Tofu` 오픈 폰트 타이포그래피 |

---

## 2. Clean-Room 독자 구현 & 불법복제·도용 방지 근거
- **독자 구현 입증**: 타사 상용 프레젠테이션·문서 에디터 SaaS의 소스코드·독점 테마·유료 폰트·상표를 단 `0%`도 복제하지 않고, 공개 마크다운 표준(`CommonMark`/`GFM`/`Marpit`)과 MIT·OFL 허용적 오픈소스 위에 독자 7단계 결정론 마크다운 슬라이드 팩토리와 정량 QA 하네스를 구축.
- **4대 법적 방어 체크리스트**:
  - [x] **Permissive 라이선스 준수**: 상업·교육·재배포가 허용된 `PSF` / `MIT` / `Apache-2.0` / `OFL` / `W3C 표준` 중심 구성
  - [x] **타사 독점 자산 차용 0%**: 타사 상용 제품의 소스코드·유료 테마·상표·UI 에셋 복제 **0건**
  - [x] **GPL 강제 전파 오염 0%**: 핵심 본체 코드에 강제 전파형(Copyleft) 코드 미혼입 *(필요 시 외부 CLI 프로세스 호출로 완전 격리)*
  - [x] **투명한 출처·라이선스 고지**: 본 `APPLIED_TECH_SBOM.md` 및 `/zz장인정신(mds)_적용기법` 호출로 언제든 오픈소스 근거 즉시 증명 가능

---

## 3. /zzsota & /zzopensource 이중 법적 방어막 · 동등 이상 품질 보증
- **연동 방어 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`)
- **저작권·불법복제 논란 원천 차단 5대 법적 소명**:
  1. **아이디어-표현 이분법(Idea-Expression Dichotomy) 준수**: 타사 제품의 기능적 개념·공개 표준만 참고하고 구현 코드·UI·상표·문구·에셋은 `0%` 복제 없이 독자 창작.
  2. **Permissive 오픈소스 단일 원천**: `MIT` · `Apache-2.0` · `BSD-2/3` · `PSF` · `ISC` · `OFL` · `W3C/ISO` 등 상업적 이용·수정·재배포가 법적으로 보장된 기술 스택만 채택.
  3. **Copyleft(`GPL`/`AGPL`) 및 비상업(`NC`) 오염 `0%`**: 핵심 본체에 전파형·비상업 코드 미혼입 *(필요 시 외부 CLI 프로세스로 엄격 격리)*.
  4. **동등·초월 SOTA 성능 기준선 (`≥100% Parity`)**: 오픈소스 기반이면서도 타협 없는 Tier-1 SOTA 엔진·정량 자동 검증 하네스·오프라인 자립 실행으로 상용 도구 대비 동등 이상 품질 유지.
  5. **상시 실측 감사 가능**: `/zz장인정신(mds)_적용기법` 조회 및 아래 명령으로 Clean-Room + `$0` 유료 락인 무결성을 언제든 재검증 가능:
     ```powershell
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz43craft(mds)" --with-opensource
     ```
