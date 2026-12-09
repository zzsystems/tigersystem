---
name: zzcallup
description: "ZZ-OS 영구 기법·스킬 금고([0001]~[9999])의 공식 출구(/zzcallup = /zz우렁각시 = /우렁각시, 구 /zzrecall 영구 호환). 사용자가 /zzcallup[0001], /zz우렁각시[0001], /우렁각시[0001], /zzrecall[0001], /callup[0001]을 호출하면 내부 우렁금고(zzskills/zzskill[0001]_****)를 SHA-256 무결성 검증과 함께 순식간에 소환하여 예전의 훌륭한 작업기법 그대로 업무를 실행·재현하고 퇴장한다. 또한 /zzskills[****] · /우렁금고[****] 호출도 자동으로 /zzcallup[****] (/zz우렁각시[****])로 전환 실행한다."
---

# /zzcallup (= /zz우렁각시 · 구 /zzrecall 호환) — 영구 기법·스킬 금고 공식 출구 (우렁각시 소환 엔진)

> **공식 영문 명령어**: **`/zzcallup`** (`= /zzcallup[NNNN]`)  
> **공식 한글 애칭**: **`/zz우렁각시`** (`= /우렁각시`, `/zz우렁각시[NNNN]`)  
> **영구 하위호환 별칭**: **`/zzrecall`** (`= /recall`, 기존 저장 자산 `[0001]~[0024]` 포함 100% 동일 반응)  
> **내부 금고 자동 전환 규칙**: **`/zzskills[****]`** · **`/우렁금고[****]`** 호출 시 **자동으로 `/zzcallup[****]` (`= /zz우렁각시[****]`)로 변환 실행**한다.  
> **금고 본진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall`  
> **출구 엔진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py`

## 우렁각시 소환 실행 원칙
- 본부장님은 `zzskills/` 내부 폴더를 직접 관리하지 않는다.
- `/zzcallup[NNNN]` (`= /zz우렁각시[NNNN]`, 구 `/zzrecall[NNNN]`)이 입력되는 바로 그 순간에만 엔진이 내부 금고에서 `zzskill[NNNN]_<slug>`의 `SKILL.md` · 실전 사례 · 체크리스트를 깨워 메모리로 로드하고 업무를 즉시 재현한 뒤 퇴장한다.

---

## 명령별 실행 절차

| 사용자 입력 | 실행 명령 | 후속 동작 |
| :--- | :--- | :--- |
| `/zzcallup[0024]` · `/zz우렁각시[0024]` · `/zzrecall[0024]` | `python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py callup 0024` | SHA-256 검증 → `zzskill[0024]_****` 로드 → 해당 기법 즉시 재현 |
| `/zzskills[0024]` · `/우렁금고[0024]` | `python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py 우렁금고 0024` | **`/zzcallup[0024]` (`= /zz우렁각시[0024]`)로 자동 전환 실행** |
| `/zzcallup[find:키워드]` | `python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py find "키워드"` | 금고 통합 검색 후 번호(`[NNNN]`) 안내 |
| `/zzcallup[*]` · `/zzcallup[list]` | `python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py list` | 전체 `[0001]~[9999]` 등록 일람표 출력 |
| `/zzcallup[audit]` | `python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py audit` | 전체 우렁각시 스킬 규격·SHA-256 무결성 100% 감사 |
