---
name: zz09restore
description: "다이어트 전 원본 대화(/resume)·검색형 HTML·원문 구간 출력을 100% 복원하는 엔진. (/zz09restore · /zz복원)"
---

# /zz09restore (= /zzrestore · /zz복원) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz09restore` · `/zzrestore` · `/zz복원` · `/zz복원_적용기법`  
> **자립 실행 엔진**: [scripts/zzrestore_engine.py](./scripts/zzrestore_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz09restore\scripts\zzrestore_engine.py"
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --dir "<현재_작업폴더>"
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --open
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --print
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz09restore" --with-opensource`)
