---
name: zz01basecamp
description: "프로젝트 베이스캠프·5대 폴더(conversation/prompt/zzcopy/result/upload)·채번 감사 일괄 구축. (/zz01basecamp · /zz베이스캠프)"
---

# /zz01basecamp (= /zzbasecamp · /zz베이스캠프) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz01basecamp` · `/zzbasecamp` · `/zz베이스캠프` · `/zz베이스캠프_적용기법`  
> **자립 실행 엔진**: [scripts/zzbasecamp_engine.py](./scripts/zzbasecamp_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz01basecamp\scripts\zzbasecamp_engine.py"
python "<본_스킬폴더>\scripts\zzbasecamp_engine.py" init --dir "<대상폴더>" --pattern "BS00~99"
python "<본_스킬폴더>\scripts\zzbasecamp_engine.py" init --dir "<대상폴더>" --mode all
python "<본_스킬폴더>\scripts\zzbasecamp_engine.py" audit --dir "<대상폴더>" --recursive
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz01basecamp" --with-opensource`)
