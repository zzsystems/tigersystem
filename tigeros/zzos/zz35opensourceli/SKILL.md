---
name: zz35opensourceli
description: "ZZ-OS [35] 공식 ZZ-OPENSOURCE 오픈소스 기술 일람 조회 엔진(/zz35opensourceli · /zzopensourceli · /zz오픈소스목록 · /zz오픈소스목록_적용기법). /zz19opensource(/zzopensource)에 등록된 전 분야 SOTA 오픈소스 기술 목록·절감 효과·대체 유료 API를 단일 원천에서 실시간 리스트업한다. [4조1셋트: /zz35opensourceli · /zzopensourceli · /zz오픈소스목록 · /zz오픈소스목록_적용기법]"
---

# /zz35opensourceli (= /zzopensourceli · /zz오픈소스목록 · /zz오픈소스목록_적용기법) — `/zzopensource` 오픈소스 기술 일람 엔진 (`v2.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz35opensourceli`**
> - **영문형**: **`/zzopensourceli`** *(통용: `/zzopensourcelist`)*
> - **한글형**: **`/zz오픈소스목록`**
> - **적용기법·법적근거형**: **`/zz오픈소스목록_적용기법`**
> - **연동 원천**: `C:\Users\note\tigersystem\tigeros\zzos\zz19opensource\scripts\zzopensource_engine.py`
> - **자립 실행 엔진**: `./scripts/zzopensourceli_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜

```powershell
# 1) /zzopensource 등록 전체 오픈소스 기술 일람 출력 (기본 실행)
python "C:\Users\note\tigersystem\tigeros\zzos\zz35opensourceli\scripts\zzopensourceli_engine.py"

# 2) 특정 분야 번호 상세 조회 (예: 11번 나노바나나3)
python "C:\Users\note\tigersystem\tigeros\zzos\zz35opensourceli\scripts\zzopensourceli_engine.py" --domain 11

# 3) 키워드 필터 검색
python "C:\Users\note\tigersystem\tigeros\zzos\zz35opensourceli\scripts\zzopensourceli_engine.py" --filter "flux"
```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz35opensourceli`** (번호형) · **`/zzopensourceli`** (영문형) · **`/zz오픈소스목록`** (한글형) · **`/zz오픈소스목록_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz오픈소스목록_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
