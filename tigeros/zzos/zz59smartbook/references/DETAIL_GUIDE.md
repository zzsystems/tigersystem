# /zz59smartbook (= /zzsmartbook · /zz스마트북) — 16대 핵심·세부 기법 완전 명세서 (`v1.0`)

> **설계 원칙**: 특정 사례 데이터(예시 사진·고정 시나리오)를 **0% 혼입**하고, 실전 제작·검증 과정에서 축적한 **크고 작은 16대 공학 기법**을 단 하나도 유실 없이 100% 범용 엔진으로 응축했다.

---

## 1. UI/UX · 입력 · 사전 승인 4대 기법 (`T01`~`T04`)

### T01. 구글 시작페이지형 미니멀 UI/UX
- 초기 화면에 작은 글씨 나열과 설명문 과밀을 전면 배제하고, **깨끗한 빈 입력창(제목 + 간단 시나리오)**·3단계 스텝퍼(`1. 아이디어·AI` → `2. 시나리오·썸네일 승인` → `3. 스마트북`)·6대 AI 선택칩(`모두아이 · 이음`, `모두아이 · a.ll`, `모두아이 · 톡톡박사`, `ChatGPT`, `Claude`, `Gemini`)을 배치한다.
- 사용자가 제목을 비우고 시나리오만 입력해도 `deriveTitleFromScenario()`가 자동으로 깔끔한 도서 제목을 추출한다.

### T02. 20~50쪽 가변 페이지 & 영어 기본 포함 6개국어
- 기본 20쪽부터 최대 50쪽까지 선택 가능 (`표지 1장 + 본문 20~50쪽`).
- **영어(English)를 기본 포함**하고, 필요 시 일본어·중국어·스페인어·프랑스어·베트남어를 제3언어로 병기·낭독한다.

### T03. 절대 철칙 #1 — 중복 이미지 0건 법칙 (Zero-Duplicate Law)
- 전 페이지(표지~50쪽)에서 **단 한 장의 이미지도 2회 이상 재사용 절대 금지**.
- 도형·아이콘·추상 SVG 삽화를 금지하고 **100% 고유 실사 이미지**만 허용한다.
- 런타임(`usedKeysSet` + URL/파일명 정규화)과 로컬 감사(`zzsmartbook_engine.py audit-images`, `SHA-256` + `dHash`) 이중 검증으로 중복 0건을 강제한다.

### T04. 절대 철칙 #2 — Step 2 시나리오·실사 썸네일 사전 승인 게이트
- 최종 스마트북을 바로 생성하지 않고, **반드시 Step 2에서 전 페이지 시나리오(제목·본문·장면 지시문)와 실사 썸네일을 사전 공개**한다.
- 각 카드의 **`고유 실사 ✓ ▾`** 버튼 클릭 시 **`유지`** / **`교체 (승인 시 재생성)`** 체크박스 팝오버가 열리며, 교체 체크된 항목은 `rejectedKeys`에 기존 사진 키를 영구 배제 등록한 뒤 **`승인 · 스마트북 생성`** 시 100% 새로운 고유 실사로 자동 재생성된다.

---

## 2. 브라우저 단독 AI 두뇌 · 무오염 검색 2대 기법 (`T05`~`T06`)

### T05. Zero-Antigravity 100% 브라우저 단독 두뇌
- Antigravity나 별도 백엔드 없이 **웹앱 단독**으로 어떤 주제든 화제 전환·생성 가능:
  1. **기본 `$0` 라이브 한·영 위키백과 리서치 엔진**: `ko.wikipedia.org/w/api.php` 단일 CORS 호출(`exlimit=max&exintro=1&lllang=en&lllimit=max&pilimit=max&origin=*`) + `en.wikipedia.org` 다중 요약 동시 조회.
  2. **동음이의 노이즈 & 중첩 한자괄호 정제**: 사용자가 명시하지 않은 대학(`University`)·구축함(`destroyer`)·전철역(`station`)·드라마·영화 항목을 필터링하고, 3-pass 중첩 괄호 제거(`cleanWikiText`) 및 단일 핵심 영문 주제어(`primaryEnTerms[0]`)만 채택해 영문 본문·사진 쿼리 오염을 차단한다.
  3. **선택적 직결 LLM 슬롯**: 사용자가 원하면 설정 창에서 **HuggingFace Router / Gemini Free / 로컬 Ollama(`http://localhost:11434/v1/chat/completions`)** 엔드포인트·키를 본인 브라우저 `localStorage`에만 보관해 직접 호출할 수 있다(유료 API 강제 락인 0%).

