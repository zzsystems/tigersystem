---
name: zzfindskill
description: "zzos·zzskills·내장스킬 전체를 자연어 의도와 키워드로 0.2초 통합 검색(비공개 영역 완전 제외)해 최적 스킬과 실행 명령어를 추천하는 스킬 레이더. (/zzfindskill · /zz스킬검색 · /zz스킬찾기)"
---

# /zzfindskill (= /zz스킬검색 · 관리번호 #64 `/zz64findskill`) — TigerOS v4.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzfindskill`** *(번호형: `/zz64findskill` · 한글형: `/zz스킬검색` · 별칭: `/zz스킬찾기` · 적용기법: `/zz스킬검색_적용기법`)*  
> **자립 실행 엔진**: `python "%USERPROFILE%\tigersystem\tigeros\zzos\zz64findskill\scripts\zzfindskill_engine.py"`

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz64findskill\scripts\zzfindskill_engine.py" find "<키워드 또는 자연어 요청>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz64findskill\scripts\zzfindskill_engine.py" stats
```

## 2. 원본 및 상세 레퍼런스
- 원본 SKILL 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz64findskill\SKILL.md`
- 상세 매뉴얼 & SBOM: `%USERPROFILE%\tigersystem\tigeros\zzos\zz64findskill\references\DETAIL_GUIDE.md` · `APPLIED_TECH_SBOM.md`
