---
name: zz08diet
description: "ZZ-OS [08] 공식 터미널 대화 경량화·상세저장 엔진(/zz08diet · /zzdiet · /zz다이어트). 터미널 대화가 길어져 글씨가 깨지거나 버벅일 때 현재 대화 전체를 conversation/[001]~[999]에 100% 상세 저장하고, 작업 리듬이 끊이지 않도록 최근 N단계(기본 5단계=10턴) 맥락을 남겨 화면을 경량화한다. 불편 시 짝꿍 /zz09restore(/zzrestore·/zz복원)로 원래 화면 100% 복원."
---

# /zz08diet (= /zzdiet · /zz다이어트) — 대화 상세 저장 · 리듬 유지 · 화면 경량화 (`v2.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz08diet`**
> - **영문형**: **`/zzdiet`**
> - **한글형**: **`/zz다이어트`**
> - **짝꿍 복원 명령**: **`/zz09restore`** (`= /zzrestore` · `/zz복원`)
>
> **단독 책임**: 터미널 대화가 길어져 글씨가 엉망이 되거나 입력이 버벅일 때, 현재 작업 리듬이 끊이지 않도록 **최근 `N`단계(기본 5단계 = 10턴)**를 남기고 전체 대화를 `conversation/[001]~[999]`에 상세 저장한 뒤 화면을 경량화한다.  
> **자립 실행 엔진**: `./scripts/zzdiet_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜 (100% 비파괴 · 덮어쓰기 0%)

```powershell
# 기본 실행: 최근 5단계(10턴) 리듬 유지 + 현재 폴더 conversation/[NNN] 3종 상세 저장
python "<본_스킬폴더>\scripts\zzdiet_engine.py" --dir "<현재_작업폴더>" --keep-steps 5
```

### 자동 생성되는 3종 파일 (`conversation/` 연속 순차 채번 — `/zz01basecamp` 100% 호환)
1. **`conversation/[NNN]_diet_FULL_<시각>.md`**: 1번 턴~현재까지 전체 대화 100% 상세 원문
2. **`conversation/[NNN+1]_diet_FULL_<시각>.html`**: 키워드 실시간 검색 가능한 다크 채팅 뷰어
3. **`conversation/[NNN+2]_diet_HANDOFF_<시각>.md`**: 작업 리듬 유지용 **최근 N단계 원문 + 원본 대화 ID** 승계 문서

*(원본 `transcript.jsonl` 및 복원 포인터는 `C:\Users\note\.gemini\zzos\diet_vault\latest_diet_state.json`에도 이중 보존되며, Antigravity 시스템 원본 로그는 1바이트도 훼손하지 않는다.)*

---

## 2. 실제 화면 길이 축소 & 복원 안내 (실행 직후 필수 브리핑)
1. **저장 완료 링크 3종**(`FULL.md`, `FULL.html`, `HANDOFF.md`)과 **최근 N단계 핵심 리듬 요약**을 간결하게 브리핑한다.
2. **화면 길이 축소 2가지 방법**을 즉시 제공한다:
   - **① 현재 창 유지 경량화**: 입력창에 **`/compact`** 실행으로 AI 문맥 즉시 압축
   - **② 완전 0줄 새 창 진입 (글씨 깨짐·버벅임 근본 해결)**: 출력된 `agy "핸드오프 파일 읽고 이어 진행..."` 1줄 실행(또는 외부 터미널에서 `zzdiet_engine.py --fresh`) → 스크롤 0줄 초경량 화면 + 최근 N단계 리듬 100% 승계
3. **원래 화면 복원 안내**: 줄어든 화면이 불편하면 언제든 **`/zz09restore`** (`=/zzrestore` · `/zz복원`) 또는 **`/resume <원본_대화_ID>`**로 다이어트 전 원래 화면 그대로 100% 복원 가능함을 안내한다.
4. **한글 뭉침 자동 방어 (`/zz17wthangeul` 내장)**: 다이어트 실행 시 인접 `zz17wthangeul/scripts/zzwthangeul_engine.py apply --quiet`를 자동 호출하여 대화 경량화와 함께 CLI 한글 자모분리·뭉침 방지 설정을 항상 유지한다.
