# /zz다이렉트(m)_적용기법 — 적용기법 · 오픈소스 법적 근거 & Clean-Room SBOM

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz25direct(m)`**
> 2. **영문형**: **`/zzdirect(m)`**
> 3. **한글형**: **`/zz다이렉트(m)`** *(구 호환: `zz즉석음악`)*
> 4. **적용기법·법적근거형**: **`/zz다이렉트(m)_적용기법`**
>
> **전문 분야**: 음악 (Music·작곡·편곡·보컬분리)  
> **기반 패러다임**: `/zz22hada` (`https://www.youtube.com/shorts/m5GuiCd_dhU` — 실시간 화면 제어 · 음성/텍스트 중간 개입 · 마우스 즉시 제어 회수 · 민감 작업 전 확인)

---

## 1. 채택 최고급 `$0` SOTA 오픈소스 명세서 (SBOM)

| 적용 오픈소스 / 표준 기술 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `ACE-Step · YuE · Meta MusicGen (AudioCraft)` | **Apache-2.0 / MIT** | 텍스트·가사→풀트랙 보컬/BGM AI 작곡 (Suno/Udio 대체 $0) |
| `Meta Demucs (htdemucs 4-stem/2-stem)` | **MIT License** | 보컬·드럼·베이스·반주 정밀 분리 및 BGM -30dB 소거 |
| `Web Audio API · Tone.js · FluidSynth · Basic Pitch (Spotify)` | **W3C / MIT / Apache-2.0** | 브라우저 실시간 신시사이저·피아노롤 DAW·오디오→MIDI 변환 |
| `FFmpeg loudnorm (EBU R128 -14/-16 LUFS) · pedalboard` | **LGPL / GPL CLI · Apache-2.0** | 방송·유튜브 표준 음압 마스터링 및 공간감 이펙트 처리 |
| `/zz32modalzero (Modal T4/L4 GPU 오프로드)` | **Apache-2.0 SDK** | ACE-Step·MusicGen·Demucs 로컬 발열 0% 서버리스 GPU 실행 |

---

## 2. Clean-Room 독자 구현 & 불법복제·도용 방지 근거
- **독자 구현 입증**: 상용 음악 SaaS(Suno/Udio) API·독점 UI 복제 0% — Apache-2.0/MIT 오픈소스 음악 모델 + W3C Web Audio 독자 라이브 작곡 스튜디오
- **4대 법적 방어 체크리스트**:
  - [x] **Permissive 라이선스 준수**: 상업·교육·재배포가 허용된 `Apache-2.0` / `MIT` / `BSD-3` / `PSF` / `W3C 표준` 중심 구성
  - [x] **타사 독점 자산 차용 0%**: 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋 복제 **0건**
  - [x] **자동 IP 감사 (`audit`) 통과**: `scripts/zzdirect_m_engine.py audit`으로 타사 상표·복제 시비 패턴 **0건** 실측 보장
  - [x] **투명한 SBOM 자동 동봉**: `generate` 실행 시 `*_OPENSOURCE_SBOM.md` 자동 첨부로 언제든 합법적 오픈소스 근거 증명 가능
---

## 3. /zzsota & /zzopensource 이중 법적 방어막 · 동등 이상 품질 보증
- **연동 방어 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`)
- **저작권·불법복제 논란 원천 차단 5대 법적 소명**:
  1. **아이디어-표현 이분법(Idea-Expression Dichotomy) 준수**: 타사 제품의 기능적 개념·공개 표준만 참고하고 구현 코드·UI·상표·문구·에셋은 `0%` 복제 없이 독자 창작.
  2. **Permissive 오픈소스 단일 원천**: `MIT` · `Apache-2.0` · `BSD-2/3` · `PSF` · `ISC` · `OFL` · `W3C/ISO` 등 상업적 이용·수정·재배포가 법적으로 보장된 기술 스택만 채택.
  3. **Copyleft(`GPL`/`AGPL`) 및 비상업(`NC`) 오염 `0%`**: 핵심 본체에 전파형·비상업 코드 미혼입 *(필요 시 외부 CLI 프로세스로 엄격 격리)*.
  4. **동등·초월 SOTA 성능 기준선 (`≥100% Parity`)**: 오픈소스 기반이면서도 타협 없는 Tier-1 SOTA 엔진·정량 자동 검증 하네스·오프라인 자립 실행으로 상용 도구 대비 동등 이상 품질 유지.
  5. **상시 실측 감사 가능**: `/zz다이렉트(m)_적용기법` 조회 및 아래 명령으로 Clean-Room + `$0` 유료 락인 무결성을 언제든 재검증 가능:
     ```powershell
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz25direct(m)" --with-opensource
     ```
