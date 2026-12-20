---
name: zz46wiki
description: "ZZ-OS [46] 공식 살아있는 백과사전·사례누적·스킬고도화 진화 위키 엔진(/zz46wiki · /zzwiki · /zz위키 · /zz위키_적용기법). /zzwiki.01.basecamp ~ /zzwiki.46.wiki 전 모듈의 내용·활용법·오픈소스 SBOM을 누구나 읽을 수 있는 README 백과사전으로 자동 구축·동기화하고, 실전 사례 누적(add-case)과 스킬 고도화 진화 이력(add-evolution)을 무손실 영구 축적한다. [4조1셋트: /zz46wiki · /zzwiki · /zz위키 · /zz위키_적용기법]"
---

# /zz46wiki (= /zzwiki · /zz위키 · /zz위키_적용기법) — ZZ-OS 살아있는 백과사전 & 스킬 진화 위키 엔진 (`v1.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz46wiki`**
> - **영문형**: **`/zzwiki`** *(항목별 직결 표기: `/zzwiki.01.basecamp` ~ `/zzwiki.45.craft(d.html)` ~ `/zzwiki.46.wiki`)*
> - **한글형**: **`/zz위키`**
> - **적용기법·법적근거형**: **`/zz위키_적용기법`**
> - **백과사전 서고 경로**: `C:\Users\note\tigersystem\tigeros\zzos\zzwiki_encyclopedia\` *(GitHub 공개 배포 자동 연동 — 누구나 브라우저에서 클릭 열람 가능)*
> - **진화 메타데이터 원천**: `C:\Users\note\tigersystem\tigeros\zzos\zzwiki_encyclopedia\WIKI_EVOLUTION_LOG.json`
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
python "C:\Users\note\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" build

# 2) 특정 항목 백과사전 즉시 조회 (터미널 CP949 안전 출력 / --open 시 /zz18mdreader 전용 뷰어 직결)
python "C:\Users\note\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" show 01
python "C:\Users\note\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" show "zzwiki.45.craft(d.html)" --open
python "C:\Users\note\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" open

# 3) 실전 사례 누적 등록 (해당 모듈 README & 총목차 자동 반영)
python "C:\Users\note\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case `
  --module 37 `
  --title "4K 상업 포스터 4-Layer 분해 및 PSD/SVG 무손실 납품" `
  --summary "FLUX.1-schnell + SAM 2 + 하드마스크 0% 픽셀락 파이프라인 실전 적용" `
  --outcome "300-DPI PNG·Layered SVG·네이티브 PSD 동시 출고, 0-Tofu QA PASS" `
  --lesson "한글 타이틀은 RapidOCR 분리 후 OFL 폰트 라이브 <text>로 교체 시 선명도 극대화"

# 4) 누적 사례 기반 스킬 고도화 진화 기록 (버전 업그레이드 이력 영구 등재)
python "C:\Users\note\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution `
  --module 37 `
  --version "v1.1" `
  --change "실전 사례 반영: 하드마스크 0% 픽셀락 검증 및 한글 OFL 폰트 자동 체크 강화" `
  --from-case "CASE-37-001"

# 5) 백과사전 전권 키워드 통합 검색 (개요·활용법·누적사례·진화이력)
python "C:\Users\note\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" search --query "Supabase"

# 6) 백과사전 전권 무결성 감사 (전 모듈 README 완비·링크 0결함·개인경로 0건·/zz36sota 감사)
python "C:\Users\note\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" audit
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
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz46wiki" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz46wiki`** (번호형) · **`/zzwiki`** (영문형) · **`/zz위키`** (한글형) · **`/zz위키_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz위키_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
