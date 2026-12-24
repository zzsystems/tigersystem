# APPLIED_TECH_SBOM — ZZ-OS [53] `/zz53tigerbot` (`/zztigerbot` · `/zz타이거봇`)

> **준수 규격**: `/zz36sota` (`/zzsota`) + `/zz19opensource` (`/zzopensource`) 100% Clean-Room Permissive `$0`  
> **등록일**: 2026-12-24 · **버전**: `v1.1`

## 1. 적용 기술 및 라이선스 명세 (SBOM)

| 계층 | 채택 기술 / 표준 | 라이선스 | 비용 | 역할 |
| :--- | :--- | :--- | :--- | :--- |
| 브라우저 자동화·QA 코어 | Microsoft Playwright (`playwright` Python SDK) + 로컬 Microsoft Edge / Chromium | **Apache-2.0** (Permissive) | `$0.00` | 0-에러/0-CDN 웹앱 감사(`qa`), A3/A4 PDF·고해상도 PNG 인쇄(`pdf`), DOM 수집(`scrape`), 에이전트 액션 실행(`run`), 실시간 캔버스 프레임 캡처(`record`) |
| 오케스트레이션·JSON 파서 | Python 3 Standard Library (`argparse`, `json`, `pathlib`, `urllib.parse`, `subprocess`, `shutil`, `tempfile`) | **PSF-2.0** (Permissive) | `$0.00` | 무의존 CLI 디스패처, 정량 QA 리포트(`JSON`) 생성, 에이전트 액션 스크립트 검증 |
| 실시간 MP4 인코딩 | 시스템 외부 CLI `ffmpeg` (`subprocess` 격리 호출, `playwright install` 불필요) | **External CLI Isolation** (소스 미포함) | `$0.00` | `/zzdirect(d)` 실시간 캔버스 캡처를 `/zzdirect(v)`·유튜브용 `H.264 yuv420p MP4`로 즉석 조립 |

## 2. Clean-Room 5중 방어 체크리스트
- [x] 유료 브라우저 자동화·RPA SaaS 종속 `0건` (`$0.00` 100% 로컬 자립)
- [x] GPL/AGPL 강제 전파 라이선스 코드 번들링 `0건` (FFmpeg 외부 CLI 완전 격리)
- [x] 타사 상표·폐쇄형 RPA 코드 복제 `0건` (TigerOS 고유 5-모드 `/zztigerbot` 독자 설계)
- [x] 보안·윤리 방어: CAPTCHA/인증 우회 금지, 기업 온프레미스(`airgap_local_only`) 100% 오프라인 작동
- [x] `zzsota_engine.py verify --with-opensource` 및 `zzskillcreator_engine.py verify` 통과
