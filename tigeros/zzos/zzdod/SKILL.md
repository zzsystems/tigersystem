---
name: zzdod
description: "SOW 완료기준(C01..CM)을 실측 증거·물리파일로 1:1 채점해 가짜 완료 0% 차단·성적서 발행. (/zzdod · /zz완료체크)"
---

# /zzdod (= /zz완료체크 · 관리번호 #12 `/zz12dod`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzdod`** *(한글형: `/zz완료체크` · 관리·레퍼런스 원본: `zzos/zz12dod/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz12dod\APPLIED_TECH_SBOM.md` (`/zz완료체크_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz12dod\scripts\zzdod_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz12dod\scripts\zzdod_engine.py" template --dir "<현재_작업폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz12dod\scripts\zzdod_engine.py" check `
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz12dod\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz12dod\references\`
