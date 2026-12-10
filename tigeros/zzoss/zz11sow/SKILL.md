---
name: zz11sow
description: "ZZ-OS [11] 공식 과업지시서(Statement of Work) 발행·기준선 고정 엔진(/zz11sow · /zzsow · /zz과업지시서 · 통용 /zz과업지시). 작업 착수 전 목표·범위·제외사항·필수 산출물(D01..DK)·정량 완료기준(C01..CM)을 prompt/[001]~[999]_sow_*.md로 구조화 저장하고, 짝꿍 /zz12dod(/zzdod·/zz완료체크)와 1:1 자동 연동한다."
---

# /zz11sow (= /zzsow · /zz과업지시서) — Statement of Work 과업지시서 발행 엔진 (`v1.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz11sow`**
> - **영문형**: **`/zzsow`** *(Statement of Work)*
> - **한글형**: **`/zz과업지시서`** *(통용 키워드: `/zz과업지시`)*
> - **짝꿍 완료검증**: **`/zz12dod`** (`= /zzdod` · `/zz완료체크`)
>
> **단독 책임**: 작업 시작 전 본부장님의 과업을 **목표 · 포함/제외 범위 · 필수 산출물(`D01..DK`) · 정량 완료 기준(`C01..CM`) · 제약 조건**으로 명확히 문서화하여 `prompt/[NNN]_sow_<제목>.md`에 고정하고, 완료 시 `/zz12dod`가 1:1로 자동 채점할 수 있는 기준선을 수립한다.  
> **자립 실행 엔진**: `./scripts/zzsow_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜

```powershell
# 1) 신규 과업지시서(SOW) 발행 -> prompt/[NNN]_sow_<제목>.md (덮어쓰기 0%)
python "<본_스킬폴더>\scripts\zzsow_engine.py" create `
  --dir "<현재_작업폴더>" `
  --title "<과업 제목>" `
  --goal "<핵심 목표>" `
  --deliverables "산출물1|산출물2" `
  --criteria "합격기준1|합격기준2|합격기준3" `
  --stage 3

# 2) 현재 활성 과업지시서(SOW) 기준선 확인
python "<본_스킬폴더>\scripts\zzsow_engine.py" show --dir "<현재_작업폴더>"

# 3) 과업지시서 발행 이력 목록 조회
python "<본_스킬폴더>\scripts\zzsow_engine.py" list --dir "<현재_작업폴더>"
```

---

## 2. `/zz11sow` ↔ `/zz12dod` 1:1 계약-검증 사이클
1. **착수 (`/zz11sow`)**: 과업 목표·산출물(`D01..DK`)·완료 기준(`C01..CM`)을 `prompt/[NNN]_sow_*.md`에 확정 *(내부 `SOW_JSON` 내장 → 외부 DB 의존 0건)*
2. **수행**: 확정된 SOW 범위를 벗어나지 않고 작업 수행 (필요 시 `/zz03twinteam` · `/zz05swarm` · `/zz06cmd` 활용)
3. **검증 (`/zz12dod`)**: 본 SOW의 `C01..CM`을 1:1 자동 로드하여 실측 증거 대조 후 `result/[NNN]_dod_*_완료성적서.md` 발행 → 본부장님 최종 재가
