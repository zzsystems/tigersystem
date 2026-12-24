---
name: zznightmode
description: "야간·대용량 무중단 연속작업(DAG·병렬·목표완주·절전차단) 통합 관제 사령부. (/zznightmode · /zz야간작업)"
---

# /zznightmode (= /zz야간작업 · 관리번호 #10 `/zz10nightmode`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zznightmode`** *(한글형: `/zz야간작업` · 관리·레퍼런스 원본: `zzos/zz10nightmode/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode\APPLIED_TECH_SBOM.md` (`/zz야간작업_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode\scripts\zznightmode_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode\scripts\zznightmode_engine.py" on --dir "<현재_작업폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode\scripts\zznightmode_engine.py" plan --dir "<현재_작업폴더>" --goal "<야간목표>" --workers 4 --edges "S1_규격확정->P1_배치A,S1_규격확정->P2_배치B,P1_배치A->S2_통합검증,P2_배치B->S2_통합검증,S2_통합검증->S3_아침보고서"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode\scripts\zznightmode_engine.py" dag --edges "A->B,B->C,B->D,C->E,D->E"
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode\references\`
