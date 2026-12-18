# 📖 `/zzwiki.39.craft(m)` — ZZ-OS `[39]` `/zz39craft(m)` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.38.craft(v)`](../zzwiki.38.craft%28v%29/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.40.craft(webapp)`](../zzwiki.40.craft%28webapp%29/README.md)  
> [원본 SKILL.md](../../zz39craft%28m%29/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz39craft%28m%29/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.39.craft(m)`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 4) 전통 장인 방식 결정론 마스터 시리즈 (`37 ~ 45`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [39] 공식 전통 장인 방식 최고급 음악·스템·MIDI·마스터링 마스터 엔진(/zz39craft(m) · /zzcraft(m) · /zz장인정신(m) · /zz장인정신(m)_적용기법). AI 작곡·보컬송(Suno·FlowMusic 동등·초월)·6-Stem 정밀 분리·오디오→MIDI 전사·멀티트랙 편곡·방송표준 EBU R128 마스터링 전 영역을 7단계 결정론 파이프라인과 /zzsota & /zzopensource 최정상 $0 오픈소스 풀스택으로 구축하여 불법복제 시비 0% Clean-Room 상업급 음원을 생산한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz39craft(m)`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzcraft(m)`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz장인정신(m)`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz장인정신(m)_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzcraft(m) <원하는 작업 내용>` 또는 `/zz장인정신(m) <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzcraft(m) + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz39craft(m)\scripts\zzcraft_m_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz39craft(m)" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz39craft(m)`**
> - **영문형**: **`/zzcraft(m)`**
> - **한글형**: **`/zz장인정신(m)`**
> - **적용기법·법적근거형**: **`/zz장인정신(m)_적용기법`**
> - **영역 정의 (`m`)**: AI 작곡·보컬송(Suno · FlowMusic 동등·초월) · 4/6-Stem 분리·재믹싱 · Audio-to-MIDI 전사 · 악보/편곡/SoundFont · 시네마/유튜브/강의 OST & 절차적 SFX · 방송/스트리밍 마스터링 총괄
> - **스카이다이브 트랙과의 명확한 구분**:
>   - **`/zz25direct(m)`** = 실시간 웹 신스·즉흥 루프 스케치·초고속 시안 (비율 1~2)
>   - **`/zz39craft(m)`** = **7단계 전통 장인 결정론 음악·스템·MIDI 마스터 파이프라인** (비율 10 · 주력 프로덕션 · 필요 시 `/zz25direct(m)` 스케치를 멀티트랙 Stem/MIDI 정밀 마스터링으로 승격)
> - **자립 실행 엔진**: `./scripts/zzcraft_m_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*

---

## 1. 전통 장인 7단계 결정론 음악·스템·MIDI 파이프라인 (Zero-Drift Audio Craft)

```text
[Stage 1] 음악 기획·장르·송폼·SOW 고정 (/zz11sow) — 장르·BPM·Key·박자·송폼·목표 LUFS(-14/-16) MUSIC_SPEC.json 확정
    │
[Stage 2] 가사·화성진행·악기편성·큐시트 설계 — 섹션별 Chord·가사 음절·악기 편성·영상 타임코드 큐 ARRANGEMENT.json 고정
    │
[Stage 3] Tier-1 $0 SOTA AI 작곡·보컬 생성 (Suno·FlowMusic 동등·초월) — ACE-Step · YuE · DiffRhythm (+ Colab T4 / /zz32modalzero GPU)
    │
[Stage 4] 정밀 4/6-Stem 분리 & Audio-to-MIDI 전사 — Meta Demucs(htdemucs_6s) · Spotify Basic Pitch(.mid) · music21/mido 정밀 악보·편곡
    │
[Stage 5] 결정론 신스·SoundFont·멀티트랙 편곡 & 절차적 SFX — FluidSynth(CLI 격리)+Permissive SF2 · Tone.js · Python DSP 스테레오 SFX
    │
[Stage 6] 스튜디오 믹싱 & 방송·스트리밍 표준 마스터링 — 트랙 EQ·컴프·나레이션 자동 덕킹(-12dB) · FFmpeg 2-Pass EBU R128(-14/-16 LUFS, TP -1.0dBTP)
    │
[Stage 7] 장인 전수 오디오·MIDI 정량 QA & 봉인 — zzcraft_m_engine.py qa(WAV 피크/클리핑 0건·MIDI MThd/MTrk·MP3/FLAC 실측) + /zz36sota verify + /zz12dod
```

---

## 2. 6대 영역 최고급 `$0` SOTA 오픈소스 풀스택 (상업용 Permissive 최우선)

| 영역 | 장인 품질 기준 | 채택 `$0` SOTA Permissive 오픈소스 스택 | 라이선스 |
| :--- | :--- | :--- | :---: |
| **1. AI 풀트랙 작곡·보컬송** | Suno · FlowMusic 동등·초월 보컬·반주 생성 | `ACE-Step` · `YuE` · `DiffRhythm` (+ 무료 Colab T4 / `/zz32modalzero` GPU) | **Apache-2.0** |
| **2. 4/6-Stem 정밀 음원분리** | Vocals·Drums·Bass·Guitar·Piano·Other 분리 | `Meta Demucs (htdemucs / htdemucs_6s)` (`-30.8 dB` BGM 완전 소거 · 음성 99.7% 보존) | **MIT** |
| **3. Audio-to-MIDI · 코드 편곡** | 다성부 정밀 MIDI 전사 & DAW 수정 호환 | `Spotify Basic Pitch` · `mido` · `pretty_midi` · `music21` | **Apache-2.0 / MIT / BSD-3** |
| **4. 신스·SoundFont·절차적 SFX** | 100% 결정론 악기 렌더 & 영상 동기 SFX | `Tone.js` · `FluidSynth CLI`(격리) + `FluidR3_GM`/`GeneralUser GS` SF2 · `Python DSP` | **MIT / Permissive / CLI격리** |
| **5. 스튜디오 믹싱·마스터링** | 스트리밍 `-14 LUFS` · 방송/유튜브 `-16 LUFS` | `FFmpeg CLI`(격리 · 2-Pass `loudnorm`·`highpass`/`lowpass`·`sidechaincompress`) | **LGPL/GPL (CLI 격리)** |
| **6. 5종 멀티포맷 출고·자동 QA** | 클리핑 `0건` · Stems + MIDI + 마스터 완결 | `24-bit WAV` · `FLAC` · `320k MP3` · `Stems/` · `.mid` + `zzcraft_m_engine.py qa` 정량 실측 | **PSF (Python stdlib)** |

- **상업 배포 라이선스 안전장치**: `CC-BY-NC`(비상업) 가중치 모델은 상업 배포 트랙에서 자동 차단하고 `Apache-2.0`/`MIT` 모델(`ACE-Step`, `YuE`, `DiffRhythm`, `Demucs`, `Basic Pitch`)을 최우선 채택한다.
- **선택적 하이브리드 플러그인 슬롯**: 기본 `$0` SOTA 오픈소스 파이프라인을 100% 자립 유지하되, 보유 중인 상용 생성 음원(Suno·FlowMusic 등)을 Stage 4~7 6-Stem 분리·MIDI 추출·재편곡·방송 마스터링 파이프라인에 무손실 결합 가능.

---

## 3. 절대 품질 금지선 (Craftsman Music Iron Rules)
1. **디지털 클리핑 `0건` & 트루피크 안전선 준수**: 최종 마스터 WAV에서 `0.0 dBFS` 클리핑 샘플 `0건` 및 True Peak `≤ -1.0 dBTP`를 `zzcraft_m_engine.py qa`로 수학적 실측한다.
2. **타인 저작권 음원·보컬 무단 복제 `0%`**: 특정 상용 곡 멜로디·원곡 보컬 무단 모방/샘플링을 금지하고, 100% Clean-Room 오리지널 작곡 또는 허가된 Permissive SoundFont/MIDI만 사용한다.
3. **영상(`/zz38craft(v)`) `0.00초` 타임코드 동기 & 나레이션 덕킹**: 영상용 BGM/OST는 대사 구간에서 자동 `-12 dB` 덕킹과 `apad=whole_dur` 길이 100% 일치를 강제한다.
4. **무덮어쓰기 & Stems+MIDI 원천 보존**: 마스터 MP3만 남기지 않고 `result/[001]~[999]`에 **무손실 WAV + Stems + MIDI + 큐시트**를 함께 보존해 언제든 1트랙만 정밀 수정할 수 있게 한다.

---

## 4. 호출 즉시 실행 프로토콜

```powershell
# 1) 전통 장인 7단계 음악·스템·MIDI 마스터 공정 및 /zz25direct(m) 2-Track 안내 (기본 실행)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz39craft(m)\scripts\zzcraft_m_engine.py"

# 2) 6대 영역 최고급 $0 SOTA Permissive 오픈소스 음악 풀스택 & 라이선스 매트릭스 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz39craft(m)\scripts\zzcraft_m_engine.py" stack

# 3) 작업 목표 -> 7단계 장인 음악 설계 명세서(MUSIC_SPEC.json + 송폼 큐시트) 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz39craft(m)\scripts\zzcraft_m_engine.py" plan `
  --task "AI 트렌드 오프닝 시네마틱 OST + 6-Stem + MIDI 제작" `
  --genre "cinematic_ost" `
  --bpm 112 `
  --key "C minor" `
  --duration 120 `
  --dir "<대상폴더>"

# 4) 산출물 폴더 정량 QA 실측 (WAV 피크 dBFS·클리핑 0건·MIDI MThd/MTrk·MP3/FLAC 실측)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz39craft(m)\scripts\zzcraft_m_engine.py" qa --dir "<산출물폴더>"

# 5) /zz36sota & /zz19opensource 이중 방어막 Clean-Room + $0 무결성 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz39craft(m)\scripts\zzcraft_m_engine.py" audit --dir "<대상폴더>"
```

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·pathlib·wave·struct·math·subprocess)` | **PSF License (Permissive)** | 7단계 음악·큐시트 설계 명세서 생성 · WAV 피크 dBFS/클리핑·MIDI(MThd/MTrk)·오디오 정량 QA 실측 |
| `ACE-Step · YuE · DiffRhythm (+ Colab T4 / Modal GPU)` | **Apache-2.0** | 상업 허용 `$0` SOTA AI 풀트랙 작곡·가사 보컬송 생성 (비상업 NC 가중치 배제) |
| `Meta Demucs (htdemucs / htdemucs_6s)` | **MIT** | 4/6-Stem 정밀 음원분리 (Vocals·Drums·Bass·Guitar·Piano·Other · `-30.8 dB` 분리) |
| `Spotify Basic Pitch · mido · pretty_midi · music21` | **Apache-2.0 / MIT / BSD-3** | Audio-to-MIDI 다성부 정밀 전사 · 코드 기반 악보/화성 편곡 · DAW 호환 `.mid` 출력 |
| `Tone.js · FluidR3_GM / GeneralUser GS SoundFont` | **MIT / Permissive** | 결정론 신스·멀티트랙 악기 렌더링 및 절차적 스테레오 SFX 합성 |
| `FFmpeg CLI · FluidSynth CLI (외부 프로세스 격리)` | **LGPL/GPL (CLI Process Isolation)** | 본체 코드 미혼입 · 외부 CLI 호출로 EBU R128(`-14/-16 LUFS`) 2-Pass 마스터링·덕킹·SoundFont 렌더 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz장인정신(m)_적용기법` (APPLIED_TECH_SBOM.md)](../../zz39craft%28m%29/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 39 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [39] `/zz39craft(m)` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 39 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-39-001"
> ```
