---
name: tf01_002_zz_rhino_3d_review
description: "TigerSYSTEM 실전 확정 스킬 [tf01_002] (TigerFACTORY > tf01_cad / 캐드) 라이노_3D도면검토 (v1.1). Rhino 3D·Grasshopper·CAD 도면 정밀 검토 및 KS/ISO A3 설명도 자동 검증 파이프라인 (MOTHERSKILL10) 별칭: /zz라이노검토, 호출: /zz라이노검토 또는 /zzrecall[tf01_002] 또는 /zzrecall[tf01*]"
---

# [tf01_002] 라이노_3D도면검토 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerFACTORY` ➔ `[...1] tf01_cad (캐드)` ➔ `[....1] tf01_002`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/tf01_002_zz_rhino_3d_review/`  
> **단축 슬래시 별칭**: `/zz라이노검토`  
> **단일 호출**: `/zzrecall[tf01_002]`  
> **분야 일괄 호출**: `/zzrecall[tf01*]`  
> **진화·사례 추가**: `/zzassetization[tf01_002]`  
> **핵심 요약**: Rhino 3D·Grasshopper·CAD 도면 정밀 검토 및 KS/ISO A3 설명도 자동 검증 파이프라인 (MOTHERSKILL10)  
> **태그**: 캐드, 라이노, Rhino, 3D, 도면검토, MS10

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] Rhino 3D 모델 수정 전 반드시 `begin_undo_group` / 원본 레이어 백업을 확보하고, 임의로 원본 지오메트리를 파괴하지 않는다.
- [ ] 도면 검토(건강검진)는 감으로 판단하지 않고 **정량 측정(`measure_objects`, `analyze_objects`, 간섭·열린 서피스·치수 공차)** 근거를 반드시 보고서에 포함한다.
- [ ] 최종 납품 도면은 비전공자도 1초 만에 파악 가능한 **조립도(Lv.1→Lv.0) + 부분조립도(Lv.2→Lv.1) 설명도 스타일 A3 PDF**를 기준으로 한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — Rhino 문서 구조 & 레이어 진단**: Rhino MCP(`get_document_summary`, `get_objects`)로 레이어·객체·단위계·열린 폴리서피스를 전수 스캔한다.
2. **2단계 — 3D 형상 건강검진(정밀 검토)**: `MS10.01_건강검진(A)/(B)` 패턴에 따라 치수 오차·부품 간섭·누락 부품·제작 공차(3D프린팅/CNC)를 정량 감사한다.
3. **3단계 — Grasshopper / RhinoCommon 자동 보정**: 반복 수정이나 파라메트릭 규격 조정은 Grasshopper 그래프(`gh_build_graph`) 또는 스크립트로 무인 처리한다.
4. **4단계 — 다각도 뷰포트 캡처 & A3 설명도 발행**: `capture_viewport`로 정면/평면/측면/등각 3D 뷰를 뽑아 ERP BOM 표와 함께 KS/ISO A3 전자도면집 PDF를 완성한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `MOTHERSKILL10_Rhino(도면검토)/MS10.01~02_건강검진(A)/(B)` — Rhino 3D 도면 건강검진 레퍼런스
- `TigerFACTORY/tf01_cad/vault_ms10_rhino_cad/VAULT_LINK_DNA.json` — 101개 프로젝트 직결 인덱스
- Rhino MCP + Grasshopper 50+ 자동화 도구 연동 규격
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] 열린 서피스(Naked Edges)·부품 간섭·치수 공차 초과 항목이 전수 리포트되었는가?
- [ ] 3단계 ERP BOM(Lv.0 완제품 ◀ Lv.1 조립품 ◀ Lv.2 부품) 누락·중복률이 0%인가?
- [ ] 다각도 뷰포트 캡처 및 최종 검토 보고서(PDF/MD)가 정상 생성되었는가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`tf01_002`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
