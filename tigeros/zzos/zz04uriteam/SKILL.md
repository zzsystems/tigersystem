---
name: zz04uriteam
description: "현재 작업과 무관한 5대 고정업무(아침일과·저녁결산·API반복·돌발·행사) 전담 우리팀. (/zz04uriteam · /zz우리팀)"
---

# /zz04uriteam (= /zzuriteam · /zz우리팀) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz04uriteam` · `/zzuriteam` · `/zz우리팀` · `/zz우리팀_적용기법`  
> **자립 실행 엔진**: [scripts/zzuriteam_desk.py](./scripts/zzuriteam_desk.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam\scripts\zzuriteam_desk.py"
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" brief
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" morning   # (1) 아침 하루일과
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" evening   # (2) 저녁 오늘 진행 결산
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam" --with-opensource`)
