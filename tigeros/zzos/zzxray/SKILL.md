---
name: zzxray
description: "디스크 저장용량 X-레이 관제 및 300GB 경고·100GB 위험경보·야간 프리플라이트 점검. (/zzxray · /zz엑스레이)"
---

# /zzxray (= /zz엑스레이 · 관리번호 #13 `/zz13xray`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzxray`** *(한글형: `/zz엑스레이` · 관리·레퍼런스 원본: `zzos/zz13xray/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray\APPLIED_TECH_SBOM.md` (`/zz엑스레이_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray\scripts\zzxray_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray\scripts\zzxray_engine.py" scan
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray\scripts\zzxray_engine.py" watch --interval 60
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray\scripts\zzxray_engine.py" preflight --min-gb 300
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray\references\`
