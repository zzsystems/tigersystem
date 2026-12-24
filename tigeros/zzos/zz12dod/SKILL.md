---
name: zz12dod
description: "SOW 완료기준(C01..CM)을 실측 증거·물리파일로 1:1 채점해 가짜 완료 0% 차단·성적서 발행. (/zz12dod · /zz완료체크)"
---

# /zz12dod (= /zzdod · /zz완료체크) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz12dod` · `/zzdod` · `/zz완료체크` · `/zz완료체크_적용기법`  
> **자립 실행 엔진**: [scripts/zzdod_engine.py](./scripts/zzdod_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz12dod\scripts\zzdod_engine.py"
python "<본_스킬폴더>\scripts\zzdod_engine.py" template --dir "<현재_작업폴더>"
python "<본_스킬폴더>\scripts\zzdod_engine.py" check `
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz12dod" --with-opensource`)
