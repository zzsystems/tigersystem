---
name: zz15skills
description: "ZZ-OS [15] 공식 영구 스킬 금고 관제 엔진(/zz15skills · /zzskills · /zz스킬). [14] /zz14assetization으로 저장된 영구 스킬 금고([0001]~[9999] · zzskills/zzskill[NNNN]_<slug>)의 목록 조회·키워드 검색·SHA-256 무결성 감사를 수행하며, 특정 번호 지정 시 [16] /zz16callup(/zzcallup·/zz불러오기)으로 자동 전환 불러오기를 실행한다. [4조1셋트: /zz15skills · /zzskills · /zz스킬 · /zz스킬_적용기법]"
---

# /zz15skills (= /zzskills · /zz스킬) — 영구 스킬 금고 관제 엔진 (`v2.0`)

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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz15skills" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz15skills`** (번호형) · **`/zzskills`** (영문형) · **`/zz스킬`** (한글형) · **`/zz스킬_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz스킬_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
