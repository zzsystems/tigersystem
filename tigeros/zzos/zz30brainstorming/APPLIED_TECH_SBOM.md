# /zz브레인스토밍_적용기법 — 적용기법 · 오픈소스 법적 근거 & Clean-Room SBOM

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz30brainstorming`**
> 2. **영문형**: **`/zzbrainstorming`**
> 3. **한글형**: **`/zz브레인스토밍`**
> 4. **적용기법·법적근거형**: **`/zz브레인스토밍_적용기법`**
>
> **모듈 요약**: ZZ-OS [30] 공식 AI 발산·수렴 브레인스토밍 스튜디오(/zz30brainstorming · /zzbrainstorming · /zz브레인스토밍). 5대 프레임워크(드래그·투표 포스트잇 클러스터 · SCAMPER 7대 혁신 · 드 보노 6 Th

---

## 1. 채택 오픈소스 & 표준 기술 명세서 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `W3C HTML5 / SVG / Drag-and-Drop / Vanilla JS` | **W3C Standard** | 5대 프레임워크(포스트잇·SCAMPER·6 Thinking Hats·Crazy 8s·2×2 매트릭스) |
| `Python 3 표준 라이브러리` | **PSF License (Permissive)** | 회의록 Markdown(.md)·JSON result/ 자동 저장 및 /zzcopy 보드 핀 연동 |

---

## 2. Clean-Room 독자 구현 & 불법복제·도용 방지 근거
- **독자 구현 입증**: 유료 화이트보드 SaaS 코드 복제 0% — 공개 경영 프레임워크 이론 + W3C 표준 독자 오프라인 구현
- **4대 법적 방어 체크리스트**:
  - [x] **Permissive 라이선스 준수**: 상업·교육·재배포가 허용된 `PSF` / `MIT` / `Apache-2.0` / `BSD-3` / `OFL` / `W3C 표준` 중심 구성
  - [x] **타사 독점 자산 차용 0%**: 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋 복제 **0건**
  - [x] **GPL 강제 전파 오염 0%**: 핵심 본체 코드에 강제 전파형(Copyleft) 코드 미혼입 *(CLI 외부 프로세스 호출 분리)*
  - [x] **투명한 출처·라이선스 고지**: 본 `APPLIED_TECH_SBOM.md` 및 `/zz브레인스토밍_적용기법` 호출로 언제든 오픈소스 근거 즉시 증명 가능
---

## 3. /zzsota & /zzopensource 이중 법적 방어막 · 동등 이상 품질 보증
- **연동 방어 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`)
- **저작권·불법복제 논란 원천 차단 5대 법적 소명**:
  1. **아이디어-표현 이분법(Idea-Expression Dichotomy) 준수**: 타사 제품의 기능적 개념·공개 표준만 참고하고 구현 코드·UI·상표·문구·에셋은 `0%` 복제 없이 독자 창작.
  2. **Permissive 오픈소스 단일 원천**: `MIT` · `Apache-2.0` · `BSD-2/3` · `PSF` · `ISC` · `OFL` · `W3C/ISO` 등 상업적 이용·수정·재배포가 법적으로 보장된 기술 스택만 채택.
  3. **Copyleft(`GPL`/`AGPL`) 및 비상업(`NC`) 오염 `0%`**: 핵심 본체에 전파형·비상업 코드 미혼입 *(필요 시 외부 CLI 프로세스로 엄격 격리)*.
  4. **동등·초월 SOTA 성능 기준선 (`≥100% Parity`)**: 오픈소스 기반이면서도 타협 없는 Tier-1 SOTA 엔진·정량 자동 검증 하네스·오프라인 자립 실행으로 상용 도구 대비 동등 이상 품질 유지.
  5. **상시 실측 감사 가능**: `/zz브레인스토밍_적용기법` 조회 및 아래 명령으로 Clean-Room + `$0` 유료 락인 무결성을 언제든 재검증 가능:
     ```powershell
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz30brainstorming" --with-opensource
     ```
