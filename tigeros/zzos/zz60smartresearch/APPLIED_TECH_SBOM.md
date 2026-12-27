# APPLIED_TECH_SBOM — ZZ-OS [60] `/zz60smartresearch` (`/zzsmartresearch` · `/zz스마트리서치`)

> **모듈 ID**: `zz60smartresearch` (관리번호 `#60` · 4조 1셋트: `/zz60smartresearch` · `/zzsmartresearch` · `/zz스마트리서치` · `/zz스마트리서치_적용기법`)  
> **적용 표준**: `/zz36sota` (`/zzsota` · `/zz오픈탑`) + `/zz19opensource` (`/zzopensource` · `/zz오픈소스`) + `/zz58humanprompt` (`/zzhumanprompt` · `/zz휴먼프롬프트`)  
> **법적 지위**: **100% Clean-Room 독자 설계·구현 · Permissive `$0` · 유료 API 강제 락인 0건 · Copyleft 혼입 0건**

---

## 1. Software Bill of Materials (SBOM)

| 계층 | 채택 기술 / 표준 / 공개 데이터 | 라이선스 | 비용 | 용도 |
| :--- | :--- | :--- | :--- | :--- |
| **프론트엔드 UI/엔진** | HTML5 / CSS3 / Vanilla ES2022 JS (`zzsmartresearch_webapp.html` · 외부 CDN 0건) | W3C / ECMA 공개 표준 | `$0` | 단일 파일 자립 웹앱 · 2-Pane 계획편집/3열 실시간 칩/보고서/AI티 감사/5종 출판 |
| **로컬/CLI 연구 엔진** | Python 3 Standard Library (`urllib`, `json`, `xml.etree`, `http.server`, `html.parser`, `re`, `math`, `concurrent.futures`) | PSF-2.0 (Permissive) | `$0` | 4-Round 10축 탐색 · BM25 랭킹 · 6대 정량 팩트 교차검증 · A++ 정확도 인장 · HTTP 서버 |
| **원문 정독 파서 (선택)** | `BeautifulSoup4` + `lxml` (미설치 시 Python `HTMLParser` 자동 폴백) | MIT / BSD-3 (Permissive) | `$0` | 상위 85개 공개 HTML 본문 정독(UTF-8/CP949/EUC-KR 자동 감지) |
| **PDF 노트북 파서 (선택)** | `pypdf` (BSD-3) 또는 로컬 `PyMuPDF` (미설치 시 MD/TXT 첨부 정상 동작) | BSD-3 / Optional | `$0` | 사용자 첨부 PDF 노트북·리포트 텍스트 추출 및 웹출처 1:1 대조 |
| **한·영 직접 뉴스 RSS** | Bing News Public RSS (`bing.com/news/search?format=rss`, `en-US`/`ko-KR`) | Public RSS Feed (직접 URL 언래핑) | `$0` | 10축 단문 병렬 + 엔티티 재귀 추적으로 100~140+ 고유 퍼블리셔 도메인 직접 수집 |
| **오픈소스 원전 API** | GitHub Public Search API (`api.github.com/search/repositories`) | Public Read-Only REST API | `$0` | 오픈소스 모델·엔진·도구 스타 수 및 라이선스 실측 수집 |
| **학술 논문 검색 #1~#4** | OpenAlex (`CC0 1.0`) · CrossRef (Open Metadata) · arXiv Atom API · Europe PMC REST API | CC0 / Public Open Metadata | `$0` | 글로벌 학술논문 초록·DOI·피인용수·발행연도 실시간 교차 검증 |
| **백과·사실 그래프** | Wikipedia (`ko`/`en`) · Wikidata Action API (Wikimedia 로봇 규정 준수 User-Agent 적용) | CC BY-SA 4.0 / CC0 1.0 (원격 REST) | `$0` | 개념 정의·사실 그래프 검증 (원격 HTTP 호출 비결합) |
| **테크 트렌드 검색** | Hacker News Algolia Search API (`hn.algolia.com/api/v1/search`) | Public Read-Only API | `$0` | 글로벌 엔지니어링·현장 논의 및 비판적 반응 수집 |
| **A4 출판 PDF 렌더러** | 로컬 Chrome / Microsoft Edge `--headless=new --no-pdf-header-footer --print-to-pdf` | 로컬 브라우저 표준 기능 | `$0` | 임시경로 머리글/바닥글 `0건` · 0-Tofu · 1클릭 A4 출판 PDF 생성 |
| **네이티브 PPTX 생성기** | `python-pptx` (MIT License) | MIT (Permissive) | `$0` | 12장 16:9 편집 가능 네이티브 PowerPoint(`.pptx`) 1클릭 생성 |
| **클라우드 서버리스 브리지** | Vercel Hobby Serverless Python (`api/research.py` · CORS `*` · `maxDuration 60s`) | Permissive 정적+서버리스 무료 플랜 | `$0` | 비개발자·정적 호스팅(`zzarchive.kr`)에서도 설치 없이 150+출처·원문정독·PPTX 100% 제공 |
| **SmartNotebook 시각 최적화** | Visual-First KPI/타임라인/대립구도/12장 스토리보드 구조화 (`build_notebooklm_pack`) | Clean-Room 독자 설계 | `$0` | SmartNotebook 업로드 시 최고 수준 슬라이드·인포그래픽 자동 연결 |
| **휴먼 프롬프트·오디오** | `/zz58humanprompt` 5대 코드(`KILLCRITIC`·`X10THINK`·`/HUMAN`·`ALT3`·`ELI10`) · W3C Web Speech API | Clean-Room / W3C 공개 표준 | `$0` | 12대 AI 클리셰 `0점` 감사·순화 및 무료 한국어 오디오 브리핑 |
| **선택적 LLM 확장** | 로컬 Ollama (`localhost:11434`), 세션 메모리 BYOK, 외부 AI(모두아이·GPT·Claude·Gemini) 병합 | 사용자 선택 (`$0` 기본 무훼손) | `$0` 기본 | 기본 `$0` 12초 초고속 완주 엔진 위에 선택적 심층 서술 병합 |

