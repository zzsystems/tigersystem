# /zz장인정신(m)_적용기법 — 적용기법 · 오픈소스 법적 근거 & Clean-Room SBOM

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz39craft(m)`**
> 2. **영문형**: **`/zzcraft(m)`**
> 3. **한글형**: **`/zz장인정신(m)`**
> 4. **적용기법·법적근거형**: **`/zz장인정신(m)_적용기법`**
>
> **모듈 요약**: ZZ-OS [39] 공식 전통 장인 방식 최고급 음악·스템·MIDI·마스터링 마스터 엔진(`/zz39craft(m)` · `/zzcraft(m)` · `/zz장인정신(m)` · `/zz장인정신(m)_적용기법`). AI 풀트랙 작곡·6-Stem 분리·오디오→MIDI 전사·멀티트랙 편곡·방송표준 EBU R128 마스터링을 7단계 결정론 파이프라인과 `/zzsota` + `/zzopensource` 최정상 `$0` Permissive 오픈소스 풀스택으로 구축하여 불법복제 시비 `0%` Clean-Room을 달성한다.

---

## 1. 채택 오픈소스 & 표준 기술 명세서 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·pathlib·wave·struct·math·subprocess)` | **PSF License (Permissive)** | 7단계 음악·큐시트 설계 명세서 생성 · WAV 피크 dBFS/클리핑·MIDI(MThd/MTrk)·오디오 정량 QA 실측 |
| `ACE-Step · YuE · DiffRhythm (+ Colab T4 / Modal GPU)` | **Apache-2.0** | 상업 허용 `$0` SOTA AI 풀트랙 작곡·가사 보컬송 생성 (비상업 NC 가중치 배제) |
| `Meta Demucs (htdemucs / htdemucs_6s)` | **MIT** | 4/6-Stem 정밀 음원분리 (Vocals·Drums·Bass·Guitar·Piano·Other · `-30.8 dB` 분리) |
| `Spotify Basic Pitch · mido · pretty_midi · music21` | **Apache-2.0 / MIT / BSD-3** | Audio-to-MIDI 다성부 정밀 전사 · 코드 기반 악보/화성 편곡 · DAW 호환 `.mid` 출력 |
| `Tone.js · FluidR3_GM / GeneralUser GS SoundFont` | **MIT / Permissive** | 결정론 신스·멀티트랙 악기 렌더링 및 절차적 스테레오 SFX 합성 |
| `FFmpeg CLI · FluidSynth CLI (외부 프로세스 격리)` | **LGPL/GPL (CLI Process Isolation)** | 본체 코드 미혼입 · 외부 CLI 호출로 EBU R128(`-14/-16 LUFS`) 2-Pass 마스터링·덕킹·SoundFont 렌더 |

---

## 2. Clean-Room 독자 구현 & 불법복제·도용 방지 근거
- **독자 구현 입증**: 타사 상용 AI 음악 SaaS·DAW의 소스코드·독점 모델 가중치·상표·UI 에셋·저작권 음원을 단 `0%`도 복제하지 않고, 국제 오디오/MIDI 표준(`RIFF WAV`·`SMF MIDI 1.0`·`EBU R128`·`FLAC`)과 상업 허용 Permissive SOTA 오픈소스 위에 독자 7단계 결정론 음악·스템·MIDI 파이프라인과 정량 QA 하네스를 구축.
- **4대 법적 방어 체크리스트**:
  - [x] **Permissive 라이선스 준수**: 상업·교육·재배포가 허용된 `PSF` / `MIT` / `Apache-2.0` / `BSD-3` / `ISO·EBU 표준` 중심 구성
  - [x] **타사 독점 자산 차용 0%**: 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋·저작권 음원 복제 **0건**
  - [x] **GPL 강제 전파 오염 0%**: 핵심 본체 코드에 강제 전파형(Copyleft) 코드 미혼입 *(`FFmpeg CLI`·`FluidSynth CLI`는 외부 프로세스 호출로 완전 격리)*
  - [x] **투명한 출처·라이선스 고지**: 본 `APPLIED_TECH_SBOM.md` 및 `/zz장인정신(m)_적용기법` 호출로 언제든 오픈소스 근거 즉시 증명 가능

---

## 3. /zzsota & /zzopensource 이중 법적 방어막 · 동등 이상 품질 보증
- **연동 방어 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`)
- **저작권·불법복제 논란 원천 차단 5대 법적 소명**:
  1. **아이디어-표현 이분법(Idea-Expression Dichotomy) 준수**: 타사 제품의 기능적 개념·공개 표준만 참고하고 구현 코드·UI·상표·문구·에셋은 `0%` 복제 없이 독자 창작.
  2. **Permissive 오픈소스 단일 원천**: `MIT` · `Apache-2.0` · `BSD-2/3` · `PSF` · `ISC` · `OFL` · `W3C/ISO` 등 상업적 이용·수정·재배포가 법적으로 보장된 기술 스택만 채택.
  3. **Copyleft(`GPL`/`AGPL`) 및 비상업(`NC`) 오염 `0%`**: 핵심 본체에 전파형·비상업 코드 미혼입 *(필요 시 외부 CLI 프로세스로 엄격 격리)*.
  4. **동등·초월 SOTA 성능 기준선 (`≥100% Parity`)**: 오픈소스 기반이면서도 타협 없는 Tier-1 SOTA 엔진·정량 자동 검증 하네스·오프라인 자립 실행으로 상용 도구 대비 동등 이상 품질 유지.
  5. **상시 실측 감사 가능**: `/zz장인정신(m)_적용기법` 조회 및 아래 명령으로 Clean-Room + `$0` 유료 락인 무결성을 언제든 재검증 가능:
     ```powershell
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz39craft(m)" --with-opensource
     ```
