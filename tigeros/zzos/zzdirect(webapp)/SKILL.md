---
name: zzdirect(webapp)
description: "UI/UX 조립·인터랙티브 대시보드·무료배포 실시간 Direct 웹앱 스튜디오($0 SOTA). (/zzdirect(webapp) · /zz다이렉트(webapp))"
---

# /zzdirect(webapp) (= /zz다이렉트(webapp) · 관리번호 #26 `/zz26direct(webapp)`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzdirect(webapp)`** *(한글형: `/zz다이렉트(webapp)` · 관리·레퍼런스 원본: `zzos/zz26direct(webapp)/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\APPLIED_TECH_SBOM.md` (`/zz다이렉트(webapp)_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\scripts\zzdirect_webapp_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\scripts\zzdirect_webapp_engine.py" generate --dir "<대상폴더>" --title "zz26direct_webapp"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\scripts\zzdirect_webapp_engine.py" stack
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\scripts\zzdirect_webapp_engine.py" audit
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zz_dual_hub_builder.py" build --domain webapp --out-dir "<출력폴더>"
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\references\`
