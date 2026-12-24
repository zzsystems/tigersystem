---
name: zzmodal
description: "Modal 클라우드 GPU(T4/L4/A10G/A100) 서버리스 오프로드 및 HF 이중화($0 발열·제로토큰). (/zzmodal · /zz모달)"
---

# /zzmodal (= /zz모달 · 관리번호 #32 `/zz32modal`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzmodal`** *(한글형: `/zz모달` · 관리·레퍼런스 원본: `zzos/zz32modal/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\APPLIED_TECH_SBOM.md` (`/zz모달_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" status
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" catalog
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" scaffold --template flux --dir "<현재_작업폴더>"
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\references\`
