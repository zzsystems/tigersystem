---
name: zz12dod
description: "ZZ-OS [12] 공식 완료 기준 실측 체크 & 성적서 발행 엔진(/zz12dod · /zzdod · /zz완료체크 · Definition of Done). 짝꿍 /zz11sow(/zzsow·/zz과업지시서)에 고정된 완료 기준(C01..CM)을 1:1 자동 로드하여 실측 증거와 물리 산출물을 대조 채점하고, 증거 없는 가짜 완료를 0% 차단한 뒤 result/[001]~[999]_dod_*_완료성적서.md를 발행한다."
---

# /zz12dod (= /zzdod · /zz완료체크) — Definition of Done 1:1 완료체크 엔진 (`v1.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz12dod`**
> - **영문형**: **`/zzdod`** *(Definition of Done)*
> - **한글형**: **`/zz완료체크`**
> - **짝꿍 과업지시서**: **`/zz11sow`** (`= /zzsow` · `/zz과업지시서`)
>
> **단독 책임**: `/zz11sow`에서 설정한 과업지시서의 모든 완료 기준(`C01..CM`)과 산출물을 **1:1로 자동 대조·실측 검증**하여, 증거 없는 거짓 완료를 원천 차단하고 **`result/[NNN]_dod_<과업명>_완료성적서.md`**를 발행한다.  
> **자립 실행 엔진**: `./scripts/zzdod_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜

```powershell
# 1) 현재 폴더의 활성 SOW(prompt/*_sow_*.md)에서 1:1 완료체크 기준 자동 로드
python "<본_스킬폴더>\scripts\zzdod_engine.py" template --dir "<현재_작업폴더>"

# 2) 실측 증거 + 물리 파일 검증으로 1:1 채점 및 result/[NNN]_dod_*_완료성적서.md 발행
python "<본_스킬폴더>\scripts\zzdod_engine.py" check `
  --dir "<현재_작업폴더>" `
  --verify-paths "result/[001]_산출물.md" `
  --results "C01=PASS:파일 2,410 bytes 확인|C02=PASS:pytest 12/12 통과|C03=PASS:audit 0-Duplicate" `
  --save
```

---

## 2. Zero Fake Pass Guard (가짜 완료 0% 차단 원칙)
1. **기본값 미검증(`PENDING`)**: 실측 결과에 포함되지 않은 SOW 항목은 자동으로 불합격 처리한다.
2. **빈 증거 자동 반려**: `PASS:`처럼 실측 증거가 비어 있으면 엔진이 자동으로 **`FAIL (증거 미제출 — 가짜 완료 차단)`**으로 강등한다.
3. **물리 파일 실측**: `--verify-paths`에 지정된 파일이 없거나 `0 bytes`이면 즉시 `FAIL` 판정한다.
4. **최종 선포권 보존**: DoD 100% `PASS` 성적서 발행 후에도 최종 **"개발완료" 선포는 오직 본부장님**께 상신한다.
