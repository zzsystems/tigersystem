# /zz63fitview (= /zzfitview · /zz시인성) — 오픈소스 SBOM & Clean-Room 법적 근거

## 1. Software Bill of Materials (SBOM)
| 구성요소 | 라이선스 | 비용 | 용도 |
| :--- | :---: | :---: | :--- |
| Python 3 Standard Library (`re`, `json`, `pathlib`, `shutil`, `argparse`) | **PSF-2.0** | `$0` | HTML/CSS 정적 시인성 감사 및 주입 엔진 |
| W3C CSS3 (`clamp`, `dvh`, CSS Custom Properties) & HTML5 | **W3C Open Standard** | `$0` | 1-Screen 화면맞춤 및 실시간 시인성 전환 |
| WCAG 2.1 AAA Contrast Specification | **W3C Recommendation** | `$0` | 고대비 명도 기준(`#111827`/`#374151` on `#FFFFFF`) |

## 2. Clean-Room 5중 방어 확인
- 타사 상용 소스·독점 폰트 바이너리 무단 복제 `0건` (OS 설치 한글 폰트 및 공개 표준 스택만 참조)
- Copyleft(`GPL`/`AGPL`) 혼입 `0건`, 외부 CDN 호출 `0건`, 유료 API 호출 `0원`
