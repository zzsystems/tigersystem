---
name: ts03_001_zz_web_cloner
description: "TigerSYSTEM 실전 확정 스킬 [ts03_001] (TigerSTUDIO > ts03_webapp / 웹/앱) 웹페이지_1대1_클론 (v1.1). 웹 프론트엔드·대시보드·노트북LM UI 1:1 무손실 복제 및 주제 전환 (vf01~06) 별칭: /zz웹클론, 호출: /zz웹클론 또는 /zzrecall[ts03_001] 또는 /zzrecall[ts03*]"
---

# [ts03_001] 웹페이지_1대1_클론 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts03_webapp (웹/앱)` ➔ `[....1] ts03_001`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts03_001_zz_web_cloner/`  
> **단축 슬래시 별칭**: `/zz웹클론`  
> **단일 호출**: `/zzrecall[ts03_001]`  
> **분야 일괄 호출**: `/zzrecall[ts03*]`  
> **진화·사례 추가**: `/zzassetization[ts03_001]`  
> **핵심 요약**: 웹 프론트엔드·대시보드·노트북LM UI 1:1 무손실 복제 및 주제 전환 (vf01~06)  
> **태그**: 웹앱, HTML, 클론, vf01_06

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] 복제 완료 후 반드시 **`zero_trace_verifier.py`**로 원본 사이트의 브랜드명·도메인·이미지 링크·트래커 잔존 **0건(Zero-Trace)**을 증명해야 한다.
- [ ] UI 구조(`index.html`, `main.js`, CSS)와 콘텐츠 데이터(`src/js/data.js`)를 100% 분리하여 주제만 바꿔도 즉시 재사용 가능하게 설계한다.
- [ ] 브라우저 눈대중 확인만으로 끝내지 않고 **`test_ui_playwright.py`**로 데스크톱·모바일·모달·검색 인터랙션을 자동 검증하고 스크린샷을 남긴다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 타깃 웹 정밀 분석**: 원본 사이트의 그리드·색상 토큰·컴포넌트·모달·검색 흐름을 `01_analysis.md`로 구조화한다.
2. **2단계 — 신규 주제 데이터 통합 설계**: 신규 브랜드/작가/콘텐츠 자산을 `02_integration_plan.md`와 `src/js/data.js`로 깔끔히 구조화한다.
3. **3단계 — Self-Contained 반응형 빌드**: 외부 깨지는 CDN 의존을 제거하고 PC/모바일 반응형 HTML/CSS/JS(또는 React+Vite)로 1:1 재구현한다.
4. **4단계 — 로컬 서버 + Playwright 자동 UI 검증**: `test_server.py` 기동 후 `test_ui_playwright.py`로 메인·라이트박스 모달·검색 레이어 동작을 검증하고 `[001]~[004].png` 증거 스크린샷을 저장한다.
5. **5단계 — Zero-Trace 감사 & 최종 보고**: `zero_trace_verifier.py` 0건 통과 후 `[005]_FINAL_REPORT.md`를 발행한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `command/test_server.py` — 로컬 정적/동적 검증 서버
- `command/test_ui_playwright.py` — Playwright 자동 UI·모달·반응형 검증 및 스크린샷 캡처
- `command/zero_trace_verifier.py` — 원본 흔적 0% 자동 감사기
- `src/js/data.js` & `src/js/main.js` — 데이터 분리형 프론트엔드 템플릿
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] `zero_trace_verifier.py` 실행 결과 원본 도메인·브랜드·외부 링크 잔존이 0건인가?
- [ ] `test_ui_playwright.py` 실행 시 브라우저 콘솔 에러 0건, 깨진 이미지(404) 0건인가?
- [ ] 메인·모달·검색·모바일 뷰포트 스크린샷이 모두 정상 렌더링되었는가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts03_001`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
