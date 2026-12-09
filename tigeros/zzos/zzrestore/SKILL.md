---
name: zzrestore
description: "/zzdiet로 백업·상단 정리했던 대화 내용을 최상단부터 끝까지 100% 무손실 복구하여 전체 모두보기(검색형 채팅 HTML 자동 열기 또는 터미널 원문 전체 출력)로 되돌려 보여주는 ZZ-OS 공식 스킬(/zzrestore). '/zzrestore', 'zzrestore', '대화복구', '화면모두보기' 호출 시 100% 자동 가동한다."
---

# /zzrestore — `/zzdiet` 백업 대화 100% 무손실 복구 · 화면 모두보기

> **공식 슬래시 명령**: `/zzrestore` *(순수 영문 `/소문자` 표준 · 짝꿍 명령: **`/zzdiet`**)*  
> **실행 엔진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_diet.py`  
> **PowerShell 단축기**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\zzrestore.ps1`

---

## 실행 절차 (Antigravity Native)

### 모드 1: 브라우저 채팅형 전체 모두보기 (`/zzrestore` — 기본 권장)
```powershell
python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_diet.py restore --open
```
- `/zzdiet`로 잘라냈던 최상단부터 마지막 턴까지 100% 전체 대화를 검색 가능한 채팅 HTML 화면으로 즉시 연다.

### 모드 2: 터미널 화면에 원문 전체 출력 (`/zzrestore 터미널` 또는 `--print`)
```powershell
python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_diet.py restore --print
```

### 모드 3: 백업된 전체 대화 목록 조회 (`/zzrestore 목록` 또는 `--list`)
```powershell
python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_diet.py restore --list
```
