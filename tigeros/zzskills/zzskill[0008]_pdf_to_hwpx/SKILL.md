---
name: ts02_001_zz_pdf_to_hwpx
description: "TigerSYSTEM 실전 확정 스킬 [ts02_001] (TigerSTUDIO > ts02_doc / 문서) PDF_HWPX_정밀복제 (v1.1). 대규모 보고서(농업전망 등) PDF 2벌식 분석 및 HWPX 무손실 변환 복제 (vf21~23) 별칭: /zzPDF복제, 호출: /zzPDF복제 또는 /zzrecall[ts02_001] 또는 /zzrecall[ts02*]"
---

# [ts02_001] PDF_HWPX_정밀복제 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts02_doc (문서)` ➔ `[....1] ts02_001`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts02_001_zz_pdf_to_hwpx/`  
> **단축 슬래시 별칭**: `/zzPDF복제`  
> **단일 호출**: `/zzrecall[ts02_001]`  
> **분야 일괄 호출**: `/zzrecall[ts02*]`  
> **진화·사례 추가**: `/zzassetization[ts02_001]`  
> **핵심 요약**: 대규모 보고서(농업전망 등) PDF 2벌식 분석 및 HWPX 무손실 변환 복제 (vf21~23)  
> **태그**: 문서, PDF, HWPX, 복제, vf21_23

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] 반드시 **템플릿 우선배치 2벌식 작업규칙(v4.0)**을 준수한다: **제1원본(골격·헤더/풋터·각주/미주·투명좌표 레이아웃 완전고정)** 완성·검증 전에는 제2원본(본문 텍스트·표 채움)으로 넘어가지 않는다.
- [ ] 사전 검증 패턴(`20대 청사진 사전검증패턴 명세서.json`)을 생략하고 일괄 변환(pdf2docx 단순 호출)만 실행하지 않는다.
- [ ] 복제 완료 후 원본 PDF와 복제본 PDF를 **페이지별 PNG 이미지로 1:1 전수 육안·정량 비교 감사**해야 완료로 인정한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 정밀 포렌식 & 20대 청사진 추출**: PyMuPDF로 원본 PDF의 여백·폰트·표·각주·헤더/풋터·위경도 투명좌표를 추출해 `사전검증패턴_명세서.json`과 `LAYOUT.md`를 작성한다.
2. **2단계 — 제1원본(골격 레이아웃) 빌드 & 검증**: `build_draft1_skeleton.py` + `apply_layout_master_with_headers_footers.py` + `apply_footnote_principles_perfect.py`로 제1원본 DOCX/PDF를 만들고 `audit_full_footers.py`로 검증한다.
3. **3단계 — 제2원본(정밀 본문·표 채움) 빌드**: `build_draft2_master.py` + `apply_complete_surgical_calibration.py`로 텍스트·통계표·차트를 오차 0%로 이식한다.
4. **4단계 — HWPX 확장 변환 (필요 시)**: 검증된 DOCX/구조화 XML을 대한민국 표준 HWPX(`vf23` 파이프라인)로 무손실 변환한다.
5. **5단계 — 1:1 전수 감사 보고서 발행**: `audit_assets.py` 및 페이지별 비교 PNG를 생성하고 `1대1_전수감사보고서.md` + `통합대장.md`를 함께 납품한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `process/build_draft1_skeleton.py` & `build_draft2_master_*.py` — 2벌식 골격/본문 빌더
- `process/apply_layout_master_with_headers_footers.py` & `apply_footnote_principles_perfect.py`
- `process/audit_assets.py` & `audit_full_footers.py` — 자동 전수 감사 하네스
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] 원본 PDF와 복제본 PDF의 총 페이지 수 및 페이지별 끝줄(페이지 넘김 위치)이 100% 일치하는가?
- [ ] 헤더·풋터·쪽번호·각주/미주·표 테두리·수치 오타가 0건인가?
- [ ] 페이지별 비교 PNG 및 `전수감사보고서.md`가 생성되어 육안 검증을 통과했는가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts02_001`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
