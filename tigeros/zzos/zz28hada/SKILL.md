---
name: zz28hada
description: "ZZ-OS [28] 공식 zz하늘다이빙 독립형 제로샷 음성 Windows OS 제어 엔진(/zz28hada · /zzhada · /zz하늘다이빙 · /zz하다). Vercel 공식 런처 시작페이지(https://zz-hada.vercel.app) 로고 클릭 또는 CLI 호출 즉시 Windows 로컬 에이전트(http://127.0.0.1:8728 · zzhada://)와 투명 플로팅 미니바를 깨워 교체식 멀티두뇌(자동·Gemini·Claude·GPT·Ollama 오프라인 $0·Colab T4 $0)로 모든 Windows 앱을 제로샷 음성 조작하고 결제·송금·전송·삭제 전 자동 안전정지 및 보존된 /zzdirect 서랍 연동까지 완결한다."
---

# /zz28hada (= /zzhada · /zz하늘다이빙 · /zz하다) — 독립형 제로샷 음성 Windows OS 제어 엔진 (`v1.0`)

> **공식 호출 표준 (4벌식 완전 호환)**:
> - **번호형 (원본 본체)**: **`/zz28hada`**
> - **영문형**: **`/zzhada`**
> - **한글형**: **`/zz하늘다이빙`** · **`/zz하다`**
> - **Vercel 공식 시작페이지 URL**: **`https://zz-hada.vercel.app`** *(로고 클릭 → `zzhada://start` → 내 PC 로컬 에이전트 & 플로팅 미니바 즉시 기동)*
> - **로컬 에이전트 본체**: `%USERPROFILE%\TigerSYSTEM\tiger&d\rnd06_20261216_스카이다이브\result\zz28hada\zzhada_agent.py`
> - **원클릭 실행 배치**: `%USERPROFILE%\TigerSYSTEM\tiger&d\rnd06_20261216_스카이다이브\result\zz28hada\start_zzhada.bat`

## 1. 핵심 설계 철학
1. **제로샷 범용 제어**: 기능을 하나씩 하드코딩하지 않고, **눈(`mss` 화면캡처 + Windows UI Automation 0.05초 좌표추출) + 귀(Web Speech 한국어 음성) + 교체식 두뇌 + 손(`PyAutoGUI` + 한글 클립보드 안전입력)**으로 모든 Windows 앱·웹사이트를 말로 제어한다.
2. **특정 AI 비종속 (교체식 멀티두뇌)**: `자동(Auto)` · `Gemini(CLI/API)` · `Claude(CLI)` · `GPT(API)` · `Ollama(완전 오프라인 $0)` · `Colab T4($0 GPU)` 중 상단 스위치 1클릭으로 언제든 교체.
3. **2중 안전장치**: 결제·송금·이체·발송·삭제·비밀번호·인증서 키워드 감지 시 자동 일시정지 & 사람 승인 대기 + `ESC` / 화면 모서리 이동 즉시 긴급정지.
4. **기존 퓨샷 자산 보존**: 어제 구축한 `/zzdirect` 창작 스튜디오를 삭제하지 않고 상단 `🧰 /zzdirect` 서랍 버튼으로 1클릭 연동.

## 2. 즉시 실행 프로토콜
```powershell
# 1) zz하늘다이빙 로컬 에이전트 + 플로팅 미니바 + Vercel 시작페이지 일괄 실행
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz28hada\scripts\zzhada_launch.py"

# 2) 로컬 에이전트만 백그라운드 실행 (웹페이지 로고 클릭 대기)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz28hada\scripts\zzhada_launch.py" --no-browser
```
