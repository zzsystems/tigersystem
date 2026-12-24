---
name: zzcmd
description: "규모(S/M/L)별 6대 기법(/grill-me·/plan·/graph·/goal·/loop·/dod) 적응형 지휘 + /zz03twinteam 조건부 자동 연동. (/zzcmd · /zz커맨드)"
---

# /zzcmd (= /zz커맨드 · 관리번호 #06 `/zz06cmd`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzcmd`** *(한글형: `/zz커맨드` · 관리·레퍼런스 원본: `zzos/zz06cmd/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\APPLIED_TECH_SBOM.md` (`/zz커맨드_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 작업 분석 -> 6대 기법 안배표 + /zz03twinteam 조건부 훅 판정/자동 실행
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\scripts\zzcmd_orchestrator.py" route --task "<작업목표>" --batch 1 --run-twinteam --dir "<작업폴더>"

# 2) /graph Mermaid DAG 생성 · /dod 성적서 · /loop 스마트 루프 판정
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\scripts\zzcmd_orchestrator.py" graph --title "<제목>" --steps "정렬,계획,모듈A,모듈B,통합" --parallel "모듈A,모듈B"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\scripts\zzcmd_orchestrator.py" loop-check --iter 1 --max-iter 5 --passed 3 --total 3 --same-error-streak 0
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\references\`
