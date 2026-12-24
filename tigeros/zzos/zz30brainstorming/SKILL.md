---
name: zz30brainstorming
description: "5대 프레임워크(포스트잇·SCAMPER·6 Hats·Crazy 8s·2x2) + 레드팀 브레인스토밍 스튜디오. (/zz30brainstorming · /zz브레인스토밍)"
---

# /zz30brainstorming (= /zzbrainstorming · /zz브레인스토밍) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz30brainstorming` · `/zzbrainstorming` · `/zz브레인스토밍` · `/zz브레인스토밍_적용기법`  
> **자립 실행 엔진**: [scripts/zzbrainstorming_engine.py](./scripts/zzbrainstorming_engine.py) *(Python 3 stdlib · `$0`)*
> **Dual-Display 표준**: 상단 공통 입력 ➔ 하단 좌(`Direct`) / 우(`Craft`) + 각 패널 `[ ⛶ 전체화면 ]` · 3단계 출고(모두아이·AWS·유튜브)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz30brainstorming\scripts\zzbrainstorming_engine.py"
python "<본_스킬폴더>\scripts\zzbrainstorming_engine.py" generate --dir "<대상폴더>" --title "zz30brainstorming_스튜디오"
python "<본_스킬폴더>\scripts\zzbrainstorming_engine.py" info
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz30brainstorming" --with-opensource`)
