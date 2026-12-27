# 📖 `/zzwiki.59.smartbook` — ZZ-OS `[59]` `/zz59smartbook` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.58.humanprompt`](../zzwiki.58.humanprompt/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.60.smartresearch`](../zzwiki.60.smartresearch/README.md)  
> [원본 SKILL.md](../../zz59smartbook/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz59smartbook/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.59.smartbook`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: 실사 0중복·사전승인·33배 초고속 WebCodecs MP4·한영실음성·낮은첼로 BGM 범용 스마트북 엔진. (/zzsmartbook · /zz스마트북)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz59smartbook`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzsmartbook`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz스마트북`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz스마트북_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzsmartbook <원하는 작업 내용>` 또는 `/zz스마트북 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzsmartbook + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook\scripts\api_tts_serverless.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz59smartbook` · `/zzsmartbook` · `/zz스마트북` · `/zz스마트북_적용기법`  
> **순수 범용 16대 기법 결정체**: 특정 사례 데이터 `0%` · 외부 CDN `0건` · 유료 API 락인 `0%`  
> **자립 실행 엔진**: [scripts/zzsmartbook_engine.py](./scripts/zzsmartbook_engine.py) *(Python 3 stdlib · `$0`)*  
> **범용 웹앱 본체**: [scripts/zzsmartbook_webapp_universal.html](./scripts/zzsmartbook_webapp_universal.html) *(~170 KB · MIT `mp4-muxer` 인라인)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 모듈 정보 및 무손실 탑재 16대 핵심·세부 기법 전체 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook\scripts\zzsmartbook_engine.py" info
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook\scripts\zzsmartbook_engine.py" techniques

# 2) 새 프로젝트 폴더에 사례 0% 범용 스마트북 웹앱 + Vercel /api/tts 키트 즉시 배포
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook\scripts\zzsmartbook_engine.py" scaffold --dir "<대상폴더>"

# 3) 이미지 폴더 SHA-256 중복 0건 감사 및 모듈 자가 무결성 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook\scripts\zzsmartbook_engine.py" audit-images --dir "<이미지폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook\scripts\zzsmartbook_engine.py" verify
```

## 2. 절대 불변 5대 철칙
1. **중복 이미지 0건**: 표지~50쪽 전 페이지 1:1 고유 실사 전용(도형 삽화 금지 · `SHA-256 + dHash`).
2. **사전 승인 & 유지/교체 게이트**: 최종 생성 전 반드시 Step 2 시나리오·썸네일을 공개하고 `유지/교체` 체크 승인 후 생성.
3. **Zero-Antigravity 브라우저 단독 완주**: `$0` 라이브 한·영 위키백과(+선택적 직결 LLM)로 어떤 주제든 타주제 오염 `0%` 즉시 생성.
4. **33배 초고속 WebCodecs MP4**: 1:1 대기 없이 16병렬 TTS + `VideoEncoder`(H.264) + `AudioEncoder`(AAC) + MIT `mp4-muxer`로 12분 영상을 ~22초에 생성.
5. **낮은 첼로 BGM 영구 표준**: 피아노 금지 · 따뜻한 낮은 첼로(`C2~G3`, `lowpass 340Hz`) + `-12 dB` 오토 덕킹 + 한·영 완독 후 `2.0초+` 여운.

## 3. 상세 레퍼런스 (Progressive Disclosure)
- **16대 기법 완전 명세**: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- **평가·트리거 시험지**: [evals/evals.json](./evals/evals.json)
- **오픈소스 SBOM & Clean-Room 근거**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **서버리스 TTS & 배치 MP4 키트**: [scripts/api_tts_serverless.py](./scripts/api_tts_serverless.py) · [scripts/render_10min_bilingual_mp4.py](./scripts/render_10min_bilingual_mp4.py)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` + `/zz58humanprompt` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 계층 | 적용 기술 / 오픈소스 | 라이선스 | 역할 및 Clean-Room 근거 |
| :--- | :--- | :---: | :--- |
| **브라우저 UI & 3D 리더** | `HTML5 / CSS3 / ES2024` · `Canvas 2D` · `Web Speech API` | **W3C Open Spec** | 외부 CDN 0건 · 구글형 미니멀 3단계 UI · 3D 양장북 · 수강생 오프라인 실행 |
| **33배 초고속 MP4 엔진** | `W3C WebCodecs API` (`VideoEncoder` H.264 · `AudioEncoder` AAC) · **`mp4-muxer@5.2.2`** | **W3C / MIT** | 비실시간 오프라인 H.264+AAC MP4 인코딩 및 `fastStart` 무손실 컨테이너 조립(인라인 내장) |
| **낮은 첼로 BGM & 믹싱** | `W3C Web Audio API` (`OfflineAudioContext` · `BiquadFilterNode` · Float32 DSP) | **W3C Open Spec** | 32초 심리스 낮은 첼로(`C2~G3`, 340Hz LP) 합성 · `-12 dB` 오토 덕킹 · 소프트 클립 리미터 |
| **무료 리서치 & 고유 실사** | `MediaWiki Action API` (Wikipedia · Wikimedia Commons CORS `origin=*`) | **CC BY-SA / Public API** | `$0` 라이브 한·영 리서치 및 중복 0건 고유 실사 이미지 병렬 수집 |
| **동적 PDF & 슬라이드** | Clean-Room `PDF 1.4` (`ISO 32000-1`) · `Marp` 호환 Markdown · HTML5 16:9 Slide | **MIT / ISO / W3C** | 클릭 이동 링크·북마크 내장 동적 PDF 및 2종 슬라이드 즉시 컴파일 |
| **CLI 엔진** | `Python 3 표준 라이브러리` (`argparse`·`hashlib`·`json`·`pathlib`·`shutil`) | **PSF License** | 16대 기법 조회 · 범용 프로젝트 스캐폴딩 · SHA-256 이미지 중복 감사 · 자가 검증 |
| **음성·영상 격리 워커** | `edge-tts` (`LGPL-3.0` 서버리스 HTTP 격리) · `FFmpeg` (외부 CLI 프로세스 격리) | **HTTP/CLI 완전 격리** | 본체 코드 Copyleft 혼입 `0%` · Vercel `/api/tts` 및 로컬 배치 렌더러 분리 운영 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz스마트북_적용기법` (APPLIED_TECH_SBOM.md)](../../zz59smartbook/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 59 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-27 | ZZ-OS [59] `/zz59smartbook` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 59 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-59-001"
> ```
