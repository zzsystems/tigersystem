---
name: zz33osli
description: "ZZ-OS [33] 공식 등록 모듈 일람 조회·4조1셋트 감사 엔진(/zz33osli · /zzosli · /zzos목록 · /zzos목록_적용기법). C:\\Users\\note\\tigersystem\\tigeros\\zzos에 등록된 모든 ZZ-OS 스킬의 번호(#==/zzNN 일치 검증)·4조1셋트·SBOM 완비 여부를 즉시 리스트업한다. [4조1셋트: /zz33osli · /zzosli · /zzos목록 · /zzos목록_적용기법]"
---

# /zz33osli (= /zzosli · /zzos목록 · /zzos목록_적용기법) — `/zzos` 등록 스킬 전체 리스트업 & 감사 엔진 (`v2.1`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz33osli`**
> - **영문형**: **`/zzosli`** *(통용: `/zzoslist`)*
> - **한글형**: **`/zzos목록`**
> - **적용기법·법적근거형**: **`/zzos목록_적용기법`**
> - **자립 실행 엔진**: `./scripts/zzosli_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜

```powershell
# 1) /zzos 등록 활성 스킬 4조 1셋트 일람 및 #==/zzNN 무결성 검증
python "C:\Users\note\tigersystem\tigeros\zzos\zz33osli\scripts\zzosli_engine.py"

# 2) 미등록(래퍼/보관) 폴더까지 전체 조회
python "C:\Users\note\tigersystem\tigeros\zzos\zz33osli\scripts\zzosli_engine.py" --all

# 3) 키워드 필터 검색
python "C:\Users\note\tigersystem\tigeros\zzos\zz33osli\scripts\zzosli_engine.py" --filter "오픈소스"
```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz33osli`** (번호형) · **`/zzosli`** (영문형) · **`/zzos목록`** (한글형) · **`/zzos목록_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zzos목록_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
