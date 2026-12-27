# /zz58humanprompt (= /zzhumanprompt · /zz휴먼프롬프트 · /zz휴먼프롬프트_적용기법) — Open-Source SBOM & Clean-Room 법적 근거

## 1. Software Bill of Materials (SBOM)
| 구성 요소 | 버전/규격 | 라이선스 | 비용 | 비고 |
|---|---|---|---|---|
| Python 3 Standard Library (`argparse`, `json`, `re`, `pathlib`, `sys`) | Python 3.x | **PSF License** (Permissive) | **$0** | 외부 유료 API·Copyleft 의존 0건 |
| Markdown / JSON Open Specification | CommonMark / RFC 8259 | **Open Standard** | **$0** | 전 플랫폼 호환 코드 사전 |
| 5-Code Prompt Compiler & AI-Tone Auditor (`zzhumanprompt_engine.py`) | v1.0 | **Clean-Room 독자 구현** | **$0** | 원리·개념 기반 독자 설계 |

## 2. Clean-Room 5중 방어 입증 (`/zz36sota` + `/zz19opensource`)
1. **원본 복제 0건**: YouTube Shorts `R87a8A6uTxA`에서 공개 소개된 5대 프롬프트 약속 코드(`KILLCRITIC`, `ALT3`, `X10THINK`, `ELI10`, `/HUMAN`)의 공개 개념만을 분석하고, 외부 앱/유료 자료실의 원문·소스·에셋 복제 없이 100% Clean-Room으로 독자 설계·구현하였다.
2. **명확한 한계·윤리 고지**:
   - 본 5대 코드는 OpenAI/Google/Anthropic의 숨겨진 공식 기능이 아닌 **사용자 약속 프롬프트 매크로**임을 명시한다.
   - `X10THINK`는 구조적 전제 검토를 유도하며, 모델 자체의 추론 단계(Reasoning Effort: Medium → High 등)를 대체하지 않음을 명시한다.
   - `/HUMAN`은 읽기 편한 자연스러운 한국어 문체 개선 도구이며, AI 탐지 우회를 보장하지 않으므로 과제·기관 규정을 우선 준수한다.
3. **Permissive $0 전용**: Copyleft(`GPL`/`AGPL`) 코드 미혼입, 유료 API 락인 `0%`.
