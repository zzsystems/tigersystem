---
name: zz35opensourceli
description: "/zz19opensource 등록 전 분야 SOTA 오픈소스 기술 목록·절감효과·대체 API 실시간 조회. (/zz35opensourceli · /zz오픈소스목록)"
---

# /zz35opensourceli (= /zzopensourceli · /zz오픈소스목록) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz35opensourceli` · `/zzopensourceli` · `/zz오픈소스목록` · `/zz오픈소스목록_적용기법`  
> **자립 실행 엔진**: [scripts/zzopensourceli_engine.py](./scripts/zzopensourceli_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz35opensourceli\scripts\zzopensourceli_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz35opensourceli\scripts\zzopensourceli_engine.py" --domain 11
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz35opensourceli\scripts\zzopensourceli_engine.py" --filter "flux"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz35opensourceli" --with-opensource`)
