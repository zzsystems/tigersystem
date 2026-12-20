# 📖 `/zzwiki.02.start` — ZZ-OS `[02]` `/zz02start` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.01.basecamp`](../zzwiki.01.basecamp/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.03.twinteam`](../zzwiki.03.twinteam/README.md)  
> [원본 SKILL.md](../../zz02start/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz02start/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.02.start`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [02] 공식 CLI 순차 시동 엔진(/zz02start · /zzstart · /zz시작). Antigravity IDE 오른쪽 Agent 패널 접힘 영구 유지(workbench.secondarySideBar.defaultVisibility=hidden) + /usage(쿼터 확인) -> /model(모델 선택) -> /resume(최근 대화 이어하기) 순차 실행을 제공한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz02start`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzstart`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz시작`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz시작_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzstart <원하는 작업 내용>` 또는 `/zz시작 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzstart + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz02start\scripts\zzstart_cli.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz02start" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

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

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (json·pathlib·subprocess)` | **PSF License (Permissive)** | IDE 설정 JSON 안전 패치 및 /usage→/model→/resume 순차 시동 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz시작_적용기법` (APPLIED_TECH_SBOM.md)](../../zz02start/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 02 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [02] `/zz02start` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 02 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-02-001"
> ```
