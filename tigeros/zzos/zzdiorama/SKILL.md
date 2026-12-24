---
name: zzdiorama
description: "공중부양 둥근 원반 3D/VR 디오라마 시뮬레이터(Three.js·WebXR·전체화면 F/ESC) 1초 생성. (/zzdiorama · /zz디오라마)"
---

# /zzdiorama (= /zz디오라마 · 관리번호 #20 `/zz20diorama`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzdiorama`** *(한글형: `/zz디오라마` · 관리·레퍼런스 원본: `zzos/zz20diorama/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz20diorama\APPLIED_TECH_SBOM.md` (`/zz디오라마_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz20diorama\scripts\zzdiorama_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz20diorama\scripts\zzdiorama_engine.py" generate --dir "<대상폴더>" --title "<시뮬레이션_제목>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz20diorama\scripts\zzdiorama_engine.py" generate --dir "<대상폴더>" --title "백령도 해안 원반 VR" --preset coast
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz20diorama\scripts\zzdiorama_engine.py" info
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz20diorama\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz20diorama\references\`
