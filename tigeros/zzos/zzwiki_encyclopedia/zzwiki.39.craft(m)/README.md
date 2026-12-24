# 📖 `/zzwiki.39.craft(m)` — ZZ-OS `[39]` `/zz39craft(m)` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.38.craft(v)`](../zzwiki.38.craft%28v%29/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.40.craft(webapp)`](../zzwiki.40.craft%28webapp%29/README.md)  
> [원본 SKILL.md](../../zz39craft%28m%29/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz39craft%28m%29/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.39.craft(m)`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 4) 전통 장인 방식 결정론 마스터 시리즈 (`37 ~ 45`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: AI 작곡·6-Stem 분리·MIDI 전사·EBU R128 마스터링 7단계 장인 음악 마스터 엔진. (/zz39craft(m) · /zz장인정신(m))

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

> **공식 4조 1셋트**: `/zz39craft(m)` · `/zzcraft(m)` · `/zz장인정신(m)` · `/zz장인정신(m)_적용기법`  
> **자립 실행 엔진**: [scripts/zzcraft_m_engine.py](./scripts/zzcraft_m_engine.py) *(Python 3 stdlib · `$0`)*
> **Dual-Display 표준**: 상단 공통 입력 ➔ 하단 좌(`Direct`) / 우(`Craft`) + 각 패널 `[ ⛶ 전체화면 ]` · 3단계 출고(모두아이·AWS·유튜브)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz39craft(m)\scripts\zzcraft_m_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zz_dual_hub_builder.py" build --domain m --out-dir "<출력폴더>"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz39craft(m)" --with-opensource`)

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
