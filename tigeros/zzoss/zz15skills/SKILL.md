---
name: zz15skills
description: "ZZ-OS [15] 공식 영구 스킬 금고 관제 엔진(/zz15skills · /zzskills · /zz스킬). [14] /zz14assetization으로 저장된 영구 스킬 금고([0001]~[9999] · zzskills/zzskill[NNNN]_<slug>)의 목록 조회·키워드 검색·SHA-256 무결성 감사를 수행하며, 특정 번호 지정 시 [16] /zz16callup(/zzcallup·/zz불러오기)으로 자동 전환 불러오기를 실행한다."
---

# /zz15skills (= /zzskills · /zz스킬) — 영구 스킬 금고 관제 엔진 (`v2.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz15skills`**
> - **영문형**: **`/zzskills`**
> - **한글형**: **`/zz스킬`**
> - **3단 금고 파이프라인**: **`[14]` `/zz14assetization`(등록) ➔ `[15]` `/zz15skills`(저장 금고) ➔ `[16]` `/zz16callup`(불러오기)**
>
> **금고 저장소**: `C:\Users\note\tigersystem\zzassetization_zzrecall\zzskills\zzskill[0001~9999]_<slug>`  
> **자립 브리지 엔진**: `./scripts/zzskills_bridge.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 영구 스킬 금고의 역할
- **`[14]` `/zz14assetization`**으로 봉인된 모든 Antigravity 특화 스킬(`[0001]~[9999]`)이 격리 보관되는 공식 중앙 금고이다.
- 평상시에는 CLI 컨텍스트를 무겁게 차지하지 않도록 격리 상태를 유지하며, 조회·검색·감사 요청 시 즉시 현황을 보여주고 번호(`[NNNN]`)를 지정하면 **`[16]` `/zz16callup` (`=/zzcallup` · `/zz불러오기`)**으로 자동 전환해 작업을 재현한다.

---

## 2. 호출 즉시 실행 프로토콜

| 사용자 호출 예시 | 실행 명령 | 동작 |
| :--- | :--- | :--- |
| `/zz15skills` · `/zzskills` · `/zz스킬` | `python "<본_스킬폴더>\scripts\zzskills_bridge.py" list` | 금고 저장 전체 스킬 `[0001]~[9999]` 일람표 출력 |
| `/zz15skills find:문서` · `/zz스킬 검색 문서` | `python "<본_스킬폴더>\scripts\zzskills_bridge.py" find "문서"` | 키워드 기반 스킬 검색 및 번호(`[NNNN]`) 안내 |
| `/zz15skills audit` · `/zz스킬 감사` | `python "<본_스킬폴더>\scripts\zzskills_bridge.py" audit` | 금고 전 스킬 규격·SHA-256 무결성 100% 감사 |
| `/zz15skills[0024]` · `/zz스킬 0024` | `python "<본_스킬폴더>\scripts\zzskills_bridge.py" 0024` | **`[16]` `/zz16callup[0024]` 불러오기로 자동 전환 실행** |
