---
name: zz28direct(ps)
description: "수정가능 네이티브 PPTX·차트·발표 덱 실시간 Direct 슬라이드 스튜디오($0 SOTA). (/zz28direct(ps) · /zz다이렉트(ps))"
---

# /zz28direct(ps) (= /zzdirect(ps) · /zz다이렉트(ps)) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz28direct(ps)` · `/zzdirect(ps)` · `/zz다이렉트(ps)` · `/zz다이렉트(ps)_적용기법`  
> **자립 실행 엔진**: [scripts/zzdirect_ps_engine.py](./scripts/zzdirect_ps_engine.py) *(Python 3 stdlib · `$0`)*
> **Dual-Display 표준**: 상단 공통 입력 ➔ 하단 좌(`Direct`) / 우(`Craft`) + 각 패널 `[ ⛶ 전체화면 ]` · 3단계 출고(모두아이·AWS·유튜브)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz28direct(ps)\scripts\zzdirect_ps_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz28direct(ps)\scripts\zzdirect_ps_engine.py" generate --dir "<대상폴더>" --title "zz28direct_ps"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz28direct(ps)\scripts\zzdirect_ps_engine.py" stack
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz28direct(ps)\scripts\zzdirect_ps_engine.py" audit
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zz_dual_hub_builder.py" build --domain ps --out-dir "<출력폴더>"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz28direct(ps)" --with-opensource`)
