---
name: zzhumanprompt
description: "상위 10% 5대 프롬프트 코드(KILLCRITIC·ALT3·X10THINK·ELI10·/HUMAN) 컴파일·코드사전·AI티 감사 엔진. (/zzhumanprompt · /zz휴먼프롬프트)"
---

# /zzhumanprompt (= /zz휴먼프롬프트 · 관리번호 #58 `/zz58humanprompt`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzhumanprompt`** *(번호형: `/zz58humanprompt` · 한글형: `/zz휴먼프롬프트` · 적용기법: `/zz휴먼프롬프트_적용기법`)*  
> **원전 레퍼런스**: YouTube Shorts `R87a8A6uTxA` (*ChatGPT 상위 10% 되는 비밀 코드 5가지*) 기반 100% Clean-Room 내재화  
> **자립 실행 엔진**: `python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py"`

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 5대 코드(KILLCRITIC · ALT3 · X10THINK · ELI10 · /HUMAN) 프롬프트 컴파일
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" compile --codes "KILLCRITIC,/HUMAN,ALT3" --prompt "<질문>"

# 2) ChatGPT·Claude·Gemini·CLI 영구 등록용 '5대 코드 사전' 출력
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" dictionary

# 3) AI 티 정량 진단 (/HUMAN · ELI10 처방) 및 실전 조합 레시피 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" audit --text "<검사할 글>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" presets
```

## 2. 원본 및 상세 레퍼런스
- 원본 SKILL 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\SKILL.md`
- 상세 매뉴얼 & SBOM: `%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\references\DETAIL_GUIDE.md` · `APPLIED_TECH_SBOM.md`
