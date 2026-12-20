# /zz베이스캠프_적용기법 — 적용기법 · 오픈소스 법적 근거 & Clean-Room SBOM

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz01basecamp`**
> 2. **영문형**: **`/zzbasecamp`**
> 3. **한글형**: **`/zz베이스캠프`**
> 4. **적용기법·법적근거형**: **`/zz베이스캠프_적용기법`**
>
> **모듈 요약**: ZZ-OS [01] 공식 베이스캠프 구축 엔진(/zz01basecamp · /zzbasecamp · /zz베이스 · /zz베이스캠프). 빈 최상위 폴더에 패턴(예: mvp00~19, BS00~99, 단일)을 입력받아 다중 서브폴더 + 각 4대 폴더(c

---

## 1. 채택 오픈소스 & 표준 기술 명세서 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (pathlib·re·json·argparse·subprocess)` | **PSF License (Permissive)** | 다중 서브폴더·5대 황금 인프라(`conversation·prompt·zzcopy·result·upload`)·`[001]~[999]` 무중첩 채번 감사·`/zz19opensource` & `/zz17wthangeul` 자동 연계 |

---

## 2. Clean-Room 독자 구현 & 불법복제·도용 방지 근거
- **독자 구현 입증**: 외부 상용 코드 의존 0% — TigerSYSTEM 독자 폴더 아키텍처 및 무결성 채번 감사 알고리즘
- **4대 법적 방어 체크리스트**:
  - [x] **Permissive 라이선스 준수**: 상업·교육·재배포가 허용된 `PSF` / `MIT` / `Apache-2.0` / `BSD-3` / `OFL` / `W3C 표준` 중심 구성
  - [x] **타사 독점 자산 차용 0%**: 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋 복제 **0건**
  - [x] **GPL 강제 전파 오염 0%**: 핵심 본체 코드에 강제 전파형(Copyleft) 코드 미혼입 *(CLI 외부 프로세스 호출 분리)*
  - [x] **투명한 출처·라이선스 고지**: 본 `APPLIED_TECH_SBOM.md` 및 `/zz베이스캠프_적용기법` 호출로 언제든 오픈소스 근거 즉시 증명 가능
---

## 3. /zzsota & /zzopensource 이중 법적 방어막 · 동등 이상 품질 보증
- **연동 방어 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`)
- **저작권·불법복제 논란 원천 차단 5대 법적 소명**:
  1. **아이디어-표현 이분법(Idea-Expression Dichotomy) 준수**: 타사 제품의 기능적 개념·공개 표준만 참고하고 구현 코드·UI·상표·문구·에셋은 `0%` 복제 없이 독자 창작.
  2. **Permissive 오픈소스 단일 원천**: `MIT` · `Apache-2.0` · `BSD-2/3` · `PSF` · `ISC` · `OFL` · `W3C/ISO` 등 상업적 이용·수정·재배포가 법적으로 보장된 기술 스택만 채택.
  3. **Copyleft(`GPL`/`AGPL`) 및 비상업(`NC`) 오염 `0%`**: 핵심 본체에 전파형·비상업 코드 미혼입 *(필요 시 외부 CLI 프로세스로 엄격 격리)*.
  4. **동등·초월 SOTA 성능 기준선 (`≥100% Parity`)**: 오픈소스 기반이면서도 타협 없는 Tier-1 SOTA 엔진·정량 자동 검증 하네스·오프라인 자립 실행으로 상용 도구 대비 동등 이상 품질 유지.
  5. **상시 실측 감사 가능**: `/zz베이스캠프_적용기법` 조회 및 아래 명령으로 Clean-Room + `$0` 유료 락인 무결성을 언제든 재검증 가능:
     ```powershell
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz01basecamp" --with-opensource
     ```
