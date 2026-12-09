---
name: ts05_001_zz_ai_data_pipeline
description: "TigerSYSTEM 실전 확정 스킬 [ts05_001] (TigerSTUDIO > ts05_data / 데이터) AI_데이터분석_파이프라인 (v1.1). 대규모 정형/비정형 데이터 수집·자동 정제·시각화·DB 적재 통합 AI 데이터 파이프라인 (MOTHERSKILL5.0) 별칭: /zzAI데이터, 호출: /zzAI데이터 또는 /zzrecall[ts05_001] 또는 /zzrecall[ts05*]"
---

# [ts05_001] AI_데이터분석_파이프라인 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts05_data (데이터)` ➔ `[....1] ts05_001`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts05_001_zz_ai_data_pipeline/`  
> **단축 슬래시 별칭**: `/zzAI데이터`  
> **단일 호출**: `/zzrecall[ts05_001]`  
> **분야 일괄 호출**: `/zzrecall[ts05*]`  
> **진화·사례 추가**: `/zzassetization[ts05_001]`  
> **핵심 요약**: 대규모 정형/비정형 데이터 수집·자동 정제·시각화·DB 적재 통합 AI 데이터 파이프라인 (MOTHERSKILL5.0)  
> **태그**: 데이터, AI데이터, 분석, DB, 대시보드, MS5

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] 원천 데이터(CSV/Excel/JSON/DB)의 스키마 매핑(`Schema Mapping`) 및 결측치·중복·타입 프로파일링 없이 분석·적재 코드를 먼저 작성하지 않는다.
- [ ] 프로덕션 DB·테이블 삭제(`DROP`/`TRUNCATE`/조건 없는 `DELETE`)는 반드시 본부장님 명시 승인 없이는 절대 실행하지 않는다.
- [ ] DB 키·API 자격증명은 코드에 절대 하드코딩하지 않고 환경변수(`SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY` 등)로만 주입한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 데이터 자산 탐색 & 스키마 매핑**: 입력 파일/DB의 컬럼·타입·키·결측률·이상치를 자동 진단하고 표준 타깃 스키마와 1:1 매핑한다.
2. **2단계 — 자동 정제(Auto-Cleaning) 파이프라인**: 인코딩(CP949/UTF-8)·날짜 포맷·숫자 콤마·중복 행을 표준 Python/SQL로 무손실 정제한다.
3. **3단계 — 통계·ML 분석 및 인사이트 도출**: 기술통계·시계열·세그먼트 분석과 교차검증을 수행해 의사결정 핵심 지표를 도출한다.
4. **4단계 — DB 멱등 UPSERT 적재**: Supabase PostgreSQL / BigQuery에 `on_conflict` 멱등 적재하고 행 수·합계 정합성을 대조한다.
5. **5단계 — 인터랙티브 대시보드 & 보고서**: React/Vite 또는 단일 HTML 차트 대시보드와 요약 보고서를 산출한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `MOTHERSKILL5.0_AI-DATA/` — 107개 실전 AI 데이터 프로젝트 레퍼런스 창고
- `sql/tigersystem_schema.sql` & `engine/supabase_sync.py` — Supabase RLS·멱등 UPSERT 표준
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] 원본 대비 적재 후 행 수·핵심 합계(Sum/Count) 오차가 0%인가?
- [ ] 결측치·인코딩 깨짐·중복 키 오류가 0건인가?
- [ ] 코드 내 비밀번호·API 키 하드코딩이 0건인가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts05_001`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
