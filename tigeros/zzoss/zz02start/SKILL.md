---
name: zz02start
description: "ZZ-OS [02] 공식 CLI 순차 시동 엔진(/zz02start · /zzstart · /zz시작). Antigravity IDE 오른쪽 Agent 패널 접힘 영구 유지(workbench.secondarySideBar.defaultVisibility=hidden) + /usage(쿼터 확인) -> /model(모델 선택) -> /resume(최근 대화 이어하기) 순차 실행을 제공한다."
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
