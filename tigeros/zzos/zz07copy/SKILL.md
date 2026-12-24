---
name: zz07copy
description: "Win+Shift+S 클립보드 화면 캡처·텍스트를 zzcopy/[NNN]로 추출해 즉시 시각 판독·보고. (/zz07copy · /zz복사)"
---

# /zz07copy (= /zzcopy · /zz복사) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz07copy` · `/zzcopy` · `/zz복사` · `/zz복사_적용기법`  
> **자립 실행 엔진**: [scripts/zzcopy_engine.py](./scripts/zzcopy_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy\scripts\zzcopy_engine.py"
python "<본_스킬폴더>\scripts\zzcopy_engine.py" grab --dir "<현재_작업폴더>"
python "<본_스킬폴더>\scripts\zzcopy_engine.py" report --dir "<현재_작업폴더>" --title "zzcopy_답변보고서" --capture "<저장경로>" --body "<분석내용>"
python "<본_스킬폴더>\scripts\zzcopy_engine.py" status --dir "<현재_작업폴더>"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy" --with-opensource`)
