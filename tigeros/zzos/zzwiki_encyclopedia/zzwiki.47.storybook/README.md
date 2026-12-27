# 📖 `/zzwiki.47.storybook` — ZZ-OS `[47]` `/zz47storybook` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.46.wiki`](../zzwiki.46.wiki/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.48.awsupload`](../zzwiki.48.awsupload/README.md)  
> [원본 SKILL.md](../../zz47storybook/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz47storybook/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.47.storybook`** · **현재 진화 버전**: **`v3.0`** · **누적 실전 사례**: **`1건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: Permissive $0 SOTA 3단계 스토리북 웹앱(모두아이·GPT·Claude·Gemini·/zzhumanprompt) 및 4종 출력(HTML·동적PDF·슬라이드) 출판 엔진. (/zz47storybook · /zz스토리북)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz47storybook`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzstorybook`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz스토리북`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz스토리북_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzstorybook <원하는 작업 내용>` 또는 `/zz스토리북 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzstorybook + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\render_10min_bilingual_mp4.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz47storybook` · `/zzstorybook` · `/zz스토리북` · `/zz스토리북_적용기법`  
> **자립 실행 엔진**: [scripts/zzstorybook_engine.py](./scripts/zzstorybook_engine.py) *(Python 3 stdlib · `$0`)*  
> **3단계 Zero-CDN 오프라인 웹앱**: [scripts/zzstorybook_3step_webapp.html](./scripts/zzstorybook_3step_webapp.html) *(수강생 즉석 다운로드·오프라인 실행)*  
> **라이브 포털**: AWS `#020` (`https://www.zzarchive.kr/apps/020-zzstorybook-studio/`) · Vercel (`https://zzstorybook-studio.vercel.app`)  
> **Dual-Display 표준**: 좌(`Direct` 3단계: 제목+AI선택 → 스토리북 생성 → HTML·동적PDF·HTML슬라이드·Markdown슬라이드 4종 출력) / 우(`Craft` 3D 책넘김 리더·낭독·원자적 편집) + 각 패널 `[ ⛶ 전체화면 ]`

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" list-styles
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" create --dir "<대상폴더>" --topic "<주제>"
# Zero-CDN 3단계 웹앱 즉시 실행 (브라우저 더블클릭)
Start-Process "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_3step_webapp.html"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [절대 철칙 · 2대 불변 법칙] 중복 이미지 0건 & 시나리오·썸네일 사전 승인 게이트
1. **중복 금지 철칙 (1페이지 = 1고유 실사·원화)**: 표지 및 본문 20~50쪽 전 페이지에서 **단 한 장의 이미지도 2번 이상 반복 사용을 절대 금지**한다 (`SHA-256 + dHash` 자동 검증, 도형 삽화 금지).
2. **시나리오·썸네일 사전 승인 기본 공정 (본문-장면 1:1 일치)**: 최종 스마트북을 바로 생성하지 않고, **작성 전 반드시 전 페이지 시나리오(제목·본문·장면 지시문)와 썸네일을 먼저 화면에 보여주고 본문과 무관한 장면이 0건임을 확인·승인**받은 뒤 최종 스마트북을 생성한다.
3. **실음성 MP4 & 낮은 첼로 BGM 기본 원칙**: 모든 동영상은 피아노 대신 **따뜻한 낮은 첼로(`C2~G3`) BGM + `-12 dB` 오토덕킹**을 기본 적용하며, 실제 신경망 한·영 나레이션 음성을 MP4 오디오 트랙에 직접 내장하고 완독 후 최소 `2.0초` 여유를 확보한다.

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` + `/zz58humanprompt` + `/zz56asd-ste100` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 계층 | 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 Clean-Room 근거 |
| :--- | :--- | :---: | :--- |
| **3단계 Zero-CDN 웹앱** | `Vanilla HTML5 / CSS3 / ES6` · `Canvas 2D` · `Web Speech API` | **W3C Open Spec / MIT** | 외부 CDN 0건 · 수강생 오프라인 즉석 실행 · Dual-Display(`#dual/#direct/#craft`) · 10대 화풍 프로시저럴 렌더링 |
| **동적 인터랙티브 PDF** | 자체 Clean-Room `PDF 1.4` 바이너리 컴파일러 (`ISO 32000-1`) | **MIT (Clean-Room)** | 클릭 이동 버튼(`/Subtype /Link` + `/S /GoTo`) · 북마크 트리(`/Outlines`) · JPEG(`/DCTDecode`) 임베딩 |
| **슬라이드 멀티 출력** | `Marp` 호환 Markdown (`---` frontmatter) · 16:9 HTML5 Slide Deck | **MIT / W3C Open Spec** | 키보드·전체화면 16:9 HTML 슬라이드 및 Marp/Reveal.js 호환 Markdown 슬라이드 즉시 생성 |
| **프롬프트 엔진 통합** | `/zz58humanprompt` (5대 코드) · `/zz56asd-ste100` (80% 규칙) | **PSF / MIT** | `KILLCRITIC`·`X10THINK`·`/HUMAN`·`ALT3`·`ELI10` 및 25자 단문 규칙 자동 주입 |
| **핵심 Python 런타임** | `Python 3 표준 라이브러리` (`argparse`·`json`·`wave`·`pathlib`·`hashlib`) | **PSF License (Permissive)** | 스토리보드 스키마·Character DNA·원자적 페이지 수정·0-Drift 감사·CLI 오케스트레이션 |
| **이미지·선화 생성** | `FLUX.1-schnell` (`Apache-2.0`) · `Pillow` (`HPND/MIT`) · `OpenCV` (`Apache-2.0`) | **Apache-2.0 / MIT** | 1280×720 3D 썸네일 · 10대 화풍 오프라인 일러스트 · XDoG 컬러링 선화 |
| **초고속 오프라인 MP4 엔진** | `W3C WebCodecs API` (`VideoEncoder` H.264 · `AudioEncoder` AAC) · `mp4-muxer@5.2.2` · `Web Audio / OfflineAudioContext` | **W3C Open Spec / MIT** | 1:1 실시간 대기 없이 **30~40배 초고속(12분 30초 영상 → ~22초)** 브라우저 단독 H.264+AAC MP4 생성 · 16병렬 신경망 TTS · 따뜻한 낮은 첼로 BGM (`C2~G3`, `-12dB` 오토 덕킹) · 외부 CDN 0건 인라인 내장 |
| **다국어 낭독 & PDF/영상** | `Kokoro-82M` / `CosyVoice 2` (`Apache-2.0`) · `edge-tts` (`LGPL-3.0` 서버리스 격리) · `Typst` (`Apache-2.0`) · `ReportLab` (`BSD`) · `FFmpeg` (외부 CLI 격리) | **Apache-2.0 / BSD / 격리** | 다국어 낭독 · 300DPI 인쇄 PDF · 선택적 MP4 격리 조립 *(Copyleft 본체 미혼입)* |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz스토리북_적용기법` (APPLIED_TECH_SBOM.md)](../../zz47storybook/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
### `CASE-47-001` — 무인(Zero-Human) 자동차 엔진오일 교환 OEM 전문 스토리북(PDF·1080p 한/영 영상) 및 3회 제한 AWS·모두아이 복제 도우미 웹앱 구축 (2026-12-21)
- **적용 상황·방법**: Modal L4/L40S Apache-2.0 Tongyi-MAI/Z-Image-Turbo + Typst 300DPI PDF + 1920x1080 HD MP4 + 비공개 GPU 격리 3회 체험 가드 + BYO-Key·복제ZIP·모두아이 1턴 등록 패키지 완결
- **실측 결과**: 11장 전수 육안 검수 사람·깨진글자 0건, 1080p 한/영 MP4·16.8MB PDF, AWS(www.zzarchive.kr/apps/004-zzstorybook/) HTTPS 200 및 4회차 429 차단 실측, DoD 100% PASS
- **핵심 교훈(고도화 포인트)**: 순수 무텍스트 정경(Wordless Scenic) + Zero-Human 하드 제약으로 AI 깨진 글자·인물을 0% 차단하고, 공개 웹앱은 비공개 GPU 격리 + 서버측 3회 제한 + 복제 도우미로 호스트 크레딧 100% 보호
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-21 | ZZ-OS [47] `/zz47storybook` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
| **`v3.0`** | 2026-12-21 | 실전 사례 반영: 무인 테크니컬 스튜디오 화풍(technical_studio)·1080p HD 방송급 MP4·비공개 L4 GPU 3회 체험 가드·나만의 웹앱 복제 도우미(BYO-Key+복제ZIP+모두아이 프롬프트 생성기) 탑재 | `CASE-47-001` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 47 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-47-001"
> ```
