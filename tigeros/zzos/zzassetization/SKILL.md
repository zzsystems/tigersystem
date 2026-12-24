---
name: zzassetization
description: "검증된 기법을 네이티브 스킬로 리메이크해 /zz15skills 금고([0001~9999])에 SHA-256 봉인 등록. (/zzassetization · /zz자산등록)"
---

# /zzassetization (= /zz자산등록 · 관리번호 #14 `/zz14assetization`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzassetization`** *(한글형: `/zz자산등록` · 관리·레퍼런스 원본: `zzos/zz14assetization/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz14assetization\APPLIED_TECH_SBOM.md` (`/zz자산등록_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz14assetization\scripts\zzassetization_bridge.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz14assetization\scripts\zzassetization_bridge.py" list
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz14assetization\scripts\zzassetization_bridge.py" register `
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz14assetization\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz14assetization\references\`
