---
name: zzskills
description: "ZZ-OS 내부 블랙박스 우렁금고(/zzskills = /우렁금고 = /zz우렁금고) 브리지 스킬. 인자 없이 호출하면 전체 우렁금고([0001]~[9999]) 일람표를 즉시 보여주고, 번호(/zzskills[0001], /우렁금고[0001])를 지정해 호출하면 출구 단일화 헌법에 따라 자동으로 /zzrecall[0001] (= /우렁각시[0001])로 전환하여 소환·실행한다."
---

# /zzskills (= /우렁금고) — 내부 우렁금고 조회 & `/zzrecall` 자동 전환 브리지

> **공식 슬래시 명령**: `/zzskills` *(병행 별칭: `/우렁금고`, `/zz우렁금고`)*  
> **자동 전환 원칙**: 본부장님이 `/zzskills[NNNN]` 또는 `/우렁금고[NNNN]`으로 호출하셔도 **자동으로 유일한 출구 `/zzrecall[NNNN]` (`= /우렁각시[NNNN]`)로 전환**해 SHA-256 검증 후 소환·실행한다.  
> **엔진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py`

---

## 실행 절차
- **전체 목록 조회 (`/zzskills` 또는 `/우렁금고 전체`)**:
  ```powershell
  python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py list
  ```
- **특정 번호 소환 (`/zzskills[0001]` 또는 `/우렁금고[0001]` → `/zzrecall[0001]` 자동 전환)**:
  ```powershell
  python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py zzskills 0001
  ```
- **전체 무결성 감사 (`/zzskills audit`)**:
  ```powershell
  python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py audit
  ```
