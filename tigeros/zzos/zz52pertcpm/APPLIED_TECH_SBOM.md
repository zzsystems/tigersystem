# APPLIED_TECH_SBOM — ZZ-OS [52] `/zz52pertcpm` (`/zzpertcpm` · `/zz공정도`)

> **준수 규격**: `/zz36sota` (`/zzsota`) + `/zz19opensource` (`/zzopensource`) 100% Clean-Room Permissive `$0`  
> **등록일**: 2026-12-23 · **버전**: `v1.0`

## 1. 적용 기술 및 라이선스 명세 (SBOM)

| 계층 | 채택 기술 / 표준 | 라이선스 | 비용 | 역할 |
| :--- | :--- | :--- | :--- | :--- |
| PERT-CPM 연산 코어 | Python 3 Standard Library (`json`, `datetime`, `pathlib`, `re`, `html`, `argparse`) | **PSF-2.0** (Permissive) | `$0.00` | `Te=(O+4M+P)/6` 기대기간, Kahn 위상정렬·순환탐지, `ES/EF/LS/LF/Slack/Critical Path` 계산 |
| 공학 도면 벡터 엔진 | W3C SVG 2.0 + 자동 위상 레이어 배치 (`zzpertcpm_engine.py` 독자 구현) | **W3C Standard / MIT-style Clean-Room** | `$0.00` | **KS A 0005** 25mm 철심여백 · **ISO 5457** A3(`420×297mm`) 구역좌표(`1~8×A~F`) · **ISO 7200** 표제란 · 6칸 AON 노드 · `★ 현재 진행 단계` 지시선 |
| 고해상도 PNG · A3 PDF 출고 | Playwright (`Apache-2.0`) + 로컬 Edge 헤드리스 인쇄 파이프라인 | **Apache-2.0** (Permissive) | `$0.00` | `4200×2970px` 0-Tofu 한글 PNG 및 정확한 `420×297mm` A3 가로 인쇄용 PDF 출력 |
| 오프라인 웹 뷰어 | HTML5 + Inline SVG (외부 CDN `0건`) | **W3C Standard** | `$0.00` | 인터넷 없는 보안망/온프레미스 환경에서도 즉시 도면 열람 |

## 2. Clean-Room 5중 방어 체크리스트
- [x] 유료 API · 상용 CAD/프로젝트 관리 툴 강제 종속 `0건` (`$0.00` 완전 자립)
- [x] GPL/AGPL 강제 전파 라이선스 및 비상업(NC) 모델 `0건`
- [x] 타사 상표·코드·템플릿 복제 `0건` (KS/ISO 공적 산업표준 기반 100% 독자 작도)
- [x] `zzsota_engine.py verify --with-opensource` 및 `zzskillcreator_engine.py verify` 통과
