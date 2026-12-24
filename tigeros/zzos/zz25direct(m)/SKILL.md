---
name: zz25direct(m)
description: "AI 작곡·편곡·보컬분리·마스터링 실시간 Direct 음악 스튜디오($0 Clean-Room SOTA). (/zz25direct(m) · /zz다이렉트(m))"
---

# /zz25direct(m) (= /zzdirect(m) · /zz다이렉트(m)) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz25direct(m)` · `/zzdirect(m)` · `/zz다이렉트(m)` · `/zz다이렉트(m)_적용기법`  
> **자립 실행 엔진**: [scripts/zzdirect_m_engine.py](./scripts/zzdirect_m_engine.py) *(Python 3 stdlib · `$0`)*
> **Dual-Display 표준**: 상단 공통 입력 ➔ 하단 좌(`Direct`) / 우(`Craft`) + 각 패널 `[ ⛶ 전체화면 ]` · 3단계 출고(모두아이·AWS·유튜브)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)\scripts\zzdirect_m_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)\scripts\zzdirect_m_engine.py" generate --dir "<대상폴더>" --title "zz25direct_m"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)\scripts\zzdirect_m_engine.py" stack
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)\scripts\zzdirect_m_engine.py" audit
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zz_dual_hub_builder.py" build --domain m --out-dir "<출력폴더>"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)" --with-opensource`)
