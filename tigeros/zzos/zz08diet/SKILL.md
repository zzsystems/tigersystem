---
name: zz08diet
description: "길어진 터미널 대화 전체를 conversation/[NNN]에 저장하고 최근 맥락만 남겨 경량화. (/zz08diet · /zz다이어트)"
---

# /zz08diet (= /zzdiet · /zz다이어트) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz08diet` · `/zzdiet` · `/zz다이어트` · `/zz다이어트_적용기법`  
> **자립 실행 엔진**: [scripts/zzdiet_engine.py](./scripts/zzdiet_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz08diet\scripts\zzdiet_engine.py"
python "<본_스킬폴더>\scripts\zzdiet_engine.py" --dir "<현재_작업폴더>" --keep-steps 5
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz08diet" --with-opensource`)
