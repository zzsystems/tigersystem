---
name: zzstart
description: "/zz02start 단축 동일 명령(/zzstart). 오른쪽 Agent 패널 접힘 유지 + /usage -> /model -> /resume 순차 실행을 제공한다."
---

# /zzstart (Alias → /zz02start)

본 명령은 공식 모듈 **`/zz02start`**와 100% 동일하게 작동하는 단축 명령이다.
호출 즉시 인접 `zz02start/scripts/zzstart_cli.py --in-session`을 실행하여:
1. Antigravity IDE 오른쪽 Agent 패널 접힘 영구 유지 설정(`workbench.secondarySideBar.defaultVisibility: "hidden"`)을 점검·적용하고,
2. **STEP 1 (`/usage`) → STEP 2 (`/model`) → STEP 3 (`/resume` 최근 대화 TOP 10)**을 순서대로 브리핑한다.
*(터미널에서 대화형으로 번호 선택 후 `agy`까지 바로 진입하려면 터미널에 `zzstart` 입력)*
