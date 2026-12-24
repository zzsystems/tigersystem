---
name: zz48awsupload
description: "신규 웹앱·콘텐츠 자동 채번·1280x720 3D 썸네일·AWS S3/CloudFront(zzarchive.kr) 원클릭 배포. (/zz48awsupload · /zz아마존업로드)"
---

# /zz48awsupload (= /zzawsupload · /zz아마존업로드) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz48awsupload` · `/zzawsupload` · `/zz아마존업로드` · `/zz아마존업로드_적용기법`  
> **자립 실행 엔진**: [scripts/zzawsupload_engine.py](./scripts/zzawsupload_engine.py) *(Python 3 stdlib · `$0`)*
> **Dual-Display 표준**: 상단 공통 입력 ➔ 하단 좌(`Direct`) / 우(`Craft`) + 각 패널 `[ ⛶ 전체화면 ]` · 3단계 출고(모두아이·AWS·유튜브)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py" status
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py" upload `
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz48awsupload" --with-opensource`)
