---
name: zz13xray
description: "디스크 저장용량 X-레이 관제 및 300GB 경고·100GB 위험경보·야간 프리플라이트 점검. (/zz13xray · /zz엑스레이)"
---

# /zz13xray (= /zzxray · /zz엑스레이) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz13xray` · `/zzxray` · `/zz엑스레이` · `/zz엑스레이_적용기법`  
> **자립 실행 엔진**: [scripts/zzxray_engine.py](./scripts/zzxray_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray\scripts\zzxray_engine.py"
python "<본_스킬폴더>\scripts\zzxray_engine.py" scan
python "<본_스킬폴더>\scripts\zzxray_engine.py" watch --interval 60
python "<본_스킬폴더>\scripts\zzxray_engine.py" preflight --min-gb 300
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray" --with-opensource`)
