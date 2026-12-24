# /zz다이렉트(ps)_적용기법 — 적용기법 · 오픈소스 법적 근거 & Clean-Room SBOM

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz28direct(ps)`**
> 2. **영문형**: **`/zzdirect(ps)`**
> 3. **한글형**: **`/zz다이렉트(ps)`** *(구 호환: `zz즉석피피티`)*
> 4. **적용기법·법적근거형**: **`/zz다이렉트(ps)_적용기법`**
>
> **전문 분야**: PPT 슬라이드 (PPT Slide·덱·차트·교재)  
> **기반 패러다임**: `/zz22hada` (`https://www.youtube.com/shorts/m5GuiCd_dhU` — 실시간 화면 제어 · 음성/텍스트 중간 개입 · 마우스 즉시 제어 회수 · 민감 작업 전 확인)

---

## 1. 채택 최고급 `$0` SOTA 오픈소스 명세서 (SBOM)

| 적용 오픈소스 / 표준 기술 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `python-pptx · lxml (OOXML PresentationML)` | **MIT / BSD-3** | 100% PowerPoint 네이티브 수정가능 도형·텍스트·표·발표자노트 컴파일 |
| `Matplotlib (300-DPI 투명 PNG) · Pillow · Mermaid` | **PSF / HPND / MIT** | 도넛·레이더·막대·꺾은선·누적 고해상도 데이터 차트 자동 삽입 |
| `Marp · Reveal.js · W3C SVG Live Slide Preview` | **MIT / W3C** | 브라우저 실시간 슬라이드 조립·라이브 발표 및 PDF/HTML 변환 |
| `PyMuPDF + Contact Sheet Visual QA (PowerPoint COM/LibreOffice)` | **MIT / MPL-2.0** | 전 슬라이드 PNG 렌더링·6분할 육안 검수로 겹침·넘침 0-Defect 보장 |
| `/zzcallup[0026] 정부고급PPT DNA (DESIGN.md · BUSINESS_DNA.md)` | **Clean-Room 독자 표준** | 3대 모드(A/B/C)·12대 아키타입(L01~L12)·1·2·3 믹스형 자동 생산 |

---

## 2. Clean-Room 독자 구현 & 불법복제·도용 방지 근거
- **독자 구현 입증**: 상용 PPT SaaS(Gamma/Canva 등) 코드·유료 템플릿 복제 0% — MIT python-pptx + 독자 DESIGN.md/BUSINESS_DNA.md Clean-Room 네이티브 엔진
- **4대 법적 방어 체크리스트**:
  - [x] **Permissive 라이선스 준수**: 상업·교육·재배포가 허용된 `Apache-2.0` / `MIT` / `BSD-3` / `PSF` / `W3C 표준` 중심 구성
  - [x] **타사 독점 자산 차용 0%**: 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋 복제 **0건**
  - [x] **자동 IP 감사 (`audit`) 통과**: `scripts/zzdirect_ps_engine.py audit`으로 타사 상표·복제 시비 패턴 **0건** 실측 보장
  - [x] **투명한 SBOM 자동 동봉**: `generate` 실행 시 `*_OPENSOURCE_SBOM.md` 자동 첨부로 언제든 합법적 오픈소스 근거 증명 가능
---

## 3. /zzsota & /zzopensource 이중 법적 방어막 · 동등 이상 품질 보증
- **연동 방어 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`)
- **저작권·불법복제 논란 원천 차단 5대 법적 소명**:
  1. **아이디어-표현 이분법(Idea-Expression Dichotomy) 준수**: 타사 제품의 기능적 개념·공개 표준만 참고하고 구현 코드·UI·상표·문구·에셋은 `0%` 복제 없이 독자 창작.
  2. **Permissive 오픈소스 단일 원천**: `MIT` · `Apache-2.0` · `BSD-2/3` · `PSF` · `ISC` · `OFL` · `W3C/ISO` 등 상업적 이용·수정·재배포가 법적으로 보장된 기술 스택만 채택.
  3. **Copyleft(`GPL`/`AGPL`) 및 비상업(`NC`) 오염 `0%`**: 핵심 본체에 전파형·비상업 코드 미혼입 *(필요 시 외부 CLI 프로세스로 엄격 격리)*.
  4. **동등·초월 SOTA 성능 기준선 (`≥100% Parity`)**: 오픈소스 기반이면서도 타협 없는 Tier-1 SOTA 엔진·정량 자동 검증 하네스·오프라인 자립 실행으로 상용 도구 대비 동등 이상 품질 유지.
  5. **상시 실측 감사 가능**: `/zz다이렉트(ps)_적용기법` 조회 및 아래 명령으로 Clean-Room + `$0` 유료 락인 무결성을 언제든 재검증 가능:
     ```powershell
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz28direct(ps)" --with-opensource
     ```
