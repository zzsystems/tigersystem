---
name: zz10nightmode
description: "야간·대용량 무중단 연속작업(DAG·병렬·목표완주·절전차단) 통합 관제 사령부. (/zz10nightmode · /zz야간작업)"
---

# /zz10nightmode (= /zznightmode · /zz야간작업) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz10nightmode` · `/zznightmode` · `/zz야간작업` · `/zz야간작업_적용기법`  
> **자립 실행 엔진**: [scripts/zznightmode_engine.py](./scripts/zznightmode_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode\scripts\zznightmode_engine.py"
python "<본_스킬폴더>\scripts\zznightmode_engine.py" on --dir "<현재_작업폴더>"
python "<본_스킬폴더>\scripts\zznightmode_engine.py" plan --dir "<현재_작업폴더>" --goal "<야간목표>" --workers 4 --edges "S1_규격확정->P1_배치A,S1_규격확정->P2_배치B,P1_배치A->S2_통합검증,P2_배치B->S2_통합검증,S2_통합검증->S3_아침보고서"
python "<본_스킬폴더>\scripts\zznightmode_engine.py" dag --edges "A->B,B->C,B->D,C->E,D->E"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode" --with-opensource`)
