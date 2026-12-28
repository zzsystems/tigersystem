# /zz62foldername (= /zzfoldername · /zz폴더명) — SOTA 오픈소스 적용기법 & Clean-Room SBOM

> **생성 엔진**: ZZ-OS `[36] /zz36sota` + `[19] /zz19opensource`  
> **작성 일자**: 2026-12-28  
> **핵심 원칙**: Python 3 표준 라이브러리 전용(`$0`) · 외부 패키지 0개 · 타사 불법복제·도용 0% Clean-Room 독자 구현

---

## 1. 채택 오픈소스 & 라이선스 명세 (SBOM)

| 구성요소 | 채택 기술 | 라이선스 | Clean-Room 근거 |
| :--- | :--- | :---: | :--- |
| CLI 폴더명 자동변환 엔진 | Python 3 Standard Library (`pathlib`, `re`, `json`, `argparse`) | `PSF-2.0` (Permissive) | 외부 유료/Copyleft 의존 0건 · 100% 독자 설계 |
| 웹앱 실시간 폴더명 연동 | Vanilla HTML5 / CSS3 / ES2022 + Web Blob API | `W3C/ECMA Open Standard` | 외부 CDN 0건 · 오프라인 자립 실행 |
| PC 일괄 적용 스크립트 | Windows CMD UTF-8 (`chcp 65001`) 배치 생성기 | `Public Standard` | 교육생 1클릭 로컬 실행 · 유료 API `$0` |

## 2. Clean-Room 5중 방어 체크리스트
- [x] **G1 SOTA 품질**: OS 금지문자 정제·번호 접두사 불변 보존·이력 로깅(`.zzfoldername_history.json`)·웹앱 양방향 동기화
- [x] **G2 Permissive 전용**: PSF-2.0 / W3C 공개 표준 전용 (GPL/AGPL/NC 0건)
- [x] **G3 타사 복제 0%**: 100% 독자 Clean-Room 코드 및 명세 작성
- [x] **G4 로컬 오프로드 `$0`**: LLM 토큰 0 소모 결정론적 실행
- [x] **G5 SBOM 즉시 증명**: 본 문서 + `zzsota_engine.py verify --with-opensource` 100% PASS
