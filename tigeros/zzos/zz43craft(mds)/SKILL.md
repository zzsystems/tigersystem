---
name: zz43craft(mds)
description: "ZZ-OS [43] 공식 전통 장인 방식 최고급 마크다운 슬라이드(Markdown Slide · Marp · StackEdit 호환) 마스터 엔진(/zz43craft(mds) · /zzcraft(mds) · /zz장인정신(mds) · /zz장인정신(mds)_적용기법). 단일 마크다운(.md) 원천에서 Marp·Slidev·Reveal.js·/zz18mdreader 호환 커스텀 CSS 테마·Mermaid·KaTeX·발표자노트를 결합해 HTML·PDF·PPTX 4종 멀티포맷을 결정론적으로 컴파일하고, /zzsota & /zzopensource 이중 방어막으로 불법복제 시비 0% Clean-Room을 달성한다. [4조1셋트: /zz43craft(mds) · /zzcraft(mds) · /zz장인정신(mds) · /zz장인정신(mds)_적용기법]"
---

# /zz43craft(mds) (= /zzcraft(mds) · /zz장인정신(mds) · /zz장인정신(mds)_적용기법) — 전통 장인 마크다운 슬라이드(MD Slide) 마스터 엔진 (`v1.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz43craft(mds)`**
> - **영문형**: **`/zzcraft(mds)`**
> - **한글형**: **`/zz장인정신(mds)`**
> - **적용기법·법적근거형**: **`/zz장인정신(mds)_적용기법`**
> - **영역 정의 (`mds`)**: **Markdown(MD) Slide** — `Marp` · `StackEdit` 호환 에디터 · `Slidev` · `Reveal.js Markdown` · `/zz18mdreader` 로컬 마크다운 슬라이드쇼 기반 원소스 멀티유즈(OSMU) 프레젠테이션 총괄
> - **타 모듈과의 명확한 구분**:
>   - **`/zz42craft(ps)`**: PowerPoint 네이티브 `.PPTX` 개체/도형 중심 장인 덱
>   - **`/zz43craft(mds)`**: **단일 마크다운(`.md`) 텍스트 원천 중심** — Git Diff·AI 초고속 유지보수·Marp/StackEdit/`/zz18mdreader` 즉시 미리보기·HTML/PDF/PPTX 1클릭 컴파일에 특화된 장인 슬라이드 엔진
> - **자립 실행 엔진**: `./scripts/zzcraft_mds_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*

---

## 1. 전통 장인 7단계 결정론 Markdown Slide 파이프라인 (Single-Source OSMU Craft)

```text
[Stage 1] 덱 기획·테마·SOW 고정 (/zz11sow) — 유형(Marp 강의·테크 세미나·임원 브리핑·수식/코드 덱)·16:9·테마 토큰 MDS_SPEC.json 확정
    │
[Stage 2] 마크다운 아웃라인 & 프론트매터 표준 설계 — marp: true · paginate: true · size: 16:9 · math: katex · --- 구분자·발표자노트 구조 고정
    │
[Stage 3] 다이어그램·수식·코드·로컬 에셋 바인딩 — Mermaid DAG · KaTeX 수식 · 코드 하이라이팅 · /zz37craft(d) 로컬 상대경로(./assets/) 100% 번들
    │
[Stage 4] 장인 CSS 테마 & 마크다운 슬라이드 집필 — OFL 한글 폰트 · 2단 그리드(.cols-2)·KPI 카드·콜아웃 CSS + /zz18mdreader 4대 뷰 100% 호환
    │
[Stage 5] 4종 원소스 멀티유즈(OSMU) 결정론 컴파일 — 단일 .md -> ① 자립 HTML 슬라이드 ② 16:9 PDF Slide ③ 편집용 PPTX ④ /zz18mdreader 원본 .md
    │
[Stage 6] 장인 전수 정량·시각 QA — zzcraft_mds_engine.py qa(프론트매터·슬라이드 장수·오버플로우 과밀·로컬 깨진 이미지 0건·Mermaid 짝·0-Tofu) + PNG 육안 검수
    │
