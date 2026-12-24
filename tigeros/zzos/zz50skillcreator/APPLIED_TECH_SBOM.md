# /zz50skillcreator (= /zzskillcreator · /zz스킬생성기) — SOTA 오픈소스 적용기법 & Clean-Room SBOM

> **생성 엔진**: ZZ-OS [36] `/zz36sota` (`/zzsota`) + ZZ-OS [19] `/zz19opensource` (`/zzopensource`)  
> **모듈 번호**: ZZ-OS `[50]` (`4조 1셋트: /zz50skillcreator · /zzskillcreator · /zz스킬생성기 · /zz스킬생성기_적용기법`)  
> **아키텍처**: TigerOS v3.0 Dual-Plane Executable StateGraph Meta-Skill Factory  
> **작성 일자**: 2026-12-23

## 1. 채택 오픈소스 & 공개 표준 명세 (SBOM · 100% Permissive · `$0`)
| 구성 요소 | 버전 / 규격 | 라이선스 | Clean-Room 독자 구현 용도 |
| :--- | :--- | :--- | :--- |
| **Python 3 Standard Library** (`pathlib`, `json`, `re`, `ast`, `html`, `argparse`, `datetime`, `shutil`, `hashlib`) | Python 3.x | **PSF** | `zzskillcreator_engine.py` 8대 자립 서브커맨드(감사·문지기·스캐폴드·StateGraph·Eval·트리거·다이어트·검증) 외부 패키지 0개 구현 |
| **W3C HTML5 / CSS3 / ES2024 / Fullscreen API** | W3C / ECMA Standard | **Open Standard** | 외부 CDN 0건 자립형 `DUAL_DISPLAY_TEMPLATE.html`(상단 입력 · 하단 좌 Direct / 우 Craft · 각 패널 독립 전체화면) 및 `eval_viewer.html` |
| **JSON (RFC 8259) & Markdown / Mermaid Syntax** | IETF / Open Standard | **Open Standard** | `SKILL_SCHEMA_V3.json`, `meta.json` v3.0, `evals.json`, Executable StateGraph 명세 및 자동 DAG 시각화 |

## 2. Clean-Room 불법복제·도용 방지 5중 보증
- [x] **Permissive 라이선스 100% 준수**: PSF · W3C/ECMA/IETF Open Standards 전용 채택
- [x] **타사 독점 코드·프롬프트·상표 복제 0%**: 소프트웨어 공학의 공개 원리(TDD/Eval, StateGraph, Progressive Disclosure, Artifact Registry)로부터 100% Clean-Room 독자 설계·구현
- [x] **Copyleft 오염 0%**: GPL/AGPL 본체 미혼입
- [x] **유료 API 강제 락인 0%**: 완전 로컬·결정론 Python 엔진 및 오프라인 자립 HTML 기반 `$0.00` 구동
- [x] **전수 정량 검증 하네스 완비**: 자체 `verify` + `/zz36sota verify --with-opensource` + `/zz12dod` 1:1 실측 감사 통과
