---
name: zzcraft(d)
description: "이미지·디자인·벡터·4-Layer 편집 7단계 장인 Craft 마스터 엔진(좌 Direct/우 Craft 연동). (/zzcraft(d) · /zz장인정신(d))"
---

# /zzcraft(d) (= /zz장인정신(d) · 관리번호 #37 `/zz37craft(d)`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzcraft(d)`** *(한글형: `/zz장인정신(d)` · 관리·레퍼런스 원본: `zzos/zz37craft(d)/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\APPLIED_TECH_SBOM.md` (`/zz장인정신(d)_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) (d) Dual-Display 통합 웹앱(좌 Direct / 우 Craft + 4-Layer + 각 ⛶ 전체화면) 빌드
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zz_d_dual_studio.py" build --out-dir "<출력폴더>" --title "<제목>"

# 2) 7단계 장인 설계(DESIGN_SPEC.json) · 정량 QA · SOTA 스택 조회 · 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zzcraft_d_engine.py" plan --task "<목표>" --style "editorial_illustration" --formats "png,svg,psd,pptx" --dir "<대상폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zzcraft_d_engine.py" qa --dir "<산출물폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zzcraft_d_engine.py" stack
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\references\`
