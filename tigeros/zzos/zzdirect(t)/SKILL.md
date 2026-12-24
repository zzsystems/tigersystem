---
name: zzdirect(t)
description: "기획서·보고서·교안·HWPX/DOCX/PDF 실시간 Direct 문서 조판 스튜디오($0 SOTA). (/zzdirect(t) · /zz다이렉트(t))"
---

# /zzdirect(t) (= /zz다이렉트(t) · 관리번호 #27 `/zz27direct(t)`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzdirect(t)`** *(한글형: `/zz다이렉트(t)` · 관리·레퍼런스 원본: `zzos/zz27direct(t)/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz27direct(t)\APPLIED_TECH_SBOM.md` (`/zz다이렉트(t)_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz27direct(t)\scripts\zzdirect_t_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz27direct(t)\scripts\zzdirect_t_engine.py" generate --dir "<대상폴더>" --title "zz27direct_t"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz27direct(t)\scripts\zzdirect_t_engine.py" stack
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz27direct(t)\scripts\zzdirect_t_engine.py" audit
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zz_dual_hub_builder.py" build --domain t --out-dir "<출력폴더>"
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz27direct(t)\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz27direct(t)\references\`
