---
name: zz16callup
description: "ZZ-OS [16] 공식 영구 스킬 불러오기(소환) 출구 엔진(/zz16callup · /zzcallup · /zz불러오기 · 구 /zz우렁각시 · /zzrecall 영구 호환). [14] /zz14assetization으로 [15] /zz15skills 금고([0001]~[9999])에 저장된 기법·스킬을 SHA-256 무결성 검증과 함께 즉시 불러와 실전 업무를 수행한다."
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
