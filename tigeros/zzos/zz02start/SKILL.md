---
name: zz02start
description: "ZZ-OS [02] 공식 CLI 순차 시동 엔진(/zz02start · /zzstart · /zz시작). Antigravity IDE 오른쪽 Agent 패널 접힘 영구 유지(workbench.secondarySideBar.defaultVisibility=hidden) + /usage(쿼터 확인) -> /model(모델 선택) -> /resume(최근 대화 이어하기) 순차 실행을 제공한다. [4조1셋트: /zz02start · /zzstart · /zz시작 · /zz시작_적용기법]"
---

# /zz02start (= /zzstart · /zz시작) — 순차 시동 엔진 (`오른쪽 패널 접힘 유지 → /usage → /model → /resume`)

> **공식 3벌식 호출 표준 (완전 고정)**: **`/zz02start`** (번호형) · **`/zzstart`** (영문형) · **`/zz시작`** (한글형)  
> **단독 책임**: (0) Antigravity IDE 오른쪽 Agent 패널 접힘 영구 유지 + (1) `/usage` → (2) `/model` → (3) `/resume` 순차 표시 및 선택 진입  
> **자립 실행 엔진**: `./scripts/zzstart_cli.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개 · `agy` 공식 CLI 직결)*

---

## 1. 사용 방식 2가지 (터미널 직통 vs 대화 중 호출)

### ① 터미널에서 바로 시작할 때 (가장 추천 — 진짜 대화형 순차 진입!)
Antigravity IDE 하단 터미널에서 `agy` 대신 **`zzstart`** (또는 `zz02start`)를 입력하면 아래 순서가 자동으로 차례차례 나타납니다:
1. **STEP 0**: 오른쪽 Agent 패널 접힘 영구 유지 설정 자동 확인 (`workbench.secondarySideBar.defaultVisibility: "hidden"`)
2. **STEP 1 (`/usage`)**: 실시간 Gemini / Claude / GPT 잔여 쿼터 표시
3. **STEP 2 (`/model`)**: 사용 가능 모델 번호 목록 표시 → 숫자 선택 (Enter = 기본 유지)
4. **STEP 3 (`/resume`)**: 최근 대화 TOP 10 최신순 표시 → 숫자 선택 (0/Enter = 새 대화)
5. **STEP 4**: 선택한 모델·대화로 **`agy --model <선택> --resume <ID>`** 즉시 진입!

```powershell
python "<본_스킬폴더>\scripts\zzstart_cli.py"
```

### ② 이미 열린 `agy` 채팅창 안에서 `/zz02start` 또는 `/zzstart`를 호출했을 때
즉시 비대화형 순차 브리핑(`--in-session`)을 실행하여 오른쪽 패널 접힘 유지 상태 + STEP 1(`/usage`) → STEP 2(`/model`) → STEP 3(`/resume` 최근 대화 TOP 10)을 순서대로 한 화면에 보고한다:
```powershell
python "<본_스킬폴더>\scripts\zzstart_cli.py" --in-session
```

---

## 2. 오른쪽 Agent 패널 접힘 유지 원리
- Antigravity IDE(VS Code 기반) 사용자 설정 `%APPDATA%\Antigravity IDE\User\settings.json`에 `"workbench.secondarySideBar.defaultVisibility": "hidden"`을 자동 고정하여 새 창이 열릴 때마다 오른쪽 Agent 화면이 접힌 상태를 영구 유지한다.
- *(이미 열려 있는 창에서 오른쪽 패널이 펼쳐져 있다면 단축키 **`Ctrl + Alt + B`** 1회로 즉시 접힌다.)*
- **한글 뭉침 자동 방어 (`/zz17wthangeul` 내장)**: `STEP 0.5`에서 `zz17wthangeul/scripts/zzwthangeul_engine.py apply --quiet`를 자동 실행해 시동과 동시에 IDE·Windows Terminal 한글 깨짐·자모분리를 예방한다.

---

## 3. [절대 헌법] `conversation/` 100% 토씨 무손실 원문 기록 원칙 (시동 시 상시 고정)
> **세션 시작과 동시에 고정되는 절대 규칙**: 작업 폴더의 `conversation/`은 요약본 저장소가 아니라 **"전체 대화와 작업과정을 토씨 하나도 빠뜨리지 않고 100% 완벽하게 보존"**하는 원문 블랙박스이다.
1. **요약·생략·임의 편집 `0%` 엄금**: 본부장님이 `conversation/` 저장을 지시하면 절대 요약문을 작성하지 않는다.
2. **`transcript_full.jsonl` 전수 추출 의무**: 모든 사용자 발화(`USER_INPUT`) · 모든 어시스턴트 응답(`PLANNER_RESPONSE`) · 모든 도구 호출(`tool_calls`) · 모든 실행 결과(`GENERIC`·`SYSTEM_MESSAGE`)를 토씨 100% 원문 그대로 타임라인 순 저장한다 *(내부 `thinking` 제외)*.
3. **표준 실행 연동**: `/zz08diet` (`= /zzdiet` · `/zz다이어트`) 호출 시 본 원칙을 자동 적용하며, 기존 `conversation/[001]~[999]` 파일 덮어쓰기 `0건`을 절대 준수한다.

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
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz02start" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz02start`** (번호형) · **`/zzstart`** (영문형) · **`/zz시작`** (한글형) · **`/zz시작_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz시작_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
