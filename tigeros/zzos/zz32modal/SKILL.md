---
name: zz32modal
description: "ZZ-OS [32] 공식 Modal(modal.com) 기반 제로토큰·제로발열 서버리스 클라우드 GPU 오프로드 엔진(/zz32modal · /zzmodal · /zz모달). 무료 월 $30 크레딧·Scale-to-Zero·초당 과금 Modal 클라우드 GPU(T4·L4·A10G·A100)로 이미지생성(FLUX.1·/zz나노바나나3 브리지)·Whisper·Demucs·TTS·vLLM·병렬배치를 100% 오프로드해 로컬 PC 발열 0%·LLM 토큰 소모 0%를 실현한다. [4조1셋트: /zz32modal · /zzmodal · /zz모달 · /zz모달_적용기법]"
---

# /zz32modal (= /zzmodal · /zz모달) — Modal 기반 제로토큰 · 제로발열 서버리스 GPU 엔진 (`v1.0`)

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
python "C:\Users\note\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" status

# 2) 6대 제로토큰·제로발열 GPU 템플릿 카탈로그 조회
python "C:\Users\note\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" catalog

# 3) 대상 폴더 result/[NNN]_modal_<템플릿>/에 즉시 실행 가능한 Modal 앱 자동 생성 (덮어쓰기 0%)
python "C:\Users\note\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" scaffold --template flux --dir "<현재_작업폴더>"

# 4) GPU별 예상 크레딧 소모 및 월 $30 무료 한도 사전 시뮬레이션
python "C:\Users\note\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" estimate --gpu L4 --minutes 30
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

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource 동등·초월 품질 규격
- **적용 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`) — **단독·합동 실행 완전 호환**
- **동등·초월 품질 보증 (`G1 · SOTA ≥ Parity`)**: 저품질 타협 `0%` — 상용·기존 도구 대비 **동등 또는 동등 이상(`≥100%`)의 기술·모델·성능·출력 품질**을 기본 기준선으로 유지한다.
- **비용 `$0`·토큰 최소화 (`G2 · Open-Source First`)**: 유료 API 강제 락인 `0%` — 허용적(Permissive) SOTA 오픈소스와 로컬·결정론 스크립트 오프로드(`85~100%`)를 최우선 적용한다. *(유료 에셋은 기본 `$0` 버전을 훼손하지 않는 선택적 플러그인 슬롯으로만 분리)*
- **불법복제·도용 시비 `0%` (`G3 · Clean-Room 5중 방어`)**:
  1. 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋·비공개 프롬프트 복제 **`0건`**
  2. 공개 표준(`W3C`·`ISO`·`POSIX`·`SPDX`) 및 기능 명세로부터 **100% Clean-Room 독자 설계·구현**
  3. 상업·교육·재배포 허용 **Permissive 라이선스(`MIT`·`Apache-2.0`·`BSD`·`PSF`·`ISC`·`OFL`)** 전용 채택
  4. 강제 전파형 Copyleft(`GPL`/`AGPL`) 핵심 본체 미혼입 *(필요 시 외부 CLI 프로세스 호출로 완전 격리)*
  5. 본 모듈의 [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md) 및 아래 원커맨드 실측 감사로 언제든 법적 무결성 즉시 입증:
     ```powershell
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz32modal" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz32modal`** (번호형) · **`/zzmodal`** (영문형) · **`/zz모달`** (한글형) · **`/zz모달_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz모달_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
