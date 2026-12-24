---
name: zz17wthangeul
description: "CLI·Windows Terminal 한글 뭉침·자모분리 방지(D2Coding·GPU off·IME 호환) 자동 세팅. (/zz17wthangeul · /zz반뭉한글)"
---

# /zz17wthangeul (= /zzwthangeul · /zz반뭉한글) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz17wthangeul` · `/zzwthangeul` · `/zz반뭉한글` · `/zz반뭉한글_적용기법`  
> **자립 실행 엔진**: [scripts/zzwthangeul_engine.py](./scripts/zzwthangeul_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz17wthangeul\scripts\zzwthangeul_engine.py"
python "<본_스킬폴더>\scripts\zzwthangeul_engine.py" apply
python "<본_스킬폴더>\scripts\zzwthangeul_engine.py" apply --wt-light
python "<본_스킬폴더>\scripts\zzwthangeul_engine.py" status
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz17wthangeul" --with-opensource`)
