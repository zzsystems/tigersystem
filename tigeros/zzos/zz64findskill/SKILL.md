---
name: zz64findskill
description: "zzos·zzskills·내장스킬 전체를 자연어 의도와 키워드로 0.2초 통합 검색(비공개 영역 완전 제외)해 최적 스킬과 실행 명령어를 추천하는 스킬 레이더. (/zzfindskill · /zz스킬검색 · /zz스킬찾기)"
---

# /zz64findskill (= /zzfindskill · /zz스킬검색) — TigerOS v4.0 통합 스킬 검색 레이더

> **공식 4조 1셋트**: `/zz64findskill` · `/zzfindskill` *(활성 표준)* · `/zz스킬검색` *(별칭: `/zz스킬찾기`)* · `/zz스킬검색_적용기법`  
> **통합 검색 범위**: `zzos` (`#01~#64+`) + `zzskills` 영구 금고 (`[0001~9999]`) + Antigravity 내장 스킬 전수 *(비공개 `zzos-special` 완전 제외·격리)*  
> **자립 실행 엔진**: [scripts/zzfindskill_engine.py](./scripts/zzfindskill_engine.py) *(Python 3 stdlib · 외부 패키지 0개 · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 키워드 또는 자연어 의도로 전체 스킬 즉시 통합 검색 (Top-5 추천 + 실행명령 출력)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz64findskill\scripts\zzfindskill_engine.py" find "공문서"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz64findskill\scripts\zzfindskill_engine.py" find "화면 안 넘치고 글씨 크게" --top 5

# 2) 특정 저장소만 필터 검색 (all | zzos | zzskills | builtin)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz64findskill\scripts\zzfindskill_engine.py" find "쇼츠 영상" --tier zzskills

# 3) 전체 보유 스킬 통계 및 자가 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz64findskill\scripts\zzfindskill_engine.py" stats
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz64findskill\scripts\zzfindskill_engine.py" verify
```

## 2. 상세 레퍼런스 (Progressive Disclosure)
- 상세 매뉴얼 & 유의어·의도 매칭 규칙: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz64findskill" --with-opensource`)
