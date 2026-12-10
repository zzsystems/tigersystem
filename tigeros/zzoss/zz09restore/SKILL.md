---
name: zz09restore
description: "ZZ-OS [09] 공식 대화·화면 100% 복원 엔진(/zz09restore · /zzrestore · /zz복원). /zz08diet(/zzdiet·/zz다이어트)로 줄여놓은 화면이 불편할 때 원래 대화창(`/resume <원본ID>`) 100% 복귀, 검색형 전체 채팅 HTML 열기(--open), 또는 터미널 원문 전체·구간 출력(--print/--tail)을 즉시 실행한다."
---

# /zz09restore (= /zzrestore · /zz복원) — `/zz08diet` 대화·화면 100% 복원 엔진 (`v2.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz09restore`**
> - **영문형**: **`/zzrestore`**
> - **한글형**: **`/zz복원`**
> - **짝꿍 경량화 명령**: **`/zz08diet`** (`= /zzdiet` · `/zz다이어트`)
>
> **단독 책임**: `/zz08diet`로 줄여둔 화면에서 작업하다가 이전 전체 맥락이 필요하거나 불편할 때, **원래 화면 그대로(`/resume <원본ID>`)** 또는 **검색형 채팅 뷰어(`--open`) / 터미널 원문(`--print`)**으로 100% 무손실 복원한다.  
> **자립 실행 엔진**: `./scripts/zzrestore_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜 (3중 복원 모드)

### ① 기본 호출 (`/zz09restore` · `/zzrestore` · `/zz복원`) — 원래 화면 복귀 경로 & 브라우저 뷰어 안내
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --dir "<현재_작업폴더>"
```
- 저장된 원본 대화 ID로 **원래 화면 그대로 돌아가는 `/resume <원본_대화_ID>` 명령**과 `conversation/[NNN]_diet_FULL_*.md` / `.html` 클릭 링크를 즉시 제공한다.

### ② 브라우저 채팅형 전체 모두보기 (`/zz09restore 열기` 또는 `--open`)
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --open
```
- 최상단 1번 턴부터 끝까지 키워드 검색이 가능한 다크 채팅 HTML 뷰어를 기본 브라우저로 즉시 연다.

### ③ 현재 터미널에 원문 직접 출력 (`/zz09restore 터미널` 또는 `--print` / `--tail 100`)
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --print
```

### ④ 저장된 과거 백업 목록 조회 (`/zz09restore 목록` 또는 `--list`)
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --list
```
*(특정 과거 시점 복원 시 `--index <번호>` 지정)*
