---
name: zz02start
description: "CLI 순차 시동(/usage→/model→/resume)·IDE 우측패널 접힘·한글 방어·/zz04uriteam 경량 브리핑 연동. (/zz02start · /zz시작)"
---

# /zz02start (= /zzstart · /zz시작) — TigerOS v3.0 순차 시동 엔진 (`v3.0`)

> **공식 4조 1셋트**: `/zz02start` · `/zzstart` · `/zz시작` · `/zz시작_적용기법`  
> **1:1 경량 연동**: `STEP 0.7`에서 **`/zz04uriteam` (`/zz우리팀`)** 고정업무 3~5줄 브리핑을 `~0.03초` 로컬 JSON 조회로 자동 표시 *(생략 시 `--no-uriteam`)*  
> **자립 실행 엔진**: [scripts/zzstart_cli.py](./scripts/zzstart_cli.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 터미널 직통 순차 시동 (우측패널 접힘 -> 한글방어 -> 우리팀 경량 브리핑 -> /usage -> /model -> /resume -> agy 진입)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz02start\scripts\zzstart_cli.py"

# 2) 이미 열린 agy 대화창 내 비대화형 시동 브리핑
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz02start\scripts\zzstart_cli.py" --in-session

# 3) Dry-Run 안전 점검 (우리팀 훅 포함)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz02start\scripts\zzstart_cli.py" --dry-run
```

## 2. 절대 헌법 & 레퍼런스 (Progressive Disclosure)
- `conversation/` 100% 토씨 무손실 원문 기록 원칙 및 우측 패널 접힘 상세: [references/STARTUP_SPEC.md](./references/STARTUP_SPEC.md)
- 평가 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "<본폴더>" --with-opensource`)
