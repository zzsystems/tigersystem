# APPLIED_TECH_SBOM — ZZ-OS [48] `/zz48awsupload` (`/zzawsupload` · `/zz아마존업로드` · `/zz아마존업로드_적용기법`)

> **Clean-Room · Permissive Open-Source · Zero-Leak Security SBOM**  
> 최종 감사일: 2026-12-21 | 기준 엔진: `/zz36sota` + `/zz19opensource`

## 1. 채택 오픈소스 Bill of Materials (SBOM)

| 계층 | 오픈소스 / 표준 | 라이선스 | 역할 및 상업·교육 안전성 |
|---|---|---|---|
| 자동 배포 SDK | `boto3` · `botocore` (AWS SDK for Python) | **Apache-2.0** | Private S3(`ap-southeast-2`) 업로드 + CloudFront OAC 무효화 자동화 |
| 썸네일 표준화 | `Pillow` (PIL Fork) | **HPND / MIT-CMU** | `1280×720` (16:9) Lanczos 고선명 썸네일 자동 리사이징·최적화 |
| 실행 오케스트레이터 | Python 3 Standard Library (`pathlib`, `json`, `argparse`, `mimetypes`) | **PSF-2.0** | 100+ 카탈로그 채번·배지 삽입·`sitemap.xml` 무손실 갱신 |
| 100+ 확장 포털 UI | Vanilla HTML5 / CSS3 Grid / ES2022 (`index.html` + `catalog.json`) | **W3C / MIT** | 외부 CDN·유료 CMS 0건, 100+ 페이지네이션·범위 점프·100-그리드·3개국어 `zzbot` |
| 실측 품질 검증 | `Playwright` (Chromium/Edge 자동화) | **Apache-2.0** | 배포 후 HTTP 200 · 100건 부하 · 데스크톱/모바일 0px 오버플로 실측 |

## 2. Clean-Room 불법복제 방지 & 보안 5중 근거
1. **타사 코드·템플릿 도용 `0%`**: 상용 포털/CMS 테마·유료 플러그인 미사용, 100% 독자 HTML/CSS/Python 구현.
2. **Permissive 전용**: 강제 전파형 Copyleft(`GPL`/`AGPL`) 미혼입, 상업·강의·기관 재배포 완전 자유.
3. **비일본풍 3D 썸네일 규격**: 자체 생성 16:9 3D 스퀘어클 아이콘 표준 적용, 타사 로고·상표 도용 `0건`.
4. **자격증명 완전 격리**: AWS 키는 로컬 `~/.aws/credentials`에서만 로드하며, 스크립트·`site/`·`catalog.json`·GitHub에 단 1바이트도 포함하지 않음.
5. **Private S3 + CloudFront OAC**: S3 버킷 퍼블릭 액세스 전면 차단, 오직 CloudFront OAC 서명 요청만 읽기 허용.
