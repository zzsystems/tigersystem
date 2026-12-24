---
name: zzdirect(m)
description: "AI 작곡·편곡·보컬분리·마스터링 실시간 Direct 음악 스튜디오($0 Clean-Room SOTA). (/zzdirect(m) · /zz다이렉트(m))"
---

# /zzdirect(m) (= /zz다이렉트(m) · 관리번호 #25 `/zz25direct(m)`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzdirect(m)`** *(한글형: `/zz다이렉트(m)` · 관리·레퍼런스 원본: `zzos/zz25direct(m)/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)\APPLIED_TECH_SBOM.md` (`/zz다이렉트(m)_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)\scripts\zzdirect_m_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)\scripts\zzdirect_m_engine.py" generate --dir "<대상폴더>" --title "zz25direct_m"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)\scripts\zzdirect_m_engine.py" stack
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)\scripts\zzdirect_m_engine.py" audit
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zz_dual_hub_builder.py" build --domain m --out-dir "<출력폴더>"
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)\references\`
