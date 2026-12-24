# 📖 `/zzwiki.53.tigerbot` — ZZ-OS `[53]` `/zz53tigerbot` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.52.pertcpm`](../zzwiki.52.pertcpm/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.54.latest`](../zzwiki.54.latest/README.md)  
> [원본 SKILL.md](../../zz53tigerbot/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz53tigerbot/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.53.tigerbot`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: /zzllm·/zzagy 브라우저 로봇팔·웹앱 0-에러 QA·A3/A4 PDF·Direct 실시간 캔버스 MP4 녹화·웹 수집 엔진. (/zztigerbot · /zz타이거봇)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz53tigerbot`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zztigerbot`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz타이거봇`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz타이거봇_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zztigerbot <원하는 작업 내용>` 또는 `/zz타이거봇 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zztigerbot + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53tigerbot\scripts\zztigerbot_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz53tigerbot" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz53tigerbot` · `/zztigerbot` *(활성 표준)* · `/zz타이거봇` · `/zz타이거봇_적용기법`  
> **이중 무대 핵심 역할**: **`/zzcraft`**(0-에러·0-CDN QA · A3/A4 정밀 인쇄 · 3채널 배포 검증) + **`/zzdirect`**(실시간 캔버스 H.264 MP4 녹화 · 동적 웹 수집 · 다회차 음성/Z-Order 회귀 검증) + **`/zzllm·/zzagy`**(JSON 액션스크립트 브라우저 로봇팔)  
> **자립 실행 엔진**: [scripts/zztigerbot_engine.py](./scripts/zztigerbot_engine.py) *(Playwright Apache-2.0 · 로컬 Edge 헤드리스 · 외부 FFmpeg · `$0`)*

## 1. 호출 즉시 실행 프로토콜 (5대 모드)
```powershell
# 1) [QA] 콘솔에러·페이지에러·외부CDN·HTTP오류 0건 실측 감사 + 스크린샷 증거
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53tigerbot\scripts\zztigerbot_engine.py" qa "http://127.0.0.1:8737" --out-dir "<출력폴더>"

# 2) [PDF/PNG] HTML·SVG·URL → 초고화질 PNG + 정확한 A3/A4 PDF 인쇄
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53tigerbot\scripts\zztigerbot_engine.py" pdf "<대상.html|URL>" --out-dir "<출력폴더>" --size A3 --landscape

# 3) [SCRAPE] JS 렌더링 완료 DOM(제목·표·링크·본문) 구조화 JSON 추출 (/zzdirect 인포그래픽·/zzlatest 수집)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53tigerbot\scripts\zztigerbot_engine.py" scrape "<URL>" --out "<결과.json>"

# 4) [RUN] /zzllm·/zzagy JSON 액션스크립트(goto/click/fill/select/press/wait/extract/screenshot) 자율 실행
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53tigerbot\scripts\zztigerbot_engine.py" run "<actions.json>" --out-dir "<출력폴더>"

# 5) [RECORD] /zzdirect(d) 실시간 드로잉·웹 애니메이션 H.264 MP4 자동 녹화 (/zzdirect(v) 직결)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53tigerbot\scripts\zztigerbot_engine.py" record "http://127.0.0.1:8737" --out-dir "<출력폴더>" --sec 5 --fps 10 --mp4
```

## 2. 레퍼런스 & 검증 자산 (Progressive Disclosure)
- Direct/Craft 이중 활용 아키텍처·JSON 액션 스키마·StateGraph: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz53tigerbot" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

_SBOM 표 추출 생략 (원본 APPLIED_TECH_SBOM.md 참조)_

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz타이거봇_적용기법` (APPLIED_TECH_SBOM.md)](../../zz53tigerbot/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 53 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-24 | ZZ-OS [53] `/zz53tigerbot` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 53 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-53-001"
> ```
