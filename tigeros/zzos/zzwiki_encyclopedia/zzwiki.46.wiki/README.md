# 📖 `/zzwiki.46.wiki` — ZZ-OS `[46]` `/zz46wiki` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.45.craft(d.html)`](../zzwiki.45.craft%28d.html%29/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.47.storybook`](../zzwiki.47.storybook/README.md)  
> [원본 SKILL.md](../../zz46wiki/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz46wiki/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.46.wiki`** · **현재 진화 버전**: **`v1.1`** · **누적 실전 사례**: **`1건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [46] 공식 살아있는 백과사전·사례누적·스킬고도화 진화 위키 엔진(/zz46wiki · /zzwiki · /zz위키 · /zz위키_적용기법). /zzwiki.01.basecamp ~ /zzwiki.46.wiki 전 모듈의 내용·활용법·오픈소스 SBOM을 누구나 읽을 수 있는 README 백과사전으로 자동 구축·동기화하고, 실전 사례 누적(add-case)과 스킬 고도화 진화 이력(add-evolution)을 무손실 영구 축적한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz46wiki`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzwiki`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz위키`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz위키_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzwiki <원하는 작업 내용>` 또는 `/zz위키 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzwiki + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz46wiki`**
> - **영문형**: **`/zzwiki`** *(항목별 직결 표기: `/zzwiki.01.basecamp` ~ `/zzwiki.45.craft(d.html)` ~ `/zzwiki.46.wiki`)*
> - **한글형**: **`/zz위키`**
> - **적용기법·법적근거형**: **`/zz위키_적용기법`**
> - **백과사전 서고 경로**: `%USERPROFILE%\tigersystem\tigeros\zzos\zzwiki_encyclopedia\` *(GitHub 공개 배포 자동 연동 — 누구나 브라우저에서 클릭 열람 가능)*
> - **진화 메타데이터 원천**: `%USERPROFILE%\tigersystem\tigeros\zzos\zzwiki_encyclopedia\WIKI_EVOLUTION_LOG.json`
> - **자립 실행 엔진**: `./scripts/zzwiki_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*

---

## 1. 핵심 철학 (Living Encyclopedia — 사례가 쌓일수록 똑똑해지는 `/zzos` 백과사전)

1. **누구나 바로 읽는 전 모듈 README 백과사전 (`/zzwiki.01.basecamp` ~ `/zzwiki.NN.<slug>`)**:
   - ZZ-OS에 등록된 모든 모듈의 `SKILL.md`·`APPLIED_TECH_SBOM.md`·실행 스크립트를 자동 분석해, 초보자도 한눈에 이해하고 즉시 따라 쓸 수 있는 **`zzwiki.NN.<slug>/README.md`**와 **총목차 `README.md`**를 구축한다.
2. **사례 누적 → 스킬 고도화 진화의 영구 기록 (Zero-Loss Evolution)**:
   - 백과사전은 한 번 쓰고 끝나는 정적 매뉴얼이 아니다. 실전 작업을 수행하며 얻은 성공 사례·실패 교훈·품질 개선(`add-case`)과 그로부터 스킬이 어떻게 진화했는지(`add-evolution`)를 `WIKI_EVOLUTION_LOG.json`에 영구 축적한다.
   - 추후 새 ZZ-OS 모듈(`47`, `48`, ...)이 추가되거나 기존 `SKILL.md`가 업그레이드되어 `build`를 재실행해도 **누적된 사례와 고도화 진화 이력은 100% 무손실 보존**된다.
3. **공개 배포·개인 비공개 완전 분리**:
   - 공개 백과사전(`/zzwiki`)은 **`tigeros/zzos` 공개 모듈 설명과 일반화된 활용 기법**만 수록하며, 개인 비공개 작업 금고(`tigeros/zzskills`)의 민감 원본 파일은 절대 노출하지 않는다.

---

## 2. 백과사전 디렉터리 구조

```text
tigeros/zzos/zzwiki_encyclopedia/
├── README.md                       # ★ ZZ-OS 백과사전 총목차 (01~NN 원클릭 표 · 최근 진화 피드 · 통계)
├── WIKI_EVOLUTION_LOG.json         # ★ 누적 사례(cases) + 고도화 이력(evolutions) 단일 원천 DB
├── zzwiki.01.basecamp/README.md    # [01] /zz01basecamp 백과사전
├── zzwiki.02.start/README.md       # [02] /zz02start 백과사전
...
├── zzwiki.45.craft(d.html)/README.md
└── zzwiki.46.wiki/README.md        # [46] /zz46wiki 백과사전
```

---

## 3. 호출 즉시 실행 프로토콜

```powershell
# 1) 전체 ZZ-OS(01~NN) 백과사전 README + 총목차 자동 생성/동기화 (누적 사례·진화 이력 100% 무손실 보존)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" build

# 2) 특정 항목 백과사전 즉시 조회 (터미널 CP949 안전 출력 / --open 시 /zz18mdreader 전용 뷰어 직결)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" show 01
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" show "zzwiki.45.craft(d.html)" --open
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" open

# 3) 실전 사례 누적 등록 (해당 모듈 README & 총목차 자동 반영)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case `
  --module 37 `
  --title "4K 상업 포스터 4-Layer 분해 및 PSD/SVG 무손실 납품" `
  --summary "FLUX.1-schnell + SAM 2 + 하드마스크 0% 픽셀락 파이프라인 실전 적용" `
  --outcome "300-DPI PNG·Layered SVG·네이티브 PSD 동시 출고, 0-Tofu QA PASS" `
  --lesson "한글 타이틀은 RapidOCR 분리 후 OFL 폰트 라이브 <text>로 교체 시 선명도 극대화"

# 4) 누적 사례 기반 스킬 고도화 진화 기록 (버전 업그레이드 이력 영구 등재)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution `
  --module 37 `
  --version "v1.1" `
  --change "실전 사례 반영: 하드마스크 0% 픽셀락 검증 및 한글 OFL 폰트 자동 체크 강화" `
  --from-case "CASE-37-001"

# 5) 백과사전 전권 키워드 통합 검색 (개요·활용법·누적사례·진화이력)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" search --query "Supabase"

# 6) 백과사전 전권 무결성 감사 (전 모듈 README 완비·링크 0결함·개인경로 0건·/zz36sota 감사)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" audit
```

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·pathlib·re·datetime·urllib.parse)` | **PSF License (Permissive)** | 전 모듈 `SKILL.md`/`SBOM` 파싱 · 백과사전 `README.md` 자동 빌드 · 사례/고도화 JSON 영구 축적 · 검색·무결성 감사 |
| `CommonMark · GitHub Flavored Markdown (GFM)` | **Open Spec / Permissive** | GitHub 웹 및 로컬 `/zz18mdreader` 어디서나 즉시 렌더링되는 표준 백과사전 문서 포맷 |
| `ZZ-OS 레지스트리 (zzos_4set_registry.json)` | **TigerSYSTEM Clean-Room Spec** | `01~NN` 전 모듈 번호·4조1셋트·방어막 정책 단일 원천 자동 동기화 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz위키_적용기법` (APPLIED_TECH_SBOM.md)](../../zz46wiki/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
### `CASE-46-001` — ZZ-OS 01~46 살아있는 백과사전 최초 전권 편찬 및 공개 배포 (2026-12-18)
- **적용 상황·방법**: zzos_4set_registry.json 단일 원천에서 zzwiki.01.basecamp ~ zzwiki.46.wiki 전권 README 자동 생성 및 WIKI_EVOLUTION_LOG.json 무손실 축적 체계 가동
- **실측 결과**: 46/46권 README 완비 · 개인경로 0건 · 재빌드 후 누적사례/진화이력 100% 보존 확인
- **핵심 교훈(고도화 포인트)**: 정적 매뉴얼과 동적 사례DB(WIKI_EVOLUTION_LOG.json)를 분리해야 새 모듈 추가·재빌드 시에도 누적 지식이 1바이트도 유실되지 않는다
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [46] `/zz46wiki` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
| **`v1.1`** | 2026-12-18 | show --open 및 open 명령(/zz18mdreader 전용 뷰어 직결) + Windows CP949 PowerShell 기호 무손실 자동 치환 출력(safe_print) 탑재 | `CASE-46-001` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 46 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-46-001"
> ```
