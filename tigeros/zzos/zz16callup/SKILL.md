---
name: zz16callup
description: "ZZ-OS [16] 공식 영구 스킬 불러오기(소환) 출구 엔진(/zz16callup · /zzcallup · /zz불러오기 · 구 /zz우렁각시 · /zzrecall 영구 호환). [14] /zz14assetization으로 [15] /zz15skills 금고([0001]~[9999])에 저장된 기법·스킬을 SHA-256 무결성 검증과 함께 즉시 불러와 실전 업무를 수행한다. [4조1셋트: /zz16callup · /zzcallup · /zz불러오기 · /zz불러오기_적용기법]"
---

# /zz16callup (= /zzcallup · /zz불러오기) — 영구 스킬 금고 공식 불러오기 출구 (`v2.1`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz16callup`**
> - **영문형**: **`/zzcallup`**
> - **한글형**: **`/zz불러오기`** *(구 애칭 `/zz우렁각시` · 구 `/zzrecall` 영구 하위호환)*
> - **3단 금고 파이프라인**: **`[14]` `/zz14assetization`(등록) ➔ `[15]` `/zz15skills`(스킬 금고) ➔ `[16]` `/zz16callup`(불러오기)**
>
> **금고 본진**: `C:\Users\note\tigersystem\zzassetization_zzrecall` (`engine/zz_vault.py` 직결)  
> **자립 브리지 엔진**: `./scripts/zzcallup_bridge.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 불러오기 실행 원칙
- `[14]` `/zz14assetization`으로 `[15]` `/zz15skills` 금고에 저장해 둔 기법·스킬(`[0001]~[9999]`)을 필요할 때만 즉시 소환한다.
- **`/zz16callup[NNNN]`** (`=/zzcallup[NNNN]` · `/zz불러오기[NNNN]`) 호출 즉시 **SHA-256 무결성 검증** 후 해당 스킬의 `SKILL.md` · 실전 사례 · 체크리스트를 메모리로 불러와 현재 업무에 그대로 재현하고 깔끔하게 퇴장한다.

---

## 2. 호출 즉시 실행 프로토콜

| 사용자 호출 예시 | 실행 명령 | 동작 |
| :--- | :--- | :--- |
| `/zz16callup[0024]` · `/zzcallup 0024` · `/zz불러오기 24` | `python "<본_스킬폴더>\scripts\zzcallup_bridge.py" 0024` | SHA-256 검증 → `[0024]` 스킬 즉시 불러오기 & 업무 재현 |
| `/zz16callup` · `/zz불러오기 목록` | `python "<본_스킬폴더>\scripts\zzcallup_bridge.py" list` | 불러올 수 있는 `[0001]~[9999]` 스킬 일람표 출력 |
| `/zz16callup find:영상` · `/zz불러오기 검색 영상` | `python "<본_스킬폴더>\scripts\zzcallup_bridge.py" find "영상"` | 키워드 기반 스킬 검색 및 번호 안내 |
| `/zz16callup audit` | `python "<본_스킬폴더>\scripts\zzcallup_bridge.py" audit` | 금고 전체 규격·SHA-256 무결성 100% 감사 |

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
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz16callup" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz16callup`** (번호형) · **`/zzcallup`** (영문형) · **`/zz불러오기`** (한글형) · **`/zz불러오기_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz불러오기_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
