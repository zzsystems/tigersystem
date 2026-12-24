---
name: zz06cmd
description: "규모(S/M/L)별 6대 기법(/grill-me·/plan·/graph·/goal·/loop·/dod) 적응형 지휘 + /zz03twinteam 조건부 자동 연동. (/zz06cmd · /zz커맨드)"
---

# /zz06cmd (= /zzcmd · /zz커맨드) — TigerOS v3.0 적응형 지휘 오케스트레이터 (`v3.0`)

> **공식 4조 1셋트**: `/zz06cmd` · `/zzcmd` · `/zz커맨드` · `/zz커맨드_적용기법`  
> **조건부 `/zz03twinteam` 자동 연동 (부담 0% 설계)**:  
> - **`S` (소형)**: `/zz03twinteam` **OFF** *(초고속 단독 처리)*  
> - **`M` (표준)**: `/zz03twinteam` **경량 레드팀 게이트 ON** *(완료 직전 결함 1회 점검)*  
> - **`L` (대형·고위험)**: `/zz03twinteam` **풀 감독 + 독립 레드팀 자동 ON**  
> **자립 실행 엔진**: [scripts/zzcmd_orchestrator.py](./scripts/zzcmd_orchestrator.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 작업 분석 -> 6대 기법 안배표 + /zz03twinteam 조건부 훅 판정/자동 실행
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\scripts\zzcmd_orchestrator.py" route --task "<작업목표>" --batch 1 --run-twinteam --dir "<작업폴더>"

# 2) /graph Mermaid DAG 생성 · /dod 성적서 · /loop 스마트 루프 판정
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\scripts\zzcmd_orchestrator.py" graph --title "<제목>" --steps "정렬,계획,모듈A,모듈B,통합" --parallel "모듈A,모듈B"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\scripts\zzcmd_orchestrator.py" loop-check --iter 1 --max-iter 5 --passed 3 --total 3 --same-error-streak 0
```

## 2. 절대 금지선 & 레퍼런스 (Progressive Disclosure)
- 과잉 프로세스 금지(`S` 작업 트윈팀 OFF) · 동일 에러 3회 비상 브레이크 · 가짜 완료 0% · 무덮어쓰기
- 6대 기법 상세 매트릭스: [references/CMD_MATRIX.md](./references/CMD_MATRIX.md)
- 평가 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "<본폴더>" --with-opensource`)
