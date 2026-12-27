---
name: zzcraft(v)
description: "비디오·쇼츠·장편영화 7단계 장인 Craft 마스터 엔진(0.00초 무드리프트·좌/우 Dual-Display). (/zzcraft(v) · /zz장인정신(v))"
---

# /zzcraft(v) (= /zz장인정신(v) · 관리번호 #38 `/zz38craft(v)`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzcraft(v)`** *(한글형: `/zz장인정신(v)` · 관리·레퍼런스 원본: `zzos/zz38craft(v)/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\APPLIED_TECH_SBOM.md` (`/zz장인정신(v)_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) (v) Dual-Display 통합 콘솔(좌 Direct / 우 Craft + 카트리지 슬롯 + 각 ⛶ 전체화면) 빌드
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\scripts\zz_v_dual_studio.py" build --out-dir "<출력폴더>" --title "<제목>"

# 2) 7단계 장인 비디오 설계(VIDEO_SPEC.json) · 정량 QA · 스택 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\scripts\zzcraft_v_engine.py" plan --task "<목표>" --format "video_16x9" --duration 180 --fps 30 --dir "<대상폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\scripts\zzcraft_v_engine.py" qa --dir "<산출물폴더>"
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- **통합 호출 규약 (`/zzdirect(v)+/zzcraft(v)`)**: 함께 호출 시 단일 통합 코어(`zz38craft(v)/scripts/zz_video_unified.py` + `[0039]` 6대 대량생산 팩토리·Modal 렌더팜)로 정밀 마스터(`craft`)와 고속/다국어 대량 양산(`direct`)을 자동 배합 실행한다.
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\references\`
