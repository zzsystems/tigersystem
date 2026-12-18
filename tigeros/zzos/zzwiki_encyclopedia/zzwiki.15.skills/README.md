# 📖 `/zzwiki.15.skills` — ZZ-OS `[15]` `/zz15skills` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.14.assetization`](../zzwiki.14.assetization/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.16.callup`](../zzwiki.16.callup/README.md)  
> [원본 SKILL.md](../../zz15skills/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz15skills/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.15.skills`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [15] 공식 영구 스킬 금고 관제 엔진(/zz15skills · /zzskills · /zz스킬). [14] /zz14assetization으로 저장된 영구 스킬 금고([0001]~[9999] · zzskills/zzskill[NNNN]_<slug>)의 목록 조회·키워드 검색·SHA-256 무결성 감사를 수행하며, 특정 번호 지정 시 [16] /zz16callup(/zzcallup·/zz불러오기)으로 자동 전환 불러오기를 실행한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz15skills`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzskills`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz스킬`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz스킬_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzskills <원하는 작업 내용>` 또는 `/zz스킬 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzskills + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz15skills\scripts\zzskills_bridge.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz15skills" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz15skills`**
> - **영문형**: **`/zzskills`**
> - **한글형**: **`/zz스킬`**
> - **3단 금고 파이프라인**: **`[14]` `/zz14assetization`(등록) ➔ `[15]` `/zz15skills`(저장 금고) ➔ `[16]` `/zz16callup`(불러오기)**
>
> **금고 저장소**: `%USERPROFILE%\tigersystem\zzassetization_zzrecall\zzskills\zzskill[0001~9999]_<slug>`  
> **자립 브리지 엔진**: `./scripts/zzskills_bridge.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 영구 스킬 금고의 역할
- **`[14]` `/zz14assetization`**으로 봉인된 모든 Antigravity 특화 스킬(`[0001]~[9999]`)이 격리 보관되는 공식 중앙 금고이다.
- 평상시에는 CLI 컨텍스트를 무겁게 차지하지 않도록 격리 상태를 유지하며, 조회·검색·감사 요청 시 즉시 현황을 보여주고 번호(`[NNNN]`)를 지정하면 **`[16]` `/zz16callup` (`=/zzcallup` · `/zz불러오기`)**으로 자동 전환해 작업을 재현한다.

---

## 2. 호출 즉시 실행 프로토콜

| 사용자 호출 예시 | 실행 명령 | 동작 |
| :--- | :--- | :--- |
| `/zz15skills` · `/zzskills` · `/zz스킬` | `python "<본_스킬폴더>\scripts\zzskills_bridge.py" list` | 금고 저장 전체 스킬 `[0001]~[9999]` 일람표 출력 |
| `/zz15skills find:문서` · `/zz스킬 검색 문서` | `python "<본_스킬폴더>\scripts\zzskills_bridge.py" find "문서"` | 키워드 기반 스킬 검색 및 번호(`[NNNN]`) 안내 |
| `/zz15skills audit` · `/zz스킬 감사` | `python "<본_스킬폴더>\scripts\zzskills_bridge.py" audit` | 금고 전 스킬 규격·SHA-256 무결성 100% 감사 |
| `/zz15skills[0024]` · `/zz스킬 0024` | `python "<본_스킬폴더>\scripts\zzskills_bridge.py" 0024` | **`[16]` `/zz16callup[0024]` 불러오기로 자동 전환 실행** |

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (hashlib·json·pathlib·re)` | **PSF License (Permissive)** | 영구 스킬 금고 목록 조회·키워드 검색·SHA-256 무결성 감사 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz스킬_적용기법` (APPLIED_TECH_SBOM.md)](../../zz15skills/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 15 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [15] `/zz15skills` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 15 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-15-001"
> ```
