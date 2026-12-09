---
name: zzdiet
description: "터미널 대화 내용이 많아 글씨 입력이 버벅거릴 때 현재 대화를 100% 무손실 영구 백업(JSONL·MD·검색형 HTML)하고 최상단 구간을 분리·아카이브한 뒤 화면 스크롤백을 즉시 경량화해 입력 지연을 해소하는 ZZ-OS 공식 스킬(/zzdiet). 전체 모두보기는 짝꿍 명령 /zzrestore로 언제든 100% 복구한다. '/zzdiet', 'zzdiet', '화면다이어트', '터미널정리' 호출 시 100% 자동 가동한다."
---

# /zzdiet — 대화 100% 무손실 저장 + 상단 구간 정리 · 터미널 입력 경량화

> **공식 슬래시 명령**: `/zzdiet` *(순수 영문 `/소문자` 표준 · 짝꿍 복구 명령: **`/zzrestore`**)*  
> **실행 엔진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_diet.py`  
> **PowerShell 단축기**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\zzdiet.ps1`  
> **영구 백업 금고**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\conversation_vault\`

---

## 실행 절차 (Antigravity Native — 1초 자동 완결)
1. **100% 무손실 백업 + 상단 구간 분리 + 터미널 스크롤백 즉시 경량화 실행**:
   ```powershell
   python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_diet.py diet --keep 12
   ```
   - 현재 활성 대화의 `transcript.jsonl` 원본 100% 백업 + 전체 마크다운(`_FULL_.md`) + 검색형 채팅 HTML(`_FULL_.html`) + 상단 분리본(`_TRIMMED_TOP_.md`)을 영구 저장한다.
   - 터미널 스크롤백 버퍼를 즉시 비우고 최근 12개 핵심 대화 요약만 깔끔하게 남겨 글씨 입력 지연을 해소한다.
2. **LLM 컨텍스트 경량화 병행 안내**:
   - AI 문맥 자체도 가볍게 압축하려면 이어서 Antigravity 내장 `/compact` 실행을 함께 안내한다.
3. **복구 경로 안내**:
   - 언제든 **`/zzrestore`** (또는 `.\zzrestore.ps1 --open` / `--print`)로 최상단부터 끝까지 100% 전체 대화 모두보기가 가능함을 안내한다.

## 절대 금지선 (Rule)
- 백업 파일 저장·검증 완료 전에는 어떠한 화면 정리도 먼저 수행하지 않는다.
- Antigravity 내부 시스템 로그(`.system_generated/logs/`) 원본을 직접 훼손·삭제하지 않는다 (100% 비파괴 백업 + 화면 경량화).
