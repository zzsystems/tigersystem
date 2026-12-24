---
name: zzpertcpm
description: "KS A 0005·ISO 5457/7200 A3 공학 도면 양식 PERT-CPM 임계경로 계산·현재단계 표시 엔진. (/zzpertcpm · /zz공정도)"
---

# /zzpertcpm (= /zz공정도 · 관리번호 #52 `/zz52pertcpm`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzpertcpm`** *(한글형: `/zz공정도` · 관리·레퍼런스 원본: `zzos/zz52pertcpm/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\APPLIED_TECH_SBOM.md` (`/zz공정도_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 어느 프로젝트 폴더에서나 PERT_CPM.json 초기화
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" init --dir "<프로젝트폴더>" --title "<프로젝트명>" --days 30

# 2) KS/ISO A3 공정도 출고 (SVG + 4200x2970 PNG + A3 가로 PDF + 정량 요약 MD)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" render --spec "<PERT_CPM.json>" --out-dir "<출력폴더>"

# 3) 현재 단계·진척률 갱신 및 A3 도면 즉시 재작도
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" update --spec "<PERT_CPM.json>" --id N02 --status ACTIVE --pct 50

# 4) 터미널 즉시 공정·임계경로 상태 조회 (미지정 시 현재 폴더 또는 영구등대 마스터 공정 자동 탐지)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" status
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\references\`
