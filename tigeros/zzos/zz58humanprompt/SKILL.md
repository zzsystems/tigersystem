---
name: zz58humanprompt
description: "상위 10% 5대 프롬프트 코드(KILLCRITIC·ALT3·X10THINK·ELI10·/HUMAN) 컴파일·코드사전·AI티 감사 엔진. (/zzhumanprompt · /zz휴먼프롬프트)"
---

# /zz58humanprompt (= /zzhumanprompt · /zz휴먼프롬프트) — TigerOS v3.0 휴먼 프롬프트 5대 코드 엔진 (`v1.0`)

> **공식 4조 1셋트**: `/zz58humanprompt` · `/zzhumanprompt` *(활성 표준)* · `/zz휴먼프롬프트` · `/zz휴먼프롬프트_적용기법`  
> **원전 레퍼런스**: YouTube Shorts `R87a8A6uTxA` (*ChatGPT 상위 10% 되는 비밀 코드 5가지*) 기반 100% Clean-Room 내재화  
> **자립 실행 엔진**: [scripts/zzhumanprompt_engine.py](./scripts/zzhumanprompt_engine.py) *(Python 3 stdlib · 외부 패키지 0개 · `$0`)*

## 1. 5대 핵심 프롬프트 코드 규격 (위치·슬래시 규칙 고정)
| 코드 | 위치 | 슬래시 | 핵심 역할 |
|---|---|---|---|
| **`KILLCRITIC`** | 맨 앞 | 없음 | 아첨·맞장구 금지 — 아닌 건 아닌 이유, 맞는 건 맞는 근거까지 냉철 비판 검토 |
| **`ALT3`** | 맨 뒤 | 없음 | 단일 답변 대신 관점·전략·톤이 서로 다른 **3가지 대안 버전** 동시 제시 |
| **`X10THINK`** | 맨 앞 | 없음 | 즉답 금지 — 숨은 전제·가정·제약·반례부터 따지고 10배 깊게 구조 분석 |
| **`ELI10`** | 맨 뒤 | 없음 | *Explain Like I'm 10* — 10살 초등생·어르신도 단번에 이해하는 쉬운 비유 풀이 |
| **`/HUMAN`** | 맨 앞 | **유일하게 `/` 부착** | 기계적 AI 티·번역투·과장 제거 — 자연스럽고 담백한 사람 말투로 리라이팅 |

## 2. 호출 즉시 실행 프로토콜 (4대 모드)
```powershell
# 1) [COMPILE] 질문에 5대 코드(단독·조합)를 정밀 구조화 프롬프트로 즉시 컴파일
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" compile --codes "KILLCRITIC,/HUMAN,ALT3" --prompt "신규 앱 출시 홍보 전략 짜줘"

# 2) [DICTIONARY] ChatGPT 사용자 지정 지침·Claude·Gemini·CLI용 '5대 코드 사전' 출력
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" dictionary

# 3) [AUDIT] 작성된 글의 AI 티(과장·번역투·맞장구·난해어) 정량 진단 및 /HUMAN·ELI10 처방
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" audit --text "혁신적인 패러다임 전환을 통해 시너지를 극대화할 수 있습니다!"

# 4) [PRESETS] 실무·교육·교회·기획·카피용 5대 코드 조합 레시피 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" presets
```

## 3. 레퍼런스 & 검증 자산 (Progressive Disclosure)
- 5대 코드 상세 규칙·주의사항·조합 공식·코드 사전: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- StateGraph 실행 명세 & 평가 시험지: [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json) · [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt" --with-opensource`)
