---
name: zz38craft(v)
description: "비디오·쇼츠·장편영화 7단계 장인 Craft 마스터 엔진(0.00초 무드리프트·좌/우 Dual-Display). (/zz38craft(v) · /zz장인정신(v))"
---

# /zz38craft(v) (= /zzcraft(v) · /zz장인정신(v)) — TigerOS v3.0 비디오·시네마 장인 마스터 엔진 (`v3.0`)

> **공식 4조 1셋트**: `/zz38craft(v)` · `/zzcraft(v)` · `/zz장인정신(v)` · `/zz장인정신(v)_적용기법`  
> **게임기 본체 (Dual-Display 우측)**: `zzskills` 영상 카트리지(`[0001]` 건축쇼츠 · 영화팩)와 결합해 7단계 정밀 제어  
> **자립 실행 엔진**: [scripts/zzcraft_v_engine.py](./scripts/zzcraft_v_engine.py) · [scripts/zz_v_dual_studio.py](./scripts/zz_v_dual_studio.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) (v) Dual-Display 통합 콘솔(좌 Direct / 우 Craft + 카트리지 슬롯 + 각 ⛶ 전체화면) 빌드
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\scripts\zz_v_dual_studio.py" build --out-dir "<출력폴더>" --title "<제목>"

# 2) 7단계 장인 비디오 설계(VIDEO_SPEC.json) · 정량 QA · 스택 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\scripts\zzcraft_v_engine.py" plan --task "<목표>" --format "video_16x9" --duration 180 --fps 30 --dir "<대상폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\scripts\zzcraft_v_engine.py" qa --dir "<산출물폴더>"
```

## 2. 절대 금지선 & 레퍼런스 (Progressive Disclosure)
- **통합 호출 규약 (`/zzdirect(v)+/zzcraft(v)`)**: 함께 호출 시 단일 통합 코어([scripts/zz_video_unified.py](./scripts/zz_video_unified.py) + `[0039]` 6대 대량생산 팩토리·Modal 렌더팜 `tiger-video-render-farm`)로 정밀 마스터(`craft`)와 고속/다국어 대량 양산(`direct`)을 자동 배합 실행한다.
- `0.00초` 무드리프트 · 화자라벨 노출 `0건` · BGM `-12dB` 오토더킹 · `0-Tofu` · 3단계 출고(모두아이·AWS·유튜브)
- 공유 코어 & StateGraph: [references/SHARED_CORE_SPEC.md](./references/SHARED_CORE_SPEC.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "<본폴더>" --with-opensource`)
