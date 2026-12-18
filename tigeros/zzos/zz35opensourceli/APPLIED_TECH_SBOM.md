# /zz오픈소스목록_적용기법 — 적용기법 · 오픈소스 법적 근거 & Clean-Room SBOM

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz35opensourceli`**
> 2. **영문형**: **`/zzopensourceli`**
> 3. **한글형**: **`/zz오픈소스목록`**
> 4. **적용기법·법적근거형**: **`/zz오픈소스목록_적용기법`**
>
> **모듈 요약**: ZZ-OPENSOURCE 공식 오픈소스 기술 일람 조회 엔진(/zzopensourceli · /zzopensourcelist · /zz오픈소스목록). /zz19opensource(/zzopensource)에 등록된 전 분야 SOTA 오픈소스 기술 목록

---

## 1. 채택 오픈소스 & 표준 기술 명세서 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (importlib·pathlib·argparse)` | **PSF License (Permissive)** | /zz19opensource 단일 원천에서 11대 분야 오픈소스 기술 실시간 조회 |

---

## 2. Clean-Room 독자 구현 & 불법복제·도용 방지 근거
- **독자 구현 입증**: 외부 의존 0% — 단일 원천(Single Source of Truth) 실시간 오픈소스 카탈로그 뷰어
- **4대 법적 방어 체크리스트**:
  - [x] **Permissive 라이선스 준수**: 상업·교육·재배포가 허용된 `PSF` / `MIT` / `Apache-2.0` / `BSD-3` / `OFL` / `W3C 표준` 중심 구성
  - [x] **타사 독점 자산 차용 0%**: 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋 복제 **0건**
  - [x] **GPL 강제 전파 오염 0%**: 핵심 본체 코드에 강제 전파형(Copyleft) 코드 미혼입 *(CLI 외부 프로세스 호출 분리)*
  - [x] **투명한 출처·라이선스 고지**: 본 `APPLIED_TECH_SBOM.md` 및 `/zz오픈소스목록_적용기법` 호출로 언제든 오픈소스 근거 즉시 증명 가능
