---
name: zz11sow
description: "착수 전 목표·범위·산출물·정량 완료기준을 prompt/[NNN]_sow_*.md로 고정하는 과업지시서. (/zz11sow · /zz과업지시서)"
---

# /zz11sow (= /zzsow · /zz과업지시서) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz11sow` · `/zzsow` · `/zz과업지시서` · `/zz과업지시서_적용기법`  
> **자립 실행 엔진**: [scripts/zzsow_engine.py](./scripts/zzsow_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz11sow\scripts\zzsow_engine.py"
python "<본_스킬폴더>\scripts\zzsow_engine.py" create `
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz11sow" --with-opensource`)
