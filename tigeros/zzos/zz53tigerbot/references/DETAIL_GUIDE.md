# ZZ-OS [53] `/zz53tigerbot` (`/zztigerbot` · `/zz타이거봇`) 상세 설계 및 이중 활용 가이드

## 1. 핵심 개념: `/zzllm`·`/zzagy`의 "손발(로봇팔)"과 "검수관(눈)"
- 내부 코어는 **Microsoft Playwright (`Apache-2.0`, `$0`) + 로컬 Edge + 외부 FFmpeg**로 구동되며, 호출 브랜드는 직관적인 **`/zztigerbot` (`/zz타이거봇`)** 으로 일원화한다.
- **`/zzcraft`**(0-에러/0-CDN QA · 0-Tofu A3/A4 PDF 인쇄 · 3채널 배포 실물 확인), **`/zzdirect`**(`Direct(d) → Direct(v)` H.264 MP4 실시간 녹화 · 동적 웹 수집 · 음성/Z-Order 회귀 검증), **`/zz기업agy`**(사내 웹 ERP/포털 `$0` 온프레미스 RPA)의 공통 손발이다.

## 2. `run` 모드 JSON Action-Script 표준 스키마 (`/zzllm` · `/zzagy` 호출용)
```json
{
  "width": 1440,
  "height": 900,
  "steps": [
    {"op": "goto", "url": "http://127.0.0.1:8737"},
    {"op": "wait", "ms": 600},
    {"op": "fill", "selector": "#topicInput", "value": "한옥 기와지붕과 보름달"},
    {"op": "click", "selector": "#btnRunDirect"},
    {"op": "wait", "ms": 2000},
    {"op": "screenshot", "name": "step_final.png"}
  ]
}
```
지원 액션: `goto`, `click`, `fill`, `select`, `press`, `wait`, `wait_selector`, `extract`, `eval`, `screenshot`.
