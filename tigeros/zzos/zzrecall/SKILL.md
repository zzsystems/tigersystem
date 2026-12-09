---
name: zzrecall
description: "ZZ-OS 영구 기법·스킬 금고([0001]~[9999])의 출구 하위호환 별칭(/zzrecall → 공식 명령 /zzcallup = /zz우렁각시). 사용자가 /zzcallup[****], /zzrecall[****], /zz우렁각시[****], /우렁각시[****] 어느 것을 호출해도 동일하게 내부 우렁금고(zzskills/zzskill[****]_****)를 SHA-256 검증과 함께 소환하여 즉시 재현한다."
---

# /zzrecall (영구 호환 별칭 ➔ 공식 명령: `/zzcallup` = `/zz우렁각시`)

> **공식 주 명령어 승격**: **`/zzcallup`** (`= /zz우렁각시`, `/우렁각시`) — 기존 `/zzrecall`은 100% 영구 하위호환 유지!  
> **내부 금고 자동 전환 규칙**: **`/zzskills[****]`** · **`/우렁금고[****]`** 호출 시 **자동으로 `/zzcallup[****]` (`= /zz우렁각시[****]`)로 변환 실행**한다.  
> **금고 본진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall`  
> **출구 엔진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py`

## 우렁각시 실행 원칙
- 본부장님은 `zzskills/` 내부 폴더를 전혀 신경 쓰지 않는다.
- `/zzrecall[NNNN]`이 입력되는 바로 그 순간에만 엔진이 내부 금고에서 `zzskill[NNNN]_<slug>`의 `SKILL.md` · 실전 사례 · 체크리스트를 깨워 메모리로 로드하고 업무를 즉시 재현한 뒤 퇴장한다.

---

## 명령별 실행 절차

| 사용자 입력 | 실행 명령 | 후속 동작 |
| :--- | :--- | :--- |
| `/zzrecall[0001]` · `/우렁각시[0001]` | `python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py recall 0001` | SHA-256 검증 → `zzskill[0001]_****` 로드 → 해당 기법 즉시 재현 |
| `/zzskills[0001]` · `/우렁금고[0001]` | `python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py 우렁금고 0001` | **`/zzrecall[0001]` (`= /우렁각시[0001]`)로 자동 전환 실행** |
| `/zzrecall[find:키워드]` | `python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py find "키워드"` | 금고 통합 검색 후 번호(`[NNNN]`) 안내 |
| `/zzrecall[*]` · `/zzrecall[list]` | `python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py list` | 전체 `[0001]~[9999]` 등록 일람표 출력 |
| `/zzrecall[audit]` | `python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py audit` | 전체 우렁각시 스킬 규격·SHA-256 무결성 100% 감사 |