### T06. 타주제 오염 0% & Openverse 429 회피
- 특정 사례의 사진·카테고리 폴백을 원천 배제한다.
- 병렬 워커 루프에서 HTTP `429` 에러를 유발하는 `api.openverse.org` 호출을 제거하고, **Wikimedia Commons CORS (`origin=*`) 4-Worker 병렬 수집 + 다단계 광역 쿼리 폴백**으로 콘솔 에러 0건을 유지한다.
- 인라인 썸네일에 `loading="lazy"`를 붙이지 않아 스크롤 전에도 즉시 렌더링(`naturalWidth > 0`)을 보장한다.

---

## 3. 3D 양장북 리더 · 변동형 한·영 완독 · 영구 오디오 표준 4대 기법 (`T07`~`T10`)

### T07. Step 3 고급 3D 양장북 리더
- 표지 전용 `is-cover` 리본, 현재 쪽에 비례한 좌/우 3D 책두께 스택, 3D 페이지 넘김 애니메이션, 라이트/세피아/야간 3테마, 전체 페이지 **시각 썸네일 목차 필름스트립**, 사진 위 `고유 실사 다시 찾기`, 본문 **1클릭 다듬기(`/HUMAN` · `ELI10` · 감성 에세이)**를 제공한다.

### T08. 변동형 한·영 완독 & 자동 페이지 넘김·저장
- 페이지별 글자 수·실제 디코딩된 음성 길이에 맞춰 체류 시간을 변동형(평균 ~30초/쪽, 20쪽 기준 ~10~13분)으로 자동 배분한다.
- 낭독 순서 고정: **`(1) 제목` → `(2) 한글 전 문장` → `(3) 영문 전 문장` → `(4) 지정 제3언어` → `(5) 완독 후 최소 2.0초+ 여유` → `(6) 자동 다음 페이지 넘김`**.
- 마지막 쪽 낭독이 끝나면 자동으로 `.mp4`가 저장되고 우측 상단 버튼이 `내보내기 (MP4 저장됨 ✓)`로 전환된다.

### T09. 실제 신경망 음성 `/api/tts` 서버리스 키트 (`scripts/api_tts_serverless.py`)
- 브라우저 `window.speechSynthesis`는 OS 스피커로 직행해 `MediaRecorder` / `AudioContext` MP4 트랙에 녹음되지 않는 구조적 한계가 있다.
- 해결: `$0` Vercel Python 서버리스 함수(`/api/tts`)에서 `edge-tts` (`ko-KR-SunHiNeural`, `en-US-JennyNeural` 등 7개국어, 최대 `1,400자`, Google TTS 폴백, `Access-Control-Allow-Origin: *`, `Cache-Control: 86400s`)로 실제 `audio/mpeg` 바이트를 반환해 Web Audio로 디코딩·믹싱한다.

### T10. 영구 오디오 표준 — 따뜻한 낮은 첼로 BGM (`C2~G3`) + `-12 dB` 오토 덕킹
- **피아노 BGM 금지** · 모든 동영상에 **따뜻하고 깊은 낮은 첼로(`C2=65.41Hz ~ G3`)** 8마디 32초 심리스 루프를 기본 적용한다.
- 음향 파라미터 고정: `sawtooth + detuned triangle(1.0022x) + 4.4Hz vibrato` → **`lowpass 340 Hz (Q=1.25)`** → **`peaking 185 Hz (+4.5 dB, Q=1.6)` 바디 공명**.
- 나레이션 구간 자동 **`-12 dB` 덕킹(`gain 0.23 → 0.085`, `alpha=0.00045` 무클릭 팔로워)** + 완독 후 최소 `2.0초+` 여운 복귀 + `|x| > 0.90` `Math.tanh` 소프트 클립 리미터로 방송 표준 음량(`mean ≈ -17.8 dB`, `max ≈ -1.0 dB`) 달성.

---

