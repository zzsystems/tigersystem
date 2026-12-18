---
name: zz22hada
description: "ZZ-OS [22] 공식 올인원 실시간 창작·제어 최상위 마스터 엔진(/zz22hada · /zzhada · /zz하다 · /zz하다_적용기법). /zz하다 단일 호출만으로 22~29 전 8개 모듈(실시간 작도·23 그리기 d·24 비디오 v·25 음악 m·26 웹앱 webapp·27 문서 t·28 PPT 슬라이드 ps·29 종합 mds)의 모든 기법을 Clean-Room $0 SOTA 오픈소스로 자동 라우팅·실행·검증한다. [4조1셋트: /zz22hada · /zzhada · /zz하다 · /zz하다_적용기법]"
---

# /zz22hada (= /zzhada · /zz하다 · /zz하다_적용기법) — All-in-One 통합 실시간 창작·제어 사령탑 (`v3.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz22hada`**
> - **영문형**: **`/zzhada`** *(구 호환: `/zzskydive`)*
> - **한글형**: **`/zz하다`**
> - **적용기법·법적근거형**: **`/zz하다_적용기법`**
> - **단일 진입 철학**: **`/zz하다` 한 마디만으로 `22~29` 전 8개 모듈의 모든 기법을 자동 판별·연동 실행**한다.
> - **4대 실시간 안전·제어 원칙**: ① 실시간 화면 인식·직접 조립 · ② 음성/텍스트 중간 개입 · ③ 마우스 이동/중단 시 즉시 제어 회수 · ④ 민감 작업 전 자동 확인 멈춤 *(Clean-Room 독자 구현 · 타사 상표·코드 복제 0%)*
> - **자립 통합 엔진**: `./scripts/zzhada_engine.py` *(Python 3 표준 라이브러리 전용 · 유료 API `$0.00`)*

---

## 1. `/zz하다` 하나로 직결 제어하는 `22 ~ 29` 전 8대 모듈 기법 총괄

| # | 직결 모듈 | 전문 분야 | `/zz하다` 통합 시 발휘되는 핵심 기법 & `$0` SOTA 스택 |
| :-: | :--- | :--- | :--- |
| **22** | **`/zz22hada`** ★ | **올인원 지휘·실시간 멀티아트보드** | `/grill-me` 1문1답 · 2D 벡터/도트 화이트보드/3D PBR 자동전환 · 실시간 커서/스마트가이드 · 음성/텍스트 개입 · 즉시 제어회수 |
| **23** | `/zz23direct(d)` | **그리기 (`d`)** | `VTracer`·`Rough.js`·`FLUX.1-schnell`·`Z-Image-Turbo`·`ControlNet`·`IP-Adapter`·`SAM 2`·`LaMa`·`Real-ESRGAN`·`RapidOCR`·`.PSD/.PPTX` |
| **24** | `/zz24direct(v)` | **비디오 (`v`)** | 멀티트랙 타임라인 60fps 라이브 조립 · `Wan2.1/2.2`·`MuseTalk 1.5`·`LivePortrait`·`FFmpeg` MP4 마스터링·`faster-whisper` 자막 |
| **25** | `/zz25direct(m)` | **음악 (`m`)** | `ACE-Step`·`YuE`·`MusicGen` AI 작곡 · `Demucs` 보컬/BGM 분리(-30dB) · `Tone.js`/`Basic Pitch` MIDI · EBU R128 마스터링 |
| **26** | `/zz26direct(webapp)` | **웹앱 (`webapp`)** | `Vite`·`React`·`Tailwind`·`DuckDB-WASM`·`ECharts`/`Plotly`·`FastAPI`·`Playwright QA`·`Vercel Hobby $0` 1클릭 배포 |
| **27** | `/zz27direct(t)` | **문서 (`t`)** | `Typst` KS A3/A4 출판 PDF · `WeasyPrint` · `python-docx` · `lxml` 공공한글(`HWPX`) · `Docling`/`PyMuPDF` 역공학 |
| **28** | `/zz28direct(ps)` | **PPT 슬라이드 (`ps`)** | `python-pptx` 100% 수정가능 네이티브 PPTX · `Matplotlib 300-DPI` 차트 · `[0026]` `DESIGN.md`/`BUSINESS_DNA.md` · 전수 육안 QA |
| **29** | `/zz29direct(mds)` | **종합 (`mds`)** | 위 6대 전문 분야 동시 복합 프로젝트 오케스트레이션 + 기존 무한창작 5대 모드(이미지·전개도·비디오·화이트보드·그래프) 완전 계승 |

- **GPU·오픈소스 부스터 연동**: `/zz19opensource` (11대 SOTA) · `/zz31nanobanana3` (무료 HF/Colab/ONNX) · `/zz32modalzero` (Modal 월 `$30` 무료 제로발열 GPU)

---

## 2. 호출 즉시 실행 프로토콜 (`/zz하다 <무엇이든>`)

```powershell
# 1) 자연어 요청 -> 22~29 중 최적 전문/복합 엔진 자동 라우팅 판정
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zzhada_engine.py" route --task "<사용자 요청>"

# 2) /zz하다 하나로 23~29 중 원하는 분야(d|v|m|webapp|t|ps|mds|all) 직접 생성·조회·감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zzhada_engine.py" run --domain d --action stack
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zzhada_engine.py" generate --dir "<대상폴더>" --domain mds --title "zz22hada_프로젝트"

# 3) 22~29 전 8개 모듈 Clean-Room IP 일괄 감사 (타사 상표·복제 0건 실측 증명)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zzhada_engine.py" audit

# 4) 통합 마스터 금고 상태 / 통합 SBOM 오픈소스 법적 근거 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zzhada_engine.py" info
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zzhada_engine.py" sbom
```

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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz22hada`** (번호형) · **`/zzhada`** (영문형) · **`/zz하다`** (한글형) · **`/zz하다_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz하다_적용기법` 호출 시 동작**: `22~29` 전 8개 모듈에 채택된 허용적 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 통합 감사 결과를 즉시 보고한다.
