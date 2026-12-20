# /zz위키_적용기법 — 적용기법 · 오픈소스 법적 근거 & Clean-Room SBOM

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz46wiki`**
> 2. **영문형**: **`/zzwiki`**
> 3. **한글형**: **`/zz위키`**
> 4. **적용기법·법적근거형**: **`/zz위키_적용기법`**
>
> **모듈 요약**: ZZ-OS [46] 공식 살아있는 백과사전·사례누적·스킬고도화 진화 위키 엔진(`/zz46wiki` · `/zzwiki` · `/zz위키` · `/zz위키_적용기법`). `zzwiki.01.basecamp` ~ `zzwiki.NN.<slug>` 전 모듈 README 백과사전을 자동 생성·동기화하며 실전 사례와 스킬 고도화 진화 이력을 무손실 누적한다.

---

## 1. 채택 오픈소스 & 표준 기술 명세서 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·pathlib·re·datetime·urllib.parse)` | **PSF License (Permissive)** | 전 모듈 `SKILL.md`/`SBOM` 파싱 · 백과사전 `README.md` 자동 빌드 · 사례/고도화 JSON 영구 축적 · 검색·무결성 감사 |
| `CommonMark · GitHub Flavored Markdown (GFM)` | **Open Spec / Permissive** | GitHub 웹 및 로컬 `/zz18mdreader` 어디서나 즉시 렌더링되는 표준 백과사전 문서 포맷 |
| `ZZ-OS 레지스트리 (zzos_4set_registry.json)` | **TigerSYSTEM Clean-Room Spec** | `01~NN` 전 모듈 번호·4조1셋트·방어막 정책 단일 원천 자동 동기화 |

---

## 2. Clean-Room 독자 구현 & 불법복제·도용 방지 근거
- **독자 구현 입증**: 외부 유료 위키 SaaS(Notion·Confluence·GitBook 등)의 독점 코드·템플릿·UI를 단 `0%`도 복제하지 않고, 순수 Python 3 표준 라이브러리와 공개 GFM 마크다운 표준만으로 자립형 살아있는 백과사전 엔진을 100% Clean-Room 독자 구현.
- **4대 법적 방어 체크리스트**:
  - [x] **Permissive 라이선스 준수**: 상업·교육·재배포가 허용된 `PSF` / `CommonMark·GFM 표준` 중심 구성
  - [x] **타사 독점 자산 차용 0%**: 타사 상용 위키 제품의 소스코드·유료 템플릿·상표·UI 에셋 복제 **0건**
  - [x] **GPL 강제 전파 오염 0%**: 핵심 본체 코드에 강제 전파형(Copyleft) 코드 미혼입
  - [x] **투명한 출처·라이선스 고지**: 본 `APPLIED_TECH_SBOM.md` 및 `/zz위키_적용기법` 호출로 언제든 오픈소스 근거 즉시 증명 가능

---

## 3. /zzsota & /zzopensource 이중 법적 방어막 · 동등 이상 품질 보증
- **연동 방어 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`)
- **저작권·불법복제 논란 원천 차단 5대 법적 소명**:
  1. **아이디어-표현 이분법(Idea-Expression Dichotomy) 준수**: 공개 위키·백과사전의 개념과 마크다운 표준만 참고하고 구현 코드·구조·문서는 `0%` 복제 없이 독자 창작.
  2. **Permissive 오픈소스 단일 원천**: `PSF` · `GFM` · `JSON` 등 상업적 이용·수정·재배포가 법적으로 보장된 기술만 채택.
  3. **Copyleft(`GPL`/`AGPL`) 및 비상업(`NC`) 오염 `0%`**: 핵심 본체에 전파형·비상업 코드 미혼입.
  4. **동등·초월 SOTA 성능 기준선 (`≥100% Parity`)**: 정적 매뉴얼을 넘어 `WIKI_EVOLUTION_LOG.json` 기반 사례 누적·버전 진화·재빌드 무손실 보존·자동 링크 감사를 제공.
  5. **상시 실측 감사 가능**: `/zz위키_적용기법` 조회 및 아래 명령으로 Clean-Room + `$0` 유료 락인 무결성을 언제든 재검증 가능:
     ```powershell
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz46wiki" --with-opensource
     ```
