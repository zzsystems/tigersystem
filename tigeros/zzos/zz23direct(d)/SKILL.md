---
name: zz23direct(d)
description: "이미지·벡터·디자인 다이슨형 무마찰 즉시 완주 Direct 스튜디오(좌 Direct/우 Craft 연동). (/zz23direct(d) · /zz다이렉트(d))"
---

# /zz23direct(d) (= /zzdirect(d) · /zz다이렉트(d)) — TigerOS v3.0 이미지 Direct 스튜디오 (`v3.0`)

> **공식 4조 1셋트**: `/zz23direct(d)` · `/zzdirect(d)` · `/zz다이렉트(d)` · `/zz다이렉트(d)_적용기법`  
> **Dual-Display 페어**: **좌측 `DIRECT(d)` (다이슨 즉시완주)** ↔ 우측 `/zz37craft(d)` (장인 4-Layer 정밀제어)  
> **자립 실행 엔진**: [scripts/zzdirect_d_engine.py](./scripts/zzdirect_d_engine.py) + 공유 Dual-Display 빌더 (`zz37craft(d)/scripts/zz_d_dual_studio.py`)

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) (d) Dual-Display 통합 웹앱(좌 Direct / 우 Craft + 독립 전체화면) 즉시 빌드
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zz_d_dual_studio.py" build --out-dir "<출력폴더>" --title "<제목>"

# 2) 기존 Direct(d) 스튜디오 생성 · 스택 조회 · Clean-Room 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz23direct(d)\scripts\zzdirect_d_engine.py" generate --dir "<대상폴더>" --title "zz23direct_d"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz23direct(d)\scripts\zzdirect_d_engine.py" stack
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz23direct(d)\scripts\zzdirect_d_engine.py" audit
```

## 2. 절대 금지선 & 레퍼런스 (Progressive Disclosure)
- 외부 CDN `0건` · 1280×720 고선명 3D 썸네일(비일본풍) · 3단계 출고(모두아이·AWS·유튜브) 호환
- 공유 코어 & StateGraph 명세: [references/SHARED_CORE_SPEC.md](./references/SHARED_CORE_SPEC.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "<본폴더>" --with-opensource`)
