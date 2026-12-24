---
name: zzdirect(d)
description: "이미지·벡터·디자인 다이슨형 무마찰 즉시 완주 Direct 스튜디오(좌 Direct/우 Craft 연동). (/zzdirect(d) · /zz다이렉트(d))"
---

# /zzdirect(d) (= /zz다이렉트(d) · 관리번호 #23 `/zz23direct(d)`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzdirect(d)`** *(한글형: `/zz다이렉트(d)` · 관리·레퍼런스 원본: `zzos/zz23direct(d)/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz23direct(d)\APPLIED_TECH_SBOM.md` (`/zz다이렉트(d)_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) (d) Dual-Display 통합 웹앱(좌 Direct / 우 Craft + 독립 전체화면) 즉시 빌드
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz37craft(d)\scripts\zz_d_dual_studio.py" build --out-dir "<출력폴더>" --title "<제목>"

# 2) 기존 Direct(d) 스튜디오 생성 · 스택 조회 · Clean-Room 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz23direct(d)\scripts\zzdirect_d_engine.py" generate --dir "<대상폴더>" --title "zz23direct_d"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz23direct(d)\scripts\zzdirect_d_engine.py" stack
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz23direct(d)\scripts\zzdirect_d_engine.py" audit
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz23direct(d)\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz23direct(d)\references\`
