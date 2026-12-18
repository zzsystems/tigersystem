# 📖 `/zzwiki.36.sota` — ZZ-OS `[36]` `/zz36sota` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.35.opensourceli`](../zzwiki.35.opensourceli/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.37.craft(d)`](../zzwiki.37.craft%28d%29/README.md)  
> [원본 SKILL.md](../../zz36sota/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz36sota/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.36.sota`** · **현재 진화 버전**: **`v1.1`** · **누적 실전 사례**: **`1건`**
- **소속 카테고리**: 3) 특화 스튜디오 · 감사 · SOTA 방어막 (`30 ~ 36`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [36] 공식 최고급 SOTA 오픈소스·Clean-Room 나만의 스킬 기법 엔진(/zz36sota · /zzsota · /zz오픈탑 · /zz오픈탑_적용기법). SOTA(현존 최고 수준의 기술·모델·성능)와 /zzopensource를 융합해 불법복제 논란 0%의 허용적(Permissive) 최고급 오픈소스 기반 나만의 독자 스킬 기법을 설계·검증·자산화한다. /zzsota 단독, /zzopensource 단독, /zzsota + /zzopensource 합동 실행을 모두 지원한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz36sota`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzsota`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz오픈탑`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz오픈탑_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzsota <원하는 작업 내용>` 또는 `/zz오픈탑 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzsota + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz36sota`**
> - **영문형**: **`/zzsota`**
> - **한글형**: **`/zz오픈탑`** *(오픈소스 최정상 SOTA 탑티어)*
> - **적용기법·법적근거형**: **`/zz오픈탑_적용기법`**
> - **상호 연동 파트너**: **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`) — **단독 사용 & 합동(`/zzsota + /zzopensource`) 사용 완전 지원**
> - **자립 실행 엔진**: `./scripts/zzsota_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*

---

## 1. 핵심 개념 (SOTA + `/zzopensource` = 불법복제 논란 0% 나만의 최정상 스킬 기법)

1. **현존 최고 성능 (State of the Art · SOTA)**:
   - 타협 없는 **현재 시점 최고 수준의 기술·모델·성능**을 목표선으로 고정한다.
2. **불법복제 논란 원천 차단 (Clean-Room 0% Infringement)**:
   - 타사 상용 소스코드·독점 모델 가중치·상표·UI 에셋·비공개 프롬프트 복제 **0%**.
   - 상업·교육·재배포가 법적으로 자유로운 **Permissive 오픈소스 (`MIT` · `Apache-2.0` · `BSD-2/3` · `PSF` · `ISC` · `OFL` · `W3C/ISO 표준`)**만을 선별 채택하고, Copyleft(`GPL/AGPL`)는 핵심 본체 혼입을 차단(필요 시 외부 CLI 프로세스 격리)한다.
3. **나만의 독자 스킬 기법 (My Proprietary Craft on Open SOTA)**:
   - 최고급 오픈소스를 단순 나열하는 수준을 넘어, **독자적 아키텍처·오케스트레이션·자동 검수 하네스·재현 가능한 파이프라인**으로 결합해 **누구도 시비 걸 수 없는 나만의 고유 스킬 기법**으로 완성한다. *(필요 시 `/zz14assetization`으로 영구 스킬 금고 봉인)*

---

## 2. 3대 실행 모드 (단독 실행 · 합동 실행 완전 호환)

| 실행 모드 | 호출 예시 | 수행 범위 및 시너지 |
| :--- | :--- | :--- |
| **Mode A · `/zzsota` 단독** | `/zzsota ...` 또는 `/zz오픈탑 ...` | **SOTA 최고 성능 기준선 선정 + Clean-Room 불법복제 0% 방어 설계 + 나만의 독자 스킬 아키텍처화 + SBOM 증빙 생성**을 독립 수행 |
| **Mode B · `/zzopensource` 단독** | `/zzopensource ...` 또는 `/zz오픈소스 ...` | ZZ-OS [19] 본연의 **11대 분야 `$0` 오픈소스 매트릭스·LLM 토큰 최소화(85~100% 오프로드)·유료 API 락인 감사**를 독립 수행 |
| **Mode C · 합동 실행 (`+`)** | `/zzsota + /zzopensource ...` 또는 `/zz오픈탑 + /zz오픈소스 ...` | `/zzopensource`의 **`$0` 토큰 최소화·11대 분야 라우팅·유료 API 감사** + `/zzsota`의 **현존 최정상 SOTA 업그레이드·Clean-Room 법적 무결성 게이트·나만의 스킬 기법화·SBOM 자동 발행**을 단일 파이프라인으로 결합 |

---

## 3. 5대 SOTA Clean-Room 품질·법적 게이트

1. **`G1 · Tier-1 SOTA 기준선`**: 분야별 현존 최고급 오픈소스(예: `Three.js/WebXR`, `Whisper large-v3-turbo`, `F5-TTS/CosyVoice 2`, `FLUX.1/Z-Image`, `SAM 2/YOLO11`, `PyMuPDF/Docling/Typst`, `Gemma 3/Qwen`, `DuckDB/Polars`, `CadQuery/KiCad`) 최우선 선정.
2. **`G2 · Permissive 라이선스 검증`**: 허용적 라이선스 우선 채택, `NC(비상업)` / 미확인 라이선스 / `GPL` 본체 혼입 즉시 차단·대체안 제시.
3. **`G3 · Clean-Room 독자 구현`**: 타사 제품의 구현 코드·UI 자산·상표를 베끼지 않고, 공개 표준과 요구 명세로부터 100% 독자 설계·구현.
4. **`G4 · 나만의 스킬 기법 승화`**: 오케스트레이션·결정론적 자동 검증(`assert`/시각감사)·오프라인 자립 실행을 결합한 고유 워크플로우로 패키징.
5. **`G5 · SBOM 법적 근거 즉시 증명`**: 산출물마다 채택 오픈소스 목록·라이선스·Clean-Room 소명서(`APPLIED_TECH_SBOM.md`)를 자동 생성해 언제든 저작권·불법복제 무결성 입증.

---

## 4. 호출 즉시 실행 프로토콜

```powershell
# 1) /zz36sota 3대 실행 모드 & 5대 Clean-Room SOTA 게이트 안내 (기본 실행)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py"

