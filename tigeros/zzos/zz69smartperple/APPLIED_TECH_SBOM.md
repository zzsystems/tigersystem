# APPLIED_TECH_SBOM — `/zz69smartperple` (`/zzsmartperple` · `/zz스마트퍼플`)

> **적용 방어막**: `/zz36sota` (`/zzsota`) + `/zz19opensource` (`/zzopensource`) 100% Clean-Room Permissive `$0` 표준  
> **등록 번호**: ZZ-OS `#69` (`zz69smartperple` · `zzsmartperple` · `zz스마트퍼플` · `zz스마트퍼플_적용기법`)  
> **생성 일시**: 2026-12-30

---

## 1. 오픈소스 SBOM (Software Bill of Materials)

| 구성 요소 | 역할 | 라이선스 | 비용 | Clean-Room 근거 |
|---|---|---|---|---|
| **Python 3 Standard Library** (`urllib`, `concurrent.futures`, `xml.etree`, `hashlib`, `math`, `re`, `json`, `os`) | 6대 공개 소스 병렬 수집, Bing News 직접 URL 언래핑, Okapi BM25 + 문자/단어 TF-IDF RRF 스팬 랭킹, 5~20회 100항목 97%×97% 수렴·자동폐기 게이트(`zz97gate_engine.py`) | PSF License (Permissive) | `$0.00` | 외부 유료 SDK 0건 · 100% 독자 코드 |
| **BeautifulSoup4 (`bs4`)** *(선택 가속 · 미설치 시 stdlib HTMLParser 폴백)* | 공개 원문 HTML 본문·문단 정독 추출 | MIT License | `$0.00` | Permissive 허용, 무설치 폴백 내장 |
| **OpenAlex (CC0) · CrossRef · arXiv · Wikipedia (규정 UA) · GitHub Public API · Bing News RSS** | 유료 API 키 없는 `$0` 공개 학술·백과·오픈소스·직접 URL 뉴스 수집 | 공개 메타데이터 / 오픈 액세스 | `$0.00` | 공식 공개 엔드포인트 · 래퍼 URL 0건 |
| **기존 `/zz60smartresearch` 어댑터 연계** | Google Deep Research 대항마(`/zzsmartresearch`)와 Perplexity 대항마(`/zzsmartperple`)의 5~20회 100항목 97%×97% 공정 경쟁 배틀 실행 | TigerOS 내부 Clean-Room | `$0.00` | 비파괴 서브프로세스 연계 |

---

## 2. Clean-Room 5중 방어 체크리스트 (`/zz36sota`)

- **G1 (상용 동등·초월 신뢰도 강제)**: 100개 독립 검증 항목(`V001~V100`)에서 단 1항목이라도 격차 >= 3% 시 20회 완주, 최종 97% 항목에서 97% 이상 미달 시 물리 파일 자동 삭제(`os.remove`)로 권위 있는 결과물만 출고.
- **G2 (Permissive 라이선스 위생)**: PSF + MIT 전용. GPL/AGPL 본체 혼입 `0건`.
- **G3 (Clean-Room 불법복제 0%)**: Perplexity·Google의 소스코드·비공개 API·상표·UI 복사 `0건`.
- **G4 (나만의 스킬화 & 검증 하네스)**: `verify`, `verify-md`, `gate --force-fail-test`, `compete` 실측 하네스 내장.
- **G5 (SBOM & SHA-256 봉인)**: 본 SBOM 문서 + 합격 산출물마다 SHA-256 봉인 인증서(`_97GATE_CERT.json`) 자동 발급.
