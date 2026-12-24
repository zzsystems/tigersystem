---
name: zzuriteam
description: "현재 작업과 무관한 5대 고정업무(아침일과·저녁결산·API반복·돌발·행사) 전담 우리팀. (/zzuriteam · /zz우리팀)"
---

# /zzuriteam (= /zz우리팀 · 관리번호 #04 `/zz04uriteam`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzuriteam`** *(한글형: `/zz우리팀` · 관리·레퍼런스 원본: `zzos/zz04uriteam/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam\APPLIED_TECH_SBOM.md` (`/zz우리팀_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam\scripts\zzuriteam_desk.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam\scripts\zzuriteam_desk.py" brief
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam\scripts\zzuriteam_desk.py" morning   # (1) 아침 하루일과
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam\scripts\zzuriteam_desk.py" evening   # (2) 저녁 오늘 진행 결산
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam\references\`
