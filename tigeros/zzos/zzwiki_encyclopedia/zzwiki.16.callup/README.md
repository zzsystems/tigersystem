# 📖 `/zzwiki.16.callup` — ZZ-OS `[16]` `/zz16callup` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.15.skills`](../zzwiki.15.skills/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.17.wthangeul`](../zzwiki.17.wthangeul/README.md)  
> [원본 SKILL.md](../../zz16callup/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz16callup/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.16.callup`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [16] 공식 영구 스킬 불러오기(소환) 출구 엔진(/zz16callup · /zzcallup · /zz불러오기 · 구 /zz우렁각시 · /zzrecall 영구 호환). [14] /zz14assetization으로 [15] /zz15skills 금고([0001]~[9999])에 저장된 기법·스킬을 SHA-256 무결성 검증과 함께 즉시 불러와 실전 업무를 수행한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz16callup`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzcallup`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz불러오기`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz불러오기_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzcallup <원하는 작업 내용>` 또는 `/zz불러오기 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzcallup + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz16callup\scripts\zzcallup_bridge.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz16callup" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz16callup`**
> - **영문형**: **`/zzcallup`**
> - **한글형**: **`/zz불러오기`** *(구 애칭 `/zz우렁각시` · 구 `/zzrecall` 영구 하위호환)*
> - **3단 금고 파이프라인**: **`[14]` `/zz14assetization`(등록) ➔ `[15]` `/zz15skills`(스킬 금고) ➔ `[16]` `/zz16callup`(불러오기)**
>
> **금고 본진**: `%USERPROFILE%\tigersystem\zzassetization_zzrecall` (`engine/zz_vault.py` 직결)  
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

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (hashlib·json·pathlib)` | **PSF License (Permissive)** | 금고 스킬 SHA-256 검증 후 즉시 소환 실행 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz불러오기_적용기법` (APPLIED_TECH_SBOM.md)](../../zz16callup/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 16 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [16] `/zz16callup` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 16 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-16-001"
> ```
