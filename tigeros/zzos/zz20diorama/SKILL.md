---
name: zz20diorama
description: "공중부양 둥근 원반 3D/VR 디오라마 시뮬레이터(Three.js·WebXR·전체화면 F/ESC) 1초 생성. (/zz20diorama · /zz디오라마)"
---

# /zz20diorama (= /zzdiorama · /zz디오라마) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz20diorama` · `/zzdiorama` · `/zz디오라마` · `/zz디오라마_적용기법`  
> **자립 실행 엔진**: [scripts/zzdiorama_engine.py](./scripts/zzdiorama_engine.py) *(Python 3 stdlib · `$0`)*
> **Dual-Display 표준**: 상단 공통 입력 ➔ 하단 좌(`Direct`) / 우(`Craft`) + 각 패널 `[ ⛶ 전체화면 ]` · 3단계 출고(모두아이·AWS·유튜브)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz20diorama\scripts\zzdiorama_engine.py"
python "<본_스킬폴더>\scripts\zzdiorama_engine.py" generate --dir "<대상폴더>" --title "<시뮬레이션_제목>"
python "<본_스킬폴더>\scripts\zzdiorama_engine.py" generate --dir "<대상폴더>" --title "백령도 해안 원반 VR" --preset coast
python "<본_스킬폴더>\scripts\zzdiorama_engine.py" info
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz20diorama" --with-opensource`)