## 4. 33배 초고속 WebCodecs MP4 · 5종 출력 · 배포 QA 6대 기법 (`T11`~`T16`)

### T11. 33배 초고속 오프라인 비실시간 WebCodecs MP4 엔진 (최소시간 생성)
- 기존 `MediaRecorder`의 1:1 실시간 대기(12분 30초 = 12분 30초 대기)를 **22.7초(`33.1x` 가속)**로 단축:
  1. **16병렬 TTS 수신 + 제목·한글 1회 통합 호출** (HTTP 호출 33% 절감 + `ttsRawCache` 메모리 캐시 + 1회 자동 재시도).
  2. **직결 `Float32Array` DSP 오디오 믹싱**: `AudioContext({ sampleRate: 44100 })` 병렬 디코딩 → 32초 낮은 첼로 루프와 한·영 음성을 JS TypedArray에서 직접 믹싱 → WebCodecs `AudioEncoder` (`mp4a.40.2`, 44.1kHz Stereo, 128kbps).
  3. **오프스크린 페이즈 카드 사전 렌더링**: 페이지당 4단계(`heading`/`ko`/`en`/`margin`) 타이포그래피 카드를 1회만 렌더링하고 프레임마다 GPU blit(`drawImage`)만 수행.
  4. **WebCodecs `VideoEncoder` (`avc1.4d001f`/`42001f`, 1280×720, `prefer-hardware`) + MIT `mp4-muxer@5.2.2` 인라인 내장(`fastStart: 'in-memory'`)** + `ondequeue` 무지연 백프레셔 (Chrome `setTimeout(0)` 4ms 클램프 제거).
  5. **3단 속도 모드**: `초고속 최소시간 (권장 · 2fps · 480kbps)` / `최단시간 초압축 (1fps · 360kbps)` / `부드러운 줌 (6fps · 950kbps)` + 라이브 프리뷰 캔버스 + 레거시 브라우저용 `MediaRecorder` 자동 폴백.

### T12. 무오염 CORS 캔버스 이미지 로더
- 원격 HTTPS 이미지 로드 시 `im.crossOrigin = 'anonymous'`를 강제하고, 실패 시 `fetch(..., { mode: 'cors' })` → `blob:` 폴백을 거쳐 `new VideoFrame(canvas)`의 `SecurityError` 캔버스 오염을 원천 차단한다.

### T13. 5종 멀티 출력 & 깨끗한 수강생 오프라인 앱 추출
- **5종 출력**: 단독 HTML · 자체 Clean-Room `PDF 1.4` 동적 인터랙티브 북(클릭 이동 링크 `/Subtype /Link` + `/Outlines` 북마크) · 16:9 HTML 슬라이드 · Marp 마크다운 슬라이드 · 초고속 MP4.
- **수강생 오프라인 앱 정화 추출 (`downloadOfflineApp`)**: 현재 DOM을 복제해 렌더링된 `#sbGrid`·이미지·사용자 입력·API 키를 모두 비우고 Step 1 초기 상태로 되돌린 뒤 다운로드해 파일 비대화와 개인정보 유출을 차단한다.

### T14. 로컬 10분+ 방송급 Python/FFmpeg 일괄 렌더러 (`scripts/render_10min_bilingual_mp4.py`)
- 대량 제작·장편 배치 출판 시 로컬 Python + FFmpeg(외부 CLI 격리)로 10분+ 한·영 방송급 MP4를 일괄 생성한다.

### T15. 5대 황금프롬프트 + ASD-STE100 통합
- `/zz58humanprompt`(`KILLCRITIC`, `ALT3`, `X10THINK`, `ELI10`, `/HUMAN`) 및 명료 단문 규칙을 내장해 기계적 번역투를 제거하고 사람 말투로 다듬는다.

### T16. 3대 클라우드 출고 & 실측 QA 프로토콜
- **출고 4종**: 모두아이 ZIP · AWS S3/CloudFront(`zzarchive.kr`) · Vercel(`index.html + api/tts.py`) · GitHub `main`.
- **실측 QA 필수 항목**: Playwright(Chrome) 콘솔/페이지 에러 `0건`, 이미지 중복 `0건`, 타주제 누수 `0건`, FFmpeg `volumedetect`(`mean > -28 dB`, `max > -8 dB`, H.264 + AAC 스트림 정상).
