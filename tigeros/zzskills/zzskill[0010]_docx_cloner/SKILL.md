---
name: ts02_003_zz_docx_cloner
description: "TigerSYSTEM 실전 확정 스킬 [ts02_003] (TigerSTUDIO > ts02_doc / 문서) DOCX_외과복제엔진 (v1.1). ISO9001/37001 등 MS Word(DOCX) OOXML 레벨 무손실 구조 복제 (vf04~05) 별칭: /zz워드복제, 호출: /zz워드복제 또는 /zzrecall[ts02_003] 또는 /zzrecall[ts02*]"
---

# [ts02_003] DOCX_외과복제엔진 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts02_doc (문서)` ➔ `[....1] ts02_003`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts02_003_zz_docx_cloner/`  
> **단축 슬래시 별칭**: `/zz워드복제`  
> **단일 호출**: `/zzrecall[ts02_003]`  
> **분야 일괄 호출**: `/zzrecall[ts02*]`  
> **진화·사례 추가**: `/zzassetization[ts02_003]`  
> **핵심 요약**: ISO9001/37001 등 MS Word(DOCX) OOXML 레벨 무손실 구조 복제 (vf04~05)  
> **태그**: 문서, DOCX, ISO, OOXML, vf04

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] MS Word(DOCX) 스타일 시트(`styles.xml`, `numbering.xml`, `header/footer`)를 파괴하는 단순 텍스트 재작성을 금지하고 **OOXML zip 레벨 외과수술**을 원칙으로 한다.
- [ ] 텍스트 치환(회사명·인증규격·개정번호 변경 등) 시 XML Run 파편화(`w:r` 쪼개짐)로 인한 누락·겹침을 막기 위해 반드시 **Run Merging** 후 치환한다.
- [ ] 납품 시 반드시 `.docx` + 공인 변환 `.pdf` + `100%무손실복제 검증보고서.md` + `통합총괄대장.md` 4종 세트를 발행한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 원본 OOXML 구조 진단**: 대상 DOCX(ISO9001/37001 매뉴얼·절차서·사규 등)의 헤더·풋터·다단 표·PositionalTab·이미지 구조를 분석한다.
2. **2단계 — 치환 매핑표 & Run Merging 적용**: `src/docx_cloner_engine.py`로 문단/표/머리글/바닥글 전체의 쪼개진 XML Run을 병합한 뒤 신규 회사명·표준 문구로 정밀 치환한다.
3. **3단계 — 잔존 원문 0% 검증**: `test_text_clone.py` / `test_proc_clone.py`로 이전 회사명·구 문서번호 잔존이 0건인지 전수 스캔한다.
4. **4단계 — PDF 변환 & 시각 대조**: Word COM/LibreOffice로 PDF를 생성하고 표 깨짐·페이지 밀림이 없는지 전 페이지 확인한다.
5. **5단계 — 검증보고서 & 통합총괄대장 발행**: ISO 인증 심사 대응 수준의 공식 복제 검증 보고서를 작성한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `src/docx_cloner_engine.py` — OOXML 직접 파싱·Run Merging 외과복제 엔진
- `i-plan/CLONER_SKILL_ARCHITECTURE.md` — DOCX 무손실 복제 아키텍처 명세
- `scratch/test_text_clone.py` & `test_proc_clone.py` — 잔존 텍스트·절차서 검증기
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] 원본 회사명·구 문서번호·구 날짜 잔존 검색 결과가 0건인가?
- [ ] 머리글·바닥글·개정이력표·결재란·다단 표의 레이아웃이 100% 보존되었는가?
- [ ] `.docx` + `.pdf` + `검증보고서.md` + `통합총괄대장.md` 4종이 모두 정상 생성되었는가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts02_003`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
