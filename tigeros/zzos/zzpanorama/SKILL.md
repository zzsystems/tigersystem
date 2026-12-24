---
name: zzpanorama
description: "360도 외곽 서라운드 파노라마 모니터 벽을 장착한 초몰입 3D/VR 시뮬레이션 공간 생성. (/zzpanorama · /zz파노라마)"
---

# /zzpanorama (= /zz파노라마 · 관리번호 #21 `/zz21panorama`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzpanorama`** *(한글형: `/zz파노라마` · 관리·레퍼런스 원본: `zzos/zz21panorama/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama\APPLIED_TECH_SBOM.md` (`/zz파노라마_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama\scripts\zzpanorama_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama\scripts\zzpanorama_engine.py" generate --dir "<대상폴더>" --title "<시뮬레이션_제목>" --theme terrain
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama\scripts\zzpanorama_engine.py" generate --dir "<대상폴더>" --title "384관제실_360파노라마_VR" --theme command
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama\scripts\zzpanorama_engine.py" info
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama\references\`
