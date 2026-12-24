---
name: zzbasecamp
description: "프로젝트 베이스캠프·5대 폴더(conversation/prompt/zzcopy/result/upload)·채번 감사 일괄 구축. (/zzbasecamp · /zz베이스캠프)"
---

# /zzbasecamp (= /zz베이스캠프 · 관리번호 #01 `/zz01basecamp`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzbasecamp`** *(한글형: `/zz베이스캠프` · 관리·레퍼런스 원본: `zzos/zz01basecamp/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz01basecamp\APPLIED_TECH_SBOM.md` (`/zz베이스캠프_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz01basecamp\scripts\zzbasecamp_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz01basecamp\scripts\zzbasecamp_engine.py" init --dir "<대상폴더>" --pattern "BS00~99"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz01basecamp\scripts\zzbasecamp_engine.py" init --dir "<대상폴더>" --mode all
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz01basecamp\scripts\zzbasecamp_engine.py" audit --dir "<대상폴더>" --recursive
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz01basecamp\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz01basecamp\references\`
