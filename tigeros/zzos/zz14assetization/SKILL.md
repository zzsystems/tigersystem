---
name: zz14assetization
description: "검증된 기법을 네이티브 스킬로 리메이크해 /zz15skills 금고([0001~9999])에 SHA-256 봉인 등록. (/zz14assetization · /zz자산등록)"
---

# /zz14assetization (= /zzassetization · /zz자산등록) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz14assetization` · `/zzassetization` · `/zz자산등록` · `/zz자산등록_적용기법`  
> **자립 실행 엔진**: [scripts/zzassetization_bridge.py](./scripts/zzassetization_bridge.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz14assetization\scripts\zzassetization_bridge.py"
python "<본_스킬폴더>\scripts\zzassetization_bridge.py" list
python "<본_스킬폴더>\scripts\zzassetization_bridge.py" register `
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz14assetization" --with-opensource`)
