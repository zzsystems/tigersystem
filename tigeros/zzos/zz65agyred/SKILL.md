---
name: zz65agyred
description: "Antigravity Ultra 5대 레드팀 사각지대(Labs종속·2-Tier쿼터·SPOF·Bit-Rot·개인vs기업보안) 상시 감사·처방 엔진. (/zzagyred · /zz안티레드)"
---

# /zz65agyred (= /zzagyred · /zz안티레드) — TigerOS v4.0 Antigravity 5대 레드팀 방어막

> **공식 4조 1셋트**: `/zz65agyred` · `/zzagyred` *(활성 표준)* · `/zz안티레드` · `/zz안티레드_적용기법`  
> **단독 책임**: Antigravity CLI Ultra 중심 1인/기업 공장 운영 시 발생할 수 있는 **5대 구조적 사각지대**를 프로젝트 착수·완료 시점에 자동 진단·차단한다.  
> **자립 실행 엔진**: [scripts/zzagyred_engine.py](./scripts/zzagyred_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 대상 프로젝트 5대 레드팀 방어막 100점 정량 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz65agyred\scripts\zzagyred_engine.py" audit --dir "<대상폴더>"

# 2) 작업 유형별 2-Tier 쿼터(Helium+스크립트 80% / Neon·Carbon 20%) 배분 처방
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz65agyred\scripts\zzagyred_engine.py" quota --task "<작업명>" --parallel 4

# 3) 엔진 자가 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz65agyred\scripts\zzagyred_engine.py" verify
```

## 2. 5대 불변 레드팀 방어 게이트 (`AR-01 ~ AR-05`)
1. **`AR-01` Google Labs 종속 차단**: Labs(`Flow`/`Stitch`/`Pillowfort`)는 영감·시제품용, 핵심 본체는 Clean-Room `$0` 로컬 엔진으로 내재화
2. **`AR-02` 2-Tier 쿼터 배분**: 단순 파싱·변환·검증은 `0토큰 Python 스크립트 + 경량 모델(Helium)`(80%), 핵심 설계·난제 돌파만 `Neon/Carbon`(20%)
3. **`AR-03` SPOF & Blind 교차검증**: 중요 보고·납품 전 로컬 `/zzllm(A.X 7B)` 또는 독립 타사 모델 1개로 Blind 2차 채점
4. **`AR-04` Bit-Rot & ToS 이중트랙 분리**: `R&D·강의용($0)`과 `기업 정식납품용(SLA·공식라이선스)` 트랙 분리 + `/zzverify` 연동
5. **`AR-05` 개인계정 vs 기업보안 필터**: 기밀 원본은 로컬 `/zzllm`(외부 전송 0%) 사전 비식별 후 클라우드 투입 + `/zzforbiz` 연동

## 3. 상세 레퍼런스 (Progressive Disclosure)
- 상세 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · 평가 시험지: [evals/evals.json](./evals/evals.json) · SBOM: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
