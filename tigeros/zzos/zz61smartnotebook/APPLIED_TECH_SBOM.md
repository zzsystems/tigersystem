# APPLIED_TECH_SBOM — ZZ-OS [61] `/zz61smartnotebook` (`/zzsmartnotebook` · `/zz스마트노트북`)

> **모듈 ID**: `zz61smartnotebook` (관리번호 `#61` · 4조 1셋트: `/zz61smartnotebook` · `/zzsmartnotebook` · `/zz스마트노트북` · `/zz스마트노트북_적용기법`)  
> **적용 표준**: `/zz36sota` (`/zzsota` · `/zz오픈탑`) + `/zz19opensource` (`/zzopensource` · `/zz오픈소스`) + `/zz58humanprompt` (`/zzhumanprompt` · `/zz휴먼프롬프트`)  
> **법적 지위**: **100% Clean-Room 독자 브랜드(`SmartNotebook`) · Permissive `$0` · 유료 API 강제 락인 0건 · Copyleft 혼입 0건**

---

## 1. Software Bill of Materials (SBOM)

| 계층 | 채택 기술 / 표준 / 라이브러리 | 라이선스 | 비용 | 용도 |
| :--- | :--- | :--- | :--- | :--- |
| **코어 변환 엔진** | Python 3 Standard Library (`re`, `json`, `html`, `pathlib`, `argparse`, `collections`) | PSF-2.0 (Permissive) | `$0` | 마크다운/텍스트/PDF에서 KPI·타임라인·대립구도·12장 스토리보드 자동 채굴 |
| **네이티브 PPTX 생성** | `python-pptx` (선택적 설치 · 미설치 시 MD+HTML 정상 완주) | MIT (Permissive) | `$0` | 16:9 12장 100% 수정가능 네이티브 PowerPoint(`.pptx`) 자동 렌더링 |
| **PDF 원문 추출 (선택)** | `pypdf` (BSD-3) 또는 로컬 `PyMuPDF` | BSD-3 / Optional | `$0` | 사용자가 투입한 PDF 보고서·논문에서 정량 수치·타임라인 원문 추출 |
| **인포그래픽 보드 UI** | HTML5 / CSS3 / Zero-CDN Inline SVG (외부 CDN 0건) | W3C / ECMA 공개 표준 | `$0` | 6대 Hero KPI 카드 · 시계열 타임라인 · 좌우 비교 패널 · 12장 스토리보드 시각화 |
| **문체·클리셰 방어** | `/zz58humanprompt` 5대 코드 규격(`KILLCRITIC`·`X10THINK`·`/HUMAN`·`ALT3`·`ELI10`) | Clean-Room 독자 구현 | `$0` | AI 클리셰 `0건` 순화 및 결론형 슬라이드 제목(Assertion Title) 자동 보정 |
| **상위 딥리서치 연계** | `/zz60smartresearch` (`/zzsmartresearch`) 실시간 10축 수집 엔진 | Clean-Room 자체 OS 모듈 | `$0` | 수집 단계부터 SmartNotebook 시각화 재료(KPI·타임라인·표) 사전 채굴 직결 |

---

## 2. Clean-Room 5중 방어 소명서 (`/zzsota` G1~G5)
1. **독자 브랜드·타사 상표 분리 (`G3`)**: 외부 상용 노트북 서비스의 상표·코드·UI 자산을 복제하지 않고 `SmartNotebook` 독자 명칭과 오픈 표준(Markdown · HTML5 SVG · OOXML PPTX)만으로 100% 자체 구현했다.
2. **Permissive `$0` 전용 (`G2 · /zzopensource`)**: Python PSF-2.0 + MIT `python-pptx` + W3C HTML5/SVG 표준 전용으로 `GPL`/`AGPL` 혼입 `0건`, 유료 API 키 요구 `0건`.
3. **동등·초월 실전 효율 (`G1 · G4`)**: 단일 소스 입력만으로 ① SmartNotebook 최적화 통합 소스팩(`.md`), ② Zero-CDN 인터랙티브 인포그래픽 보드(`.html`), ③ 12장 편집가능 PowerPoint(`.pptx`), ④ 슬라이드·인포그래픽·오디오 대담 맞춤 프롬프트 3종을 동시에 출력한다.
4. **실측 무결성 감사 (`G5`)**: `zzsota_engine.py verify --with-opensource` 100% PASS 및 `zzsmartnotebook_engine.py verify` + `convert` 실측 테스트 통과.
