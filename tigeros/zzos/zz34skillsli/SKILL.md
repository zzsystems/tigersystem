---
name: zz34skillsli
description: "ZZ-OS [34] 공식 ZZ-SKILLS 영구 스킬 금고 일람 조회 엔진(/zz34skillsli · /zzskillsli · /zz스킬목록 · /zz스킬목록_적용기법). C:\\Users\\note\\tigersystem\\tigeros\\zzskills에 등록된 모든 영구 스킬([0001]~[9999])의 번호·슬래시 명령어·핵심 기능을 즉시 리스트업한다. [4조1셋트: /zz34skillsli · /zzskillsli · /zz스킬목록 · /zz스킬목록_적용기법]"
---

# /zz34skillsli (= /zzskillsli · /zz스킬목록 · /zz스킬목록_적용기법) — `/zzskills` 영구 스킬 금고 전체 리스트업 엔진 (`v2.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz34skillsli`**
> - **영문형**: **`/zzskillsli`** *(통용: `/zzskillslist`)*
> - **한글형**: **`/zz스킬목록`**
> - **적용기법·법적근거형**: **`/zz스킬목록_적용기법`**
> - **자립 실행 엔진**: `./scripts/zzskillsli_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜

```powershell
# 1) /zzskills 등록 전체 영구 스킬 리스트업 (기본 실행)
python "C:\Users\note\tigersystem\tigeros\zzos\zz34skillsli\scripts\zzskillsli_engine.py"

# 2) 키워드 필터 검색
python "C:\Users\note\tigersystem\tigeros\zzos\zz34skillsli\scripts\zzskillsli_engine.py" --filter "로봇"
```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz34skillsli`** (번호형) · **`/zzskillsli`** (영문형) · **`/zz스킬목록`** (한글형) · **`/zz스킬목록_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz스킬목록_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
