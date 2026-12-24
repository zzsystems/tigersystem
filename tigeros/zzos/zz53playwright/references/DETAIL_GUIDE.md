# ZZ-OS [53] `/zz53playwright` (`/zzplaywright` · `/zz타이거봇`) 상세 설계 및 이중 활용 가이드

## 1. 핵심 개념: `/zzllm`·`/zzagy`의 "손발(로봇팔)"과 "검수관(눈)"
- **`/zzllm` (두뇌)**: 판단·설계·코드 생성.
- **`/zzagy` (지휘관)**: 다중 도구 오케스트레이션·목표 완주.
- **`/zzplaywright` (`/zz타이거봇` · 손발 + 눈)**: 실제 Edge/Chromium 브라우저를 사람처럼 열어 클릭·입력·검수·인쇄·수집·녹화를 수행하는 `$0` Clean-Room 자동화 엔진.

## 2. `/zzcraft` vs `/zzdirect` 이중 무대 활용 매트릭스

| 무대 | `/zzplaywright` (`/zz타이거봇`) 핵심 역할 | 대표 명령 모드 | 실전 가치 |
| :--- | :--- | :--- | :--- |
| **`/zzcraft`** (정밀 공방·출판·배포) | 콘솔에러 0건·외부CDN 0건·HTTP 4xx/5xx 0건 실측 QA, A3/A4 공학도면·PDF/PNG 무결 인쇄, AWS·HF·Vercel 3채널 배포 실물 검증 | `qa`, `pdf`, `run` | "말로만 완료" 차단(DoD 물증 100%), 0-Tofu 한글 출판물 보증 |
| **`/zzdirect`** (초저지연 실시간 스트리밍 창작) | ① `Direct(d)` 실시간 드로잉 과정을 그대로 **WebM/MP4 영상 녹화**(`Direct(d) → Direct(v)` 직결 브리지) ② 다회차 음성개입·울타리 안/밖 Z-Order·전체보기 확대비율 **자동 회귀 테스트** ③ 실시간 웹 뉴스·환율·공공데이터 수집(`scrape`) 후 `TigerStream` 캔버스에 **즉석 인포그래픽 스트리밍 작화** | `record`, `run`, `scrape`, `qa` | `-d`를 `-v`로 승계하는 핵심 다리 + 에지/로컬 실시간 스트리밍 품질 보증 |
| **`/zz기업agy`** (B2B 기업 맞춤형 에이전트) | 사내 웹 ERP·그룹웨어·공공 포털 반복 클릭·표 수집·PDF 보고서 일괄 출고(온프레미스 `airgap_local_only` 100% 대응) | `run`, `scrape`, `pdf` | 유료 RPA(월 수백만 원) 대체 `$0` 자체 에이전트 손발 |

## 3. `run` 모드 JSON Action-Script 표준 스키마 (`/zzllm` · `/zzagy` 호출용)
```json
{
  "width": 1440,
  "height": 900,
  "steps": [
    {"action": "goto", "url": "http://127.0.0.1:8737"},
    {"action": "wait", "ms": 600},
    {"action": "fill", "selector": "#promptInput", "text": "아날로그 시계"},
    {"action": "click", "selector": "#btnStart"},
    {"action": "wait", "ms": 2000},
    {"action": "extract", "selector": "#svgStage", "key": "svg_text"},
    {"action": "screenshot", "path": "step_final.png", "full_page": false}
  ]
}
```
지원 액션: `goto`, `click`, `fill`, `select`, `press`, `wait`, `wait_for`, `extract`, `screenshot`.
모든 실행 결과는 `tigerbot_run_<timestamp>.json`으로 영구 기록되어 `/zzdod` 및 영구등대 증빙으로 즉시 첨부된다.
