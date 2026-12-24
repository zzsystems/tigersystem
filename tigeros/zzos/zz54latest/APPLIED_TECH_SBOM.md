# APPLIED_TECH_SBOM — ZZ-OS [54] `/zz54latest` (`/zzlatest` · `/zz최신콘텐츠`)

> **준수 규격**: `/zz36sota` (`/zzsota`) + `/zz19opensource` (`/zzopensource`) 100% Clean-Room Permissive `$0`  
> **등록일**: 2026-12-24 · **버전**: `v1.0`

## 1. 적용 기술 및 라이선스 명세 (SBOM)

| 계층 | 채택 기술 / 표준 | 라이선스 | 비용 | 역할 |
| :--- | :--- | :--- | :--- | :--- |
| 레이더 엔진 코어 | Python 3 Standard Library (`urllib.request`, `xml.etree.ElementTree`, `json`, `datetime`, `pathlib`, `re`) | **PSF-2.0** (Permissive) | `$0.00` | 무의존 실시간 공개 피드 수집, Permissive 라이선스 자동 필터링, MD/JSON 레이더 보고서 출고 |
| 공식 무료 공개 피드 | GitHub Public Search API · Hugging Face Hub Public API · arXiv Atom API · YouTube 공식 Atom RSS | **Public Open Standards / Atom 1.0** | `$0.00` | API 키·유료 구독 0원으로 최신 오픈소스·모델·논문·유튜브 기법 즉시 탐지 |
| 동적 웹 심층 수집 연계 | `/zztigerbot` (`#53`, Microsoft Playwright `Apache-2.0`) | **Apache-2.0** (Permissive) | `$0.00` | JS 렌더링이 필요한 최신 데모 페이지·문서의 구조화 추출 보조 |

## 2. Clean-Room 5중 방어 체크리스트
- [x] 유료 검색·트렌드·스크래핑 SaaS API 종속 `0건` (`$0.00` 자립)
- [x] GPL/AGPL 강제 전파 라이선스 및 비상업(NC) 모델 혼입 `0건`
- [x] CAPTCHA·로그인 우회 `0건` (100% 공식 공개 API·Atom RSS 표준만 사용)
- [x] `zzsota_engine.py verify --with-opensource` 및 `zzskillcreator_engine.py verify` 통과
