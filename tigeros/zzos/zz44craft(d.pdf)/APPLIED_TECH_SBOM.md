# /zz장인정신(d.pdf)_적용기법 — 적용기법 · 오픈소스 법적 근거 & Clean-Room SBOM

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz44craft(d.pdf)`**
> 2. **영문형**: **`/zzcraft(d.pdf)`**
> 3. **한글형**: **`/zz장인정신(d.pdf)`**
> 4. **적용기법·법적근거형**: **`/zz장인정신(d.pdf)_적용기법`**
>
> **모듈 요약**: ZZ-OS [44] 공식 전통 장인 방식 최고급 동적 PDF(Dynamic Interactive PDF) 마스터 엔진(`/zz44craft(d.pdf)` · `/zzcraft(d.pdf)` · `/zz장인정신(d.pdf)` · `/zz장인정신(d.pdf)_적용기법`). 모든 목차·본문·도면·부록·외부 허브를 클릭 버튼(`/GoTo`·`/URI`)·AcroForm 위젯·다중 계층 북마크(`/Outlines`)로 연결하는 인터랙티브 PDF를 7단계 결정론 파이프라인과 `/zzsota` + `/zzopensource` 최정상 `$0` Permissive 오픈소스 풀스택으로 구축하여 불법복제 시비 `0%` Clean-Room을 달성한다.

---

## 1. 채택 오픈소스 & 표준 기술 명세서 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·pathlib·re)` | **PSF License (Permissive)** | 동적 PDF 설계·`NAV_GRAPH.json` 생성 · PDF `/Link`/`/GoTo`/`/URI`/`/AcroForm`/`/Widget`/`/Outlines` 정량 QA 실측 |
| `ReportLab` | **BSD-3** | 초고밀도 클릭 버튼(`linkRect`/`linkURL`), 다중 계층 북마크(`bookmarkPage`), AcroForm 체크박스·입력란·서명 위젯 생성 |
| `Typst` | **Apache-2.0** | `ISO PDF/A-2a + PDF/UA-1` 전자태그 호환 내부 `<label>` 점프 동적 마스터북 컴파일 |
| `pypdf · pikepdf · qpdf (CLI 격리)` | **BSD-3 / MPL-2.0 / Apache-2.0** | PDF 어노테이션·링크·북마크 후가공 및 무손실 구조 최적화 |
| `Matplotlib · Pillow · CairoSVG · Noto Sans KR / Pretendard` | **PSF / MIT / SIL OFL 1.1** | 300-DPI 도면·UI 버튼 그래픽 및 한글 `0-Tofu` 오픈 폰트 임베딩 |

---

## 2. Clean-Room 독자 구현 & 불법복제·도용 방지 근거
- **독자 구현 입증**: 타사 상용 PDF 편집기·유료 인터랙티브 전자책 SaaS의 소스코드·독점 위젯 템플릿·유료 폰트·상표를 단 `0%`도 복제하지 않고, 국제 공개 표준(`ISO 32000 PDF 1.7/2.0`·`ISO 19005 PDF/A`·`ISO 14289 PDF/UA`)과 Permissive 최정상 오픈소스 위에 독자 7단계 결정론 동적 PDF 파이프라인과 정량 링크/위젯 QA 하네스를 구축.
- **4대 법적 방어 체크리스트**:
  - [x] **Permissive 라이선스 준수**: 상업·교육·재배포가 허용된 `PSF` / `BSD-3` / `Apache-2.0` / `MIT` / `OFL` / `ISO 32000 표준` 중심 구성
  - [x] **타사 독점 자산 차용 0%**: 타사 상용 제품의 소스코드·유료 템플릿·상표·UI 에셋 복제 **0건**
  - [x] **GPL 강제 전파 오염 0%**: 핵심 본체 코드에 강제 전파형(Copyleft) 코드 미혼입 *(필요 시 외부 CLI 프로세스 호출로 완전 격리)*
  - [x] **투명한 출처·라이선스 고지**: 본 `APPLIED_TECH_SBOM.md` 및 `/zz장인정신(d.pdf)_적용기법` 호출로 언제든 오픈소스 근거 즉시 증명 가능

---

## 3. /zzsota & /zzopensource 이중 법적 방어막 · 동등 이상 품질 보증
- **연동 방어 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`)
- **저작권·불법복제 논란 원천 차단 5대 법적 소명**:
  1. **아이디어-표현 이분법(Idea-Expression Dichotomy) 준수**: 타사 제품의 기능적 개념·공개 표준만 참고하고 구현 코드·UI·상표·문구·에셋은 `0%` 복제 없이 독자 창작.
  2. **Permissive 오픈소스 단일 원천**: `MIT` · `Apache-2.0` · `BSD-2/3` · `PSF` · `ISC` · `OFL` · `W3C/ISO` 등 상업적 이용·수정·재배포가 법적으로 보장된 기술 스택만 채택.
  3. **Copyleft(`GPL`/`AGPL`) 및 비상업(`NC`) 오염 `0%`**: 핵심 본체에 전파형·비상업 코드 미혼입 *(필요 시 외부 CLI 프로세스로 엄격 격리)*.
  4. **동등·초월 SOTA 성능 기준선 (`≥100% Parity`)**: 오픈소스 기반이면서도 타협 없는 Tier-1 SOTA 엔진·정량 자동 검증 하네스·오프라인 자립 실행으로 상용 도구 대비 동등 이상 품질 유지.
  5. **상시 실측 감사 가능**: `/zz장인정신(d.pdf)_적용기법` 조회 및 아래 명령으로 Clean-Room + `$0` 유료 락인 무결성을 언제든 재검증 가능:
     ```powershell
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz44craft(d.pdf)" --with-opensource
     ```
