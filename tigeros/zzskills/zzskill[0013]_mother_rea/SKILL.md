---
name: ts06_001_zz_mother_rea
description: "TigerSYSTEM 실전 확정 스킬 [ts06_001] (TigerSTUDIO > ts06_system / 시스템) 마더REA_역공학엔진 (v1.1). MOTHERSKILL 4.0·6.0 기반 증거 추출·Smart Loop 자율 재구현 모태 엔진 별칭: /zz마더REA, 호출: /zz마더REA 또는 /zzrecall[ts06_001] 또는 /zzrecall[ts06*]"
---

# [ts06_001] 마더REA_역공학엔진 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts06_system (시스템)` ➔ `[....1] ts06_001`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts06_001_zz_mother_rea/`  
> **단축 슬래시 별칭**: `/zz마더REA`  
> **단일 호출**: `/zzrecall[ts06_001]`  
> **분야 일괄 호출**: `/zzrecall[ts06*]`  
> **진화·사례 추가**: `/zzassetization[ts06_001]`  
> **핵심 요약**: MOTHERSKILL 4.0·6.0 기반 증거 추출·Smart Loop 자율 재구현 모태 엔진  
> **태그**: 시스템, 역공학, REA, MOTHERSKILL

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] 추측만으로 코드를 재구현하지 않는다 — 반드시 타깃(바이너리/ASAR/JS/앱/문서)에서 **실측 증거(Evidence)와 Pseudo 설계**를 먼저 확보한다.
- [ ] 무조건 10~100회 맹목적 루프를 돌리지 않고 **Smart Loop Protocol(조기탈출: 0-Error 달성 즉시 종료 / 비상브레이크: 동일 오류 3회 반복 시 구조 재설계)**을 엄수한다.
- [ ] 접근 통제 우회·저작권 불법 복제·인증 우회 용도로는 절대 사용하지 않으며, 합법적 분석·클린룸 재구현·교육 목적만 수행한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 증거(Evidence) 추출 및 구조 해부**: 대상 아키텍처·입출력 인터페이스·핵심 알고리즘 흐름을 증거 기반으로 추출한다.
2. **2단계 — 클린룸 Pseudo 설계 & 변곡점 정렬**: 핵심 설계 의사결정 3가지를 확정하고 목표 DoD(완료 기준)와 테스트 하네스를 먼저 정의한다.
3. **3단계 — Smart Loop 자율 재구현**: `구현 → 자동 테스트 실행 → 실패 원인 수정` 사이클을 0-Error PASS까지 자율 순환한다.
4. **4단계 — 3종 문서화 (MD + Typst PDF + 페이지 PNG)**: `MS4.0_01` 표준에 따라 원리 해설서·심층 기술편·비교분석을 Typst(`.typ`→`.pdf`→페이지별 `.png`)로 시각화 검증한다.
5. **5단계 — TigerSYSTEM 스킬 승격**: 재사용 가치가 확정되면 `/zz이름 등록해줘`로 1체형 스킬에 봉인한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `MOTHERSKILL4.0` & `MS4.0_01_REA근본원리` — REA 원리·심층 기술서·Typst 템플릿
- `MS4.0_02_하네스_루프_그래프` — Smart Loop · DAG · 검증 하네스 표준
- `MOTHERSKILL6.0_CLI-Anything` — CLI 무인 오케스트레이션 래퍼
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] 재구현 코드의 단위·통합 테스트가 100% PASS인가?
- [ ] 증거 문서·기술 참고서·완료 보고서(PDF/PNG 포함)에 누락·깨짐이 0건인가?
- [ ] 무한 루프 없이 Smart Loop 조기탈출 조건으로 깨끗하게 수렴했는가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts06_001`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
