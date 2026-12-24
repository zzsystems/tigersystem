---
name: zzstart
description: "CLI 순차 시동(/usage→/model→/resume)·IDE 우측패널 접힘·한글 방어·/zz04uriteam 경량 브리핑 연동. (/zzstart · /zz시작)"
---

# /zzstart (= /zz시작 · 관리번호 #02 `/zz02start`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzstart`** *(한글형: `/zz시작` · 관리·레퍼런스 원본: `zzos/zz02start/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz02start\APPLIED_TECH_SBOM.md` (`/zz시작_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 터미널 직통 순차 시동 (우측패널 접힘 -> 한글방어 -> 우리팀 경량 브리핑 -> /usage -> /model -> /resume -> agy 진입)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz02start\scripts\zzstart_cli.py"

# 2) 이미 열린 agy 대화창 내 비대화형 시동 브리핑
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz02start\scripts\zzstart_cli.py" --in-session

# 3) Dry-Run 안전 점검 (우리팀 훅 포함)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz02start\scripts\zzstart_cli.py" --dry-run
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz02start\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz02start\references\`
