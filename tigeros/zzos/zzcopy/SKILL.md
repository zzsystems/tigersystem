---
name: zzcopy
description: "Win+Shift+S 클립보드 화면 캡처·텍스트를 zzcopy/[NNN]로 추출해 즉시 시각 판독·보고. (/zzcopy · /zz복사)"
---

# /zzcopy (= /zz복사 · 관리번호 #07 `/zz07copy`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzcopy`** *(한글형: `/zz복사` · 관리·레퍼런스 원본: `zzos/zz07copy/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy\APPLIED_TECH_SBOM.md` (`/zz복사_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy\scripts\zzcopy_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy\scripts\zzcopy_engine.py" grab --dir "<현재_작업폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy\scripts\zzcopy_engine.py" grab --dir "<현재_작업폴더>" --screen
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy\scripts\zzcopy_engine.py" report --dir "<현재_작업폴더>" --title "zzcopy_답변보고서" --capture "<저장경로>" --body "<분석내용>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy\scripts\zzcopy_engine.py" status --dir "<현재_작업폴더>"
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy\references\`
