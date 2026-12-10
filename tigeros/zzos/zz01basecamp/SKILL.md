---
name: zz01basecamp
description: "ZZ-OS [01] 공식 베이스캠프 구축 엔진(/zz01basecamp · /zzbasecamp · /zz베이스 · /zz베이스캠프). 빈 최상위 폴더에 패턴(예: mvp00~19, BS00~99, 단일)을 입력받아 다중 서브폴더 + 각 4대 폴더(conversation, prompt, result, upload) + [001]~[999] 누락·중첩·덮어쓰기 0% 채번 관리를 0.1초 만에 자동 구축한다."
---

# /zz01basecamp (= /zzbasecamp · /zz베이스 · /zz베이스캠프) — 패턴 기반 4대 폴더 일괄 구축 & `[001]~[999]` 무결성 채번 엔진 (`v1.3`)

> **공식 3벌식 호출 표준 (완전 고정)**: **`/zz01basecamp`** (번호형) · **`/zzbasecamp`** (영문형) · **`/zz베이스`** (한글형, 통용: `/zz베이스캠프`)  
> **단독 책임**: (1) 최상위 빈 폴더 안에 지정 형식(`BS00~99`, `NAMWON00~19`, `단일`)대로 다중 서브폴더 + 각 내부 **4대 폴더(`conversation`, `prompt`, `result`, `upload`)** 일괄 생성 + (2) 4대 폴더 전체의 **`[001]~[999]` 순차 채번(누락 0 · 중첩 0 · 덮어쓰기 0)** 강제 관리 및 감사  
> **자립 실행 엔진**: `./scripts/zzbasecamp_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜 (폴더 형식 확인 → 0.1초 완결)
1. **폴더 형식이 아직 주어지지 않은 경우** (예: 빈 최상위 폴더 접속 후 `/zz01basecamp` 또는 `/zzbasecamp`만 입력):
   - 먼저 간결하게 **폴더 형식**을 요청한다:
     > *"현재 최상위 폴더 안에 생성할 서브폴더 형식을 알려주세요! (예: `BS00~99` 100개, `NAMWON00~19` 20개, `EP001~030`, 또는 현재 폴더 1곳만 세팅 시 `단일`)"*
2. **폴더 형식이 입력되면 즉시 실행** (`--pattern` 지원 — 모든 서브폴더 4대 폴더 일괄 생성):
   ```powershell
   # 범위 패턴 일괄 구축 (예: BS00~99 -> BS00..BS99 100개 각각에 4대 폴더 생성)
   python "<본_스킬폴더>\scripts\zzbasecamp_engine.py" init --dir "<대상폴더>" --pattern "BS00~99"

   # 예: NAMWON00~19 -> NAMWON00..NAMWON19 20개 각각에 4대 폴더 생성
   python "<본_스킬폴더>\scripts\zzbasecamp_engine.py" init --dir "<대상폴더>" --pattern "NAMWON00~19"

   # 단일 폴더 1곳만 세팅
   python "<본_스킬폴더>\scripts\zzbasecamp_engine.py" init --dir "<대상폴더>"
   ```
3. **구축 직후 자동 감사 (`audit --recursive`)**로 0-Error 완료 보고:
   ```powershell
   python "<본_스킬폴더>\scripts\zzbasecamp_engine.py" audit --dir "<대상폴더>" --recursive
   ```

---

## 2. 4대 표준 베이스캠프 폴더 & `[001]~[999]` 절대 채번 원칙
| 폴더 | 역할 | 불변 채번 원칙 |
| :--- | :--- | :--- |
| **`conversation/`** | 지휘 대화 및 주요 의사결정 로그 | `[001]~[999]` 생성순 (누락·중첩·덮어쓰기 0%) |
| **`prompt/`** | 초기 아이디어(`[0]_IDEA`) 및 원본 지시 프롬프트 | `[001]~[999]` 생성순 (누락·중첩·덮어쓰기 0%) |
| **`result/`** | 완성 산출물·보고서·코드·시뮬레이터 | `[001]~[999]` 생성순 (누락·중첩·덮어쓰기 0%) |
| **`upload/`** | 외부 원본 소스·참고 파일·캡처 이미지 투입구 | `[001]~[999]` 생성순 (누락·중첩·덮어쓰기 0%) |

- 새 파일 기록 전 반드시 `zzbasecamp_engine.py next <폴더경로> --filename "<파일명>"`으로 다음 순차 번호(`[NNN]`)를 산출해 누락·중첩·덮어쓰기를 원천 차단한다.
- **한글 뭉침 자동 방어 (`/zz17wthangeul` 내장)**: `init` 실행 시 인접 `zz17wthangeul/scripts/zzwthangeul_engine.py apply --quiet`를 자동 실행하여 Antigravity IDE 및 Windows Terminal 한글 뭉침 방지 설정을 함께 보장한다.
