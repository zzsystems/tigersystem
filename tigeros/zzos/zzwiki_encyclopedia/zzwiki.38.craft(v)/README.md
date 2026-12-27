# 📖 `/zzwiki.38.craft(v)` — ZZ-OS `[38]` `/zz38craft(v)` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.37.craft(d)`](../zzwiki.37.craft%28d%29/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.39.craft(m)`](../zzwiki.39.craft%28m%29/README.md)  
> [원본 SKILL.md](../../zz38craft%28v%29/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz38craft%28v%29/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.38.craft(v)`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 4) 전통 장인 방식 결정론 마스터 시리즈 (`37 ~ 45`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: 비디오·쇼츠·장편영화 7단계 장인 Craft 마스터 엔진(0.00초 무드리프트·좌/우 Dual-Display). (/zz38craft(v) · /zz장인정신(v))

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz38craft(v)`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzcraft(v)`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz장인정신(v)`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz장인정신(v)_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzcraft(v) <원하는 작업 내용>` 또는 `/zz장인정신(v) <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzcraft(v) + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\scripts\zz_v_dual_studio.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz38craft(v)` · `/zzcraft(v)` · `/zz장인정신(v)` · `/zz장인정신(v)_적용기법`  
> **게임기 본체 (Dual-Display 우측)**: `zzskills` 영상 카트리지(`[0001]` 건축쇼츠 · 영화팩)와 결합해 7단계 정밀 제어  
> **자립 실행 엔진**: [scripts/zzcraft_v_engine.py](./scripts/zzcraft_v_engine.py) · [scripts/zz_v_dual_studio.py](./scripts/zz_v_dual_studio.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) (v) Dual-Display 통합 콘솔(좌 Direct / 우 Craft + 카트리지 슬롯 + 각 ⛶ 전체화면) 빌드
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\scripts\zz_v_dual_studio.py" build --out-dir "<출력폴더>" --title "<제목>"

# 2) 7단계 장인 비디오 설계(VIDEO_SPEC.json) · 정량 QA · 스택 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\scripts\zzcraft_v_engine.py" plan --task "<목표>" --format "video_16x9" --duration 180 --fps 30 --dir "<대상폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz38craft(v)\scripts\zzcraft_v_engine.py" qa --dir "<산출물폴더>"
```

## 2. 절대 금지선 & 레퍼런스 (Progressive Disclosure)
- **통합 호출 규약 (`/zzdirect(v)+/zzcraft(v)`)**: 함께 호출 시 단일 통합 코어([scripts/zz_video_unified.py](./scripts/zz_video_unified.py) + `[0039]` 6대 대량생산 팩토리·Modal 렌더팜 `tiger-video-render-farm`)로 정밀 마스터(`craft`)와 고속/다국어 대량 양산(`direct`)을 자동 배합 실행한다.
- `0.00초` 무드리프트 · 화자라벨 노출 `0건` · BGM `-12dB` 오토더킹 · `0-Tofu` · 3단계 출고(모두아이·AWS·유튜브)
- 공유 코어 & StateGraph: [references/SHARED_CORE_SPEC.md](./references/SHARED_CORE_SPEC.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "<본폴더>" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·pathlib·wave·subprocess·re)` | **PSF License (Permissive)** | 7단계 비디오 설계 명세서·스토리보드 생성 · MP4/WAV/SRT 정량 실측 QA · 감사 오케스트레이터 |
| `Wan2.1 / Wan2.2 · LTX-Video · HunyuanVideo (+ Colab/Modal GPU)` | **Apache-2.0 / Open Weights** | `$0` SOTA T2V/I2V AI 시네마 비디오 클립 생성 (유료 API 락인 `0%`) |
| `MuseTalk 1.5 · LivePortrait` | **MIT** | 음소-입모양 정밀 립싱크 및 자연스러운 표정·안면 모션 합성 |
| `faster-whisper · WhisperX · edge-tts · F5-TTS · CosyVoice 2 · Kokoro` | **MIT / Apache-2.0** | `0.00ms` 음소 자막 정렬 및 다중 성우 불변 보이스 프로필 나레이션 합성 |
| `Remotion (React/TSX) · OpenCV · Pillow · Three.js · Meta Demucs` | **MIT / Apache-2.0** | 프레임 결정론 코드 모션그래픽 · 24fps 호모그래피 파사드 · `-30.8 dB` BGM 분리 |
| `FFmpeg CLI · Blender CLI (외부 프로세스 격리)` | **LGPL/GPL (CLI Process Isolation)** | 본체 코드 미혼입 · 외부 CLI 호출로 H.264/AAC·EBU R128(`-16 LUFS`) 방송표준 마스터링 및 3D 렌더 |
| `Noto Sans KR · Pretendard` | **SIL OFL 1.1** | 한글 깨짐(`0-Tofu`) 없는 방송·모바일 자막 및 타이틀 렌더링 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz장인정신(v)_적용기법` (APPLIED_TECH_SBOM.md)](../../zz38craft%28v%29/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 38 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [38] `/zz38craft(v)` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 38 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-38-001"
> ```
