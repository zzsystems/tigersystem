# 📖 `/zzwiki.32.modal` — ZZ-OS `[32]` `/zz32modal` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.31.nanobanana3`](../zzwiki.31.nanobanana3/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.33.osli`](../zzwiki.33.osli/README.md)  
> [원본 SKILL.md](../../zz32modal/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz32modal/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.32.modal`** · **현재 진화 버전**: **`v2.0`** · **누적 실전 사례**: **`1건`**
- **소속 카테고리**: 3) 특화 스튜디오 · 감사 · SOTA 방어막 (`30 ~ 36`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [32] 공식 Modal(modal.com) 기반 제로토큰·제로발열 서버리스 클라우드 GPU 오프로드 엔진(/zz32modal · /zzmodal · /zz모달). 무료 월 $30 크레딧·Scale-to-Zero·초당 과금 Modal 클라우드 GPU(T4·L4·A10G·A100)로 이미지생성(FLUX.1·/zz나노바나나3 브리지)·Whisper·Demucs·TTS·vLLM·병렬배치를 100% 오프로드해 로컬 PC 발열 0%·LLM 토큰 소모 0%를 실현한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz32modal`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzmodal`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz모달`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz모달_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzmodal <원하는 작업 내용>` 또는 `/zz모달 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzmodal + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz32modal`**
> - **영문형**: **`/zzmodal`**
> - **한글형**: **`/zz모달`**
> - **시너지 연동**: **`/zz19opensource`** (`$0` SOTA 스택) · **`/zz31nanobanana3`** (Colab 대신 Modal Scale-to-Zero GPU 엔드포인트 직결)
> - **자립 실행 엔진**: `./scripts/zzmodal_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 3-Zero 절대 철학 (Modal Serverless Architecture)
1. **제로발열 (Zero-Heat · Zero Local Fan Noise)**:
   - 무거운 AI 추론(FLUX.1 이미지 생성, Whisper 자막, Demucs 음원분리, TTS, vLLM, 병렬 배치)을 로컬 노트북 CPU/GPU가 아닌 **Modal (`modal.com`) 클라우드 GPU(T4 · L4 · A10G · A100 · H100)**에서 실행해 PC 발열·팬 소음·배터리 소모를 `0%`로 차단한다.
2. **제로토큰 (Zero-Token Burn)**:
   - 반복 생성·대량 파싱·미디어 처리에 에이전트 LLM 토큰을 태우지 않고, **Modal Python 함수 1회 작성 → `modal run` / `modal deploy` 오프로드**로 LLM 토큰 소모를 `0%`로 최소화한다.
3. **제로유휴과금 (Scale-to-Zero · 월 `$30` 무료 크레딧)**:
   - Modal Starter 플랜 기본 제공 **월 `$30` 무료 크레딧 + 1 TiB 무료 Volume + 최대 10 GPU 동시 실행**을 활용하며, **초 단위 과금 + 미사용 시 컨테이너 `0`개(Scale-to-Zero)**로 유휴 비용 `$0`을 보장한다.

---

## 2. 6대 제로토큰·제로발열 기본 템플릿 (`scaffold`)

| 템플릿 | GPU 권장 | 핵심 용도 & SOTA 스택 | 연계 모듈 |
| :---: | :---: | :--- | :--- |
| **`flux`** | `L4` / `A10G` | `FLUX.1-schnell` / `Z-Image-Turbo` FastAPI 엔드포인트 (`/health`, `/gpu/generate`) | `/zz31nanobanana3` 직결 |
| **`whisper`** | `T4` | `faster-whisper` (`large-v3-turbo`) 초고속 자막·SRT 생성 | 영상·강의 자막화 |
| **`demucs`** | `T4` | `Demucs htdemucs` BGM 완전 제거·보컬 추출 | 영상 오디오 마스터링 |
| **`tts`** | `T4` | `Kokoro` / `F5-TTS` 서버리스 고속 음성 합성 | 멀티보이스 나레이션 |
| **`llm`** | `L4` / `A10G` | `Gemma 3` / `Qwen 2.5` 서버리스 대량 분류·요약 (LLM 토큰 0 소모) | 대량 문서·데이터 배치 |
| **`batch`** | `T4` × N | `.map()` 기반 최대 10 GPU 동시 병렬 처리 골격 | 대용량 야간 배치 |

---

## 3. 호출 즉시 실행 프로토콜

```powershell
# 1) 로컬 Modal CLI 설치·인증 상태 및 제로발열 준비도 0.5초 진단
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" status

# 2) 6대 제로토큰·제로발열 GPU 템플릿 카탈로그 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" catalog

# 3) 대상 폴더 result/[NNN]_modal_<템플릿>/에 즉시 실행 가능한 Modal 앱 자동 생성 (덮어쓰기 0%)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" scaffold --template flux --dir "<현재_작업폴더>"

# 4) GPU별 예상 크레딧 소모 및 월 $30 무료 한도 사전 시뮬레이션
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" estimate --gpu L4 --minutes 30
```

---

## 4. 최초 1회 Modal 무료 연동 (30초 셋업)
```powershell
pip install modal
modal setup
# 브라우저에서 modal.com 로그인(GitHub/Google) -> 월 $30 무료 크레딧 자동 활성화!
```

## 5. 절대 준수 원칙
- 기존 `result/[001]~[999]` 번호를 절대 덮어쓰지 않는다.
- 장시간 상시 실행(무한 루프/유휴 컨테이너 고정)을 금지하고 반드시 **Scale-to-Zero (`scaledown_window=60`~`120`초)**와 **`timeout` 상한**을 명시해 무료 `$30` 크레딧 낭비를 `0%` 차단한다.
- **[필수 무중단 이중화 원칙 · Modal ≡ Hugging Face 병행]**: 앞으로 Modal 서비스를 활용하는 모든 앱은 **반드시 Hugging Face(Inference Router / 오픈웨이트)와 Tier 1 동급 병행(`balanced` / `hf_first` / `modal_first` + 상호 자동 페일오버)** 구조를 기본 탑재한다. Modal 월 무료 한도(`$29`/`$30`) 소진 또는 타 프로젝트와 크레딧 경합 시에도 **중단 없이(0-Downtime)** Hugging Face(및 후순위 무료 Colab T4)로 자동 전환되도록 설계하며, 외부 배포 시에는 본부장님 개인 Modal URL/키를 절대 하드코딩하지 않고 인증 잠금 또는 `BYO-Key` 구조를 적용한다.

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Modal Python SDK (modal.com Serverless Starter 월 $30 무료)` | **Apache-2.0 SDK / Cloud Platform** | Scale-to-Zero 클라우드 GPU(T4·L4·A10G·A100) 오프로드 — 로컬 발열 0%·토큰 0% |
| `FLUX.1-schnell · faster-whisper · Demucs · Qwen2.5 · edge-tts` | **Apache-2.0 / MIT / LGPL** | 6대 제로토큰·제로발열 GPU 템플릿(flux·whisper·demucs·tts·llm·batch) |
| `Python 3 표준 라이브러리` | **PSF License (Permissive)** | 환경 진단·비용 시뮬레이터·무덮어쓰기 스캐폴딩 엔진 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz모달_적용기법` (APPLIED_TECH_SBOM.md)](../../zz32modal/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
### `CASE-32-001` — ZZ-OS [32] /zz32modal 명칭 통일 및 Modal ≡ Hugging Face 필수 무중단 이중화·$29 무료 한도 잠금 실전 적용 (2026-12-21)
- **적용 상황·방법**: Modal Starter 무료 $30 크레딧 해제 후 Usage limit $29 잠금($0 실결제) + L4 GPU 60% 절감 + 비공개 내부 GPU 격리 + Hugging Face Tier 1 동급 병행 표준 확립
- **실측 결과**: 최초 볼륨 캐싱·원화 13장 $0.47 완주, 3회 체험 게이트·일일 60회 퓨즈 실측 통과, ZZ-OS 47/47 전수 감사 PASS
- **핵심 교훈(고도화 포인트)**: 공개 서비스용 Modal GPU는 비인증 공개 URL을 제거하고 CPU 게이트웨이 내부 호출로 격리하며, 반드시 Hugging Face와 동급 병행(BYO-Key)으로 무중단·무과금 운영
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [32] `/zz32modal` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
| **`v2.0`** | 2026-12-21 | 실전 사례 반영: /zz32modal·/zzmodal·/zz모달 4조1셋트 명칭 통일 및 Modal ≡ Hugging Face 필수 무중단 이중화·Usage limit $29 안전 잠금 원칙 명문화 | `CASE-32-001` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 32 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-32-001"
> ```
