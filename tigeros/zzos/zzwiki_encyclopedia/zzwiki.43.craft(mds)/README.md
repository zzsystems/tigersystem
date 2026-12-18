# 📖 `/zzwiki.43.craft(mds)` — ZZ-OS `[43]` `/zz43craft(mds)` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.42.craft(ps)`](../zzwiki.42.craft%28ps%29/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.44.craft(d.pdf)`](../zzwiki.44.craft%28d.pdf%29/README.md)  
> [원본 SKILL.md](../../zz43craft%28mds%29/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz43craft%28mds%29/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.43.craft(mds)`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 4) 전통 장인 방식 결정론 마스터 시리즈 (`37 ~ 45`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [43] 공식 전통 장인 방식 최고급 마크다운 슬라이드(Markdown Slide · Marp · StackEdit 호환) 마스터 엔진(/zz43craft(mds) · /zzcraft(mds) · /zz장인정신(mds) · /zz장인정신(mds)_적용기법). 단일 마크다운(.md) 원천에서 Marp·Slidev·Reveal.js·/zz18mdreader 호환 커스텀 CSS 테마·Mermaid·KaTeX·발표자노트를 결합해 HTML·PDF·PPTX 4종 멀티포맷을 결정론적으로 컴파일하고, /zzsota & /zzopensource 이중 방어막으로 불법복제 시비 0% Clean-Room을 달성한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz43craft(mds)`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzcraft(mds)`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz장인정신(mds)`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz장인정신(mds)_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzcraft(mds) <원하는 작업 내용>` 또는 `/zz장인정신(mds) <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzcraft(mds) + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz43craft(mds)\scripts\zzcraft_mds_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz43craft(mds)" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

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
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz43craft(mds)\scripts\zzcraft_mds_engine.py"

# 2) 6대 영역 최고급 $0 SOTA Permissive 오픈소스 마크다운 슬라이드 풀스택 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz43craft(mds)\scripts\zzcraft_mds_engine.py" stack

# 3) 작업 목표 -> Marp/StackEdit 호환 장인 마크다운 슬라이드 초안(.md) + 명세서(.json) 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz43craft(mds)\scripts\zzcraft_mds_engine.py" plan `
  --task "2026 AI 최신트렌드 마크다운 슬라이드 강의 덱" `
  --preset "marp_lecture" `
  --slides 12 `
  --dir "<대상폴더>"

# 4) 산출물 폴더 정량 QA 실측 (Marp 프론트매터·슬라이드 장수·과밀경고·깨진 로컬 이미지 0건·Mermaid 짝·0-Tofu)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz43craft(mds)\scripts\zzcraft_mds_engine.py" qa --dir "<산출물폴더>"

# 5) /zz36sota & /zz19opensource 이중 방어막 Clean-Room + $0 무결성 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz43craft(mds)\scripts\zzcraft_mds_engine.py" audit --dir "<대상폴더>"
```

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·pathlib·re·zipfile)` | **PSF License (Permissive)** | Marp 장인 마크다운 슬라이드 스캐폴딩 · `---` 슬라이드 분할/과밀/깨진 로컬 이미지/Mermaid 정량 QA 실측 |
| `@marp-team/marp-cli · @marp-team/marp-core · Marpit` | **MIT** | `marp: true` 단일 `.md` → 16:9 HTML·PDF·PPTX 결정론 멀티포맷 컴파일 |
| `CommonMark · GitHub Flavored Markdown (GFM) · /zz18mdreader` | **Open Spec / MIT / PSF** | StackEdit·Marp 호환 마크다운 문법 및 로컬 전용 4대 뷰 즉시 실행 |
| `Slidev · Reveal.js · Shiki` | **MIT** | 인터랙티브 웹 슬라이드 확장 및 고품질 코드 구문 하이라이팅 |
| `Mermaid.js · KaTeX · W3C CSS3 / SVG 2` | **MIT / W3C Standard** | 텍스트 코드 기반 다이어그램·수학 수식·커스텀 테마 그리드 레이아웃 |
| `Pretendard · Noto Sans KR · D2Coding` | **SIL OFL 1.1** | 한글·코드 `0-Tofu` 오픈 폰트 타이포그래피 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz장인정신(mds)_적용기법` (APPLIED_TECH_SBOM.md)](../../zz43craft%28mds%29/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 43 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [43] `/zz43craft(mds)` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 43 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-43-001"
> ```