[Stage 7] 오프라인 자립 패키지 출고 & 봉인 — result/[001]~[999] (.md + assets/ + .html + .pdf + .pptx) + /zz36sota verify + /zz12dod 성적서
```

---

## 2. 6대 영역 최고급 `$0` SOTA 오픈소스 풀스택 (Markdown Slide 표준)

| 영역 | 장인 품질 기준 | 채택 `$0` SOTA Permissive 오픈소스 스택 | 라이선스 |
| :--- | :--- | :--- | :---: |
| **1. Marp 핵심 슬라이드 엔진** | `marp: true` 단일 `.md` → HTML·PDF·PPTX 원스톱 | `@marp-team/marp-cli` · `@marp-team/marp-core` · `Marpit` | **MIT** |
| **2. 로컬 에디터·즉시 미리보기** | 탐색기 더블클릭 0.5초 열기·분할편집·슬라이드쇼 | `/zz18mdreader` (`zzmdreader` StackEdit+Marp 4대 뷰) · `CommonMark`/`GFM` 표준 | **MIT / PSF / Open Spec** |
| **3. 인터랙티브 웹/개발자 덱** | 라이브 코드·애니메이션·Vue/웹 컴포넌트 확장 | `Slidev` · `Reveal.js (Markdown plugin)` · `Shiki` 코드 하이라이터 | **MIT** |
| **4. 다이어그램·수학 수식** | 텍스트 코드로 다이어그램·수식 100% 버전관리 | `Mermaid.js` · `KaTeX` · `W3C SVG 2` | **MIT / W3C** |
| **5. 장인 타이포·테마 CSS** | 한글 `0-Tofu` · 2단 그리드·다크/라이트 테마 | `W3C CSS3 (Grid/Flex/Variables)` · `Pretendard` · `Noto Sans KR` · `D2Coding` | **W3C / SIL OFL 1.1** |
| **6. 전수 정량·시각 QA 하네스** | 깨진 로컬 이미지 `0건` · 슬라이드 과밀 차단 | `zzcraft_mds_engine.py qa` (코드블록 무시 `---` 파싱·과밀·이미지·Mermaid 실측) | **PSF (Python stdlib)** |

---

## 3. 절대 품질 금지선 (Craftsman Markdown Slide Iron Rules)
1. **로컬 상대경로 에셋 `100%` (깨진 이미지 `0건`)**: 원격 URL이나 절대경로(`C:\...`) 의존을 금지하고, 모든 이미지는 `./assets/` 상대경로로 동봉하며 `zzcraft_mds_engine.py qa`로 파일 실존 여부를 100% 검증한다.
2. **슬라이드 오버플로우·과밀 차단**: 한 슬라이드에 줄 수 과다(`>22줄`) 또는 텍스트 과밀(`>700자`)이 발생하지 않도록 `---`로 명확히 분할하고 2단 레이아웃·표·Mermaid 도해로 시각화한다.
3. **코드블록 내부 `---` 오인 방지 & `/zz18mdreader` 100% 호환**: 모든 `.md` 슬라이드는 표준 Marp YAML 프론트매터(`marp: true`, `paginate: true`, `size: 16:9`)를 준수해 `/zz18mdreader`와 `marp-cli` 양쪽에서 오류 0건으로 렌더링되게 한다.
4. **무덮어쓰기 & 멀티포맷 동시 보관**: `result/[001]~[999]`에 원본 `.md` + `assets/` + 컴파일 산출물(`.html`/`.pdf`/`.pptx`)을 함께 보관한다.

---

## 4. 호출 즉시 실행 프로토콜

```powershell
# 1) 전통 장인 7단계 마크다운 슬라이드(MD Slide) 마스터 공정 안내 (기본 실행)
python "C:\Users\note\tigersystem\tigeros\zzos\zz43craft(mds)\scripts\zzcraft_mds_engine.py"

# 2) 6대 영역 최고급 $0 SOTA Permissive 오픈소스 마크다운 슬라이드 풀스택 조회
python "C:\Users\note\tigersystem\tigeros\zzos\zz43craft(mds)\scripts\zzcraft_mds_engine.py" stack

# 3) 작업 목표 -> Marp/StackEdit 호환 장인 마크다운 슬라이드 초안(.md) + 명세서(.json) 생성
python "C:\Users\note\tigersystem\tigeros\zzos\zz43craft(mds)\scripts\zzcraft_mds_engine.py" plan `
  --task "2026 AI 최신트렌드 마크다운 슬라이드 강의 덱" `
  --preset "marp_lecture" `
  --slides 12 `
  --dir "<대상폴더>"

# 4) 산출물 폴더 정량 QA 실측 (Marp 프론트매터·슬라이드 장수·과밀경고·깨진 로컬 이미지 0건·Mermaid 짝·0-Tofu)
python "C:\Users\note\tigersystem\tigeros\zzos\zz43craft(mds)\scripts\zzcraft_mds_engine.py" qa --dir "<산출물폴더>"

# 5) /zz36sota & /zz19opensource 이중 방어막 Clean-Room + $0 무결성 감사
python "C:\Users\note\tigersystem\tigeros\zzos\zz43craft(mds)\scripts\zzcraft_mds_engine.py" audit --dir "<대상폴더>"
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
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz43craft(mds)" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz43craft(mds)`** (번호형) · **`/zzcraft(mds)`** (영문형) · **`/zz장인정신(mds)`** (한글형) · **`/zz장인정신(mds)_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz장인정신(mds)_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