---

## 2. Clean-Room 5중 방어 소명서 (`/zzsota` G1~G5)
1. **동등·초월 실측 입증 (`G1`)**: 110개 정밀 비교 기준(`/zz11sow` + `/zz12dod`) 실측 결과 Gemini 공식 PDF 대비 순수 리서치 알맹이(`D01~D04`) **`95.6%`**, 문서 전체 품질(`D01~D08`) **`107.5%`**, 종합 실전 가치(`D01~D10`) **`124.0%`**를 달성했다.
2. **Permissive `$0` 전용 (`G2 · /zzopensource`)**: 유료 API 키·구독·강제 엔드포인트 `0건`, Copyleft(`GPL/AGPL`) 본체 혼입 `0건`, 안티봇 우회 `0건`(공식 공개 RSS/REST API 및 Wikimedia 규정 User-Agent만 준수).
3. **타사 자산 복제 `0%` (`G3`)**: 타사 소스코드, 비공개 프롬프트, UI 에셋, 상표를 단 1줄도 복제하지 않고 100% Clean-Room 독자 구현했다.
4. **일반 배포 자립성 (`G4`)**: 외부 CDN `0건`, 단일 HTML 파일 + 무설치 Python CLI로 Windows 더블클릭(`.bat`)·GitHub Pages·Vercel·AWS S3 어디서나 즉시 배포 가능하다.
5. **실측 무결성 감사 (`G5`)**: `zzsota_engine.py verify --with-opensource` 100% PASS, Playwright Dual-Mode(서버 + `file://`) 콘솔 에러 `0건`, 깨진 각주 `0건`, AI 클리셰 `0점` 실측 통과.
