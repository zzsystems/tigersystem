---
name: zz34skillsli
description: "tigeros/zzskills 영구 금고([0001~9999]) 등록 스킬 번호·명령어·핵심기능 일람 조회. (/zz34skillsli · /zz스킬목록)"
---

# /zz34skillsli (= /zzskillsli · /zz스킬목록) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz34skillsli` · `/zzskillsli` · `/zz스킬목록` · `/zz스킬목록_적용기법`  
> **자립 실행 엔진**: [scripts/zzskillsli_engine.py](./scripts/zzskillsli_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz34skillsli\scripts\zzskillsli_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz34skillsli\scripts\zzskillsli_engine.py" --filter "로봇"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz34skillsli" --with-opensource`)