# 2) [/zzsota 단독] 작업 목표 기반 최고급 SOTA 오픈소스 + Clean-Room 나만의 스킬 설계
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" craft --task "고품질 AI 영상·문서 자동화 스킬 구축"

# 3) [/zzsota + /zzopensource 합동] 11대 분야 $0 토큰 오프로드 + 최정상 SOTA Clean-Room 통합 설계
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" craft --task "3D VR 시뮬레이션과 다중성우 음성 안내 구축" --with-opensource

# 4) 대상 프로젝트 Clean-Room·라이선스 무결성 검증 (+ --with-opensource 시 유료 API 감사 동시 실행)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "<대상폴더>" --with-opensource

# 5) 나만의 스킬·프로젝트용 Clean-Room SBOM 법적 근거서 초안 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" sbom --name "나만의_SOTA_스킬" --domains "01,05,11"

# 6) 전체 ZZ-OS 방어막 대상(단순조회 제외 전 모듈) /zzsota & /zzopensource 이중 방어막 일괄 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" audit-zzos
```

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·importlib·pathlib·re·datetime)` | **PSF License (Permissive)** | SOTA 스킬 설계·Clean-Room 무결성 감사·SBOM 초안 자동 생성·`/zz19opensource` 동적 연동 엔진 |
| `ZZ-OS [19] /zz19opensource 카탈로그 연계` | **Permissive Open-Source Governance** | 11대 분야 허용적 SOTA 오픈소스 매트릭스 및 유료 API 락인 감사 연동 (단독/합동 실행) |
| `SPDX 라이선스 분류 체계 (MIT·Apache-2.0·BSD·PSF·ISC·OFL)` | **CC0 / Open Standard** | 허용적(Permissive) vs 전파형(Copyleft) vs 비상업(NC) 라이선스 3단계 적격성 판정 기준 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz오픈탑_적용기법` (APPLIED_TECH_SBOM.md)](../../zz36sota/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
### `CASE-36-001` — ZZ-OS 전 모듈 이중 방어막 일괄 탑재 및 43/43 Clean-Room 감사 (2026-12-18)
- **적용 상황·방법**: 단순조회 3종(33~35)을 제외한 전체 ZZ-OS 모듈에 /zz36sota + /zz19opensource 이중 방어막과 audit-zzos 전수 감사 탑재
- **실측 결과**: 이중방어막 탑재 43/43 · Clean-Room+ 무결성 43/43 · GPL/NC/유료API 락인 0건 PASS
- **핵심 교훈(고도화 포인트)**: 방어막은 문서 선언에 그치지 않고 audit-zzos 원커맨드 정량 검증으로 상시 증명해야 완전하다
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [36] `/zz36sota` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
| **`v1.1`** | 2026-12-18 | 전체 ZZ-OS 방어막 일괄 실측 명령(audit-zzos) 추가 및 /zz19opensource 쌍방향 연동 완성 | `CASE-36-001` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 36 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-36-001"
> ```
