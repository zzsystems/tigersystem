---
name: zz21panorama
description: "360도 외곽 서라운드 파노라마 모니터 벽을 장착한 초몰입 3D/VR 시뮬레이션 공간 생성. (/zz21panorama · /zz파노라마)"
---

# /zz21panorama (= /zzpanorama · /zz파노라마) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz21panorama` · `/zzpanorama` · `/zz파노라마` · `/zz파노라마_적용기법`  
> **자립 실행 엔진**: [scripts/zzpanorama_engine.py](./scripts/zzpanorama_engine.py) *(Python 3 stdlib · `$0`)*
> **Dual-Display 표준**: 상단 공통 입력 ➔ 하단 좌(`Direct`) / 우(`Craft`) + 각 패널 `[ ⛶ 전체화면 ]` · 3단계 출고(모두아이·AWS·유튜브)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama\scripts\zzpanorama_engine.py"
python "<본_스킬폴더>\scripts\zzpanorama_engine.py" generate --dir "<대상폴더>" --title "<시뮬레이션_제목>" --theme terrain
python "<본_스킬폴더>\scripts\zzpanorama_engine.py" generate --dir "<대상폴더>" --title "384관제실_360파노라마_VR" --theme command
python "<본_스킬폴더>\scripts\zzpanorama_engine.py" info
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama" --with-opensource`)
