---
name: zz37craft(d)
description: "이미지·디자인·벡터·4-Layer 편집 7단계 장인 Craft 마스터 엔진(좌 Direct/우 Craft 연동). (/zz37craft(d) · /zz장인정신(d))"
---

# /zz37craft(d) (= /zzcraft(d) · /zz장인정신(d)) — TigerOS v3.0 이미지·디자인 장인 마스터 엔진 (`v3.0`)

> **공식 4조 1셋트**: `/zz37craft(d)` · `/zzcraft(d)` · `/zz장인정신(d)` · `/zz장인정신(d)_적용기법`  
> **Dual-Display 페어**: 좌측 `/zz23direct(d)` (다이슨 즉시완주) ↔ **우측 `CRAFT(d)` (4-Layer 정밀제어 + 독립 전체화면)**  
> **자립 실행 엔진**: [scripts/zzcraft_d_engine.py](./scripts/zzcraft_d_engine.py) · [scripts/zz_d_dual_studio.py](./scripts/zz_d_dual_studio.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) (d) Dual-Display 통합 웹앱(좌 Direct / 우 Craft + 4-Layer + 각 ⛶ 전체화면) 빌드
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zz_d_dual_studio.py" build --out-dir "<출력폴더>" --title "<제목>"

# 2) 7단계 장인 설계(DESIGN_SPEC.json) · 정량 QA · SOTA 스택 조회 · 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zzcraft_d_engine.py" plan --task "<목표>" --style "editorial_illustration" --formats "png,svg,psd,pptx" --dir "<대상폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zzcraft_d_engine.py" qa --dir "<산출물폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zzcraft_d_engine.py" stack
```

## 2. 절대 금지선 & 레퍼런스 (Progressive Disclosure)
- 0-Tofu 한글 · 하드마스크 0% 오차 · 물리 접지 2중 그림자 · 외부 CDN 0건 · 3단계 출고(모두아이·AWS·유튜브)
- 7단계 공정 & `$0` SOTA 스택 상세: [references/SHARED_CORE_SPEC.md](./references/SHARED_CORE_SPEC.md)
- Executable StateGraph 명세: [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "<본폴더>" --with-opensource`)
