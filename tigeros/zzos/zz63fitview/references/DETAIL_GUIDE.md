# ZZ-OS [63] `/zz63fitview` (`/zzfitview` · `/zz시인성`) 상세 가이드

## 1. 절대 우선순위 (2대 법칙)
1. **제1법칙 — 화면넘침(아래로 스크롤) 0% · 여백 있는 1-Screen 화면맞춤**
   - 시작화면·메인 콘솔은 `100dvh` (`height: calc(100dvh - topbar)`) 안에서 세로 스크롤 없이 완성되어야 한다.
   - 상하좌우 호흡 여백을 최소 12~18% 확보하되, `1280×720`·`1366×768`·Windows 125% 배율에서도 넘치지 않도록 `@media (max-height: 820px)` 및 `@media (max-height: 720px)` 자동 밀도 조정을 필수 포함한다.
2. **제2법칙 — 시인성(글자체·글씨크기·명도대비) 최우선**
   - **글자체**: `"Pretendard Variable", "Pretendard", "SUIT", "Noto Sans KR", "Apple SD Gothic Neo", "Malgun Gothic", sans-serif` (숫자·표 `font-variant-numeric: tabular-nums`)
   - **글씨 크기 하한선**: 본문 `≥ 15~16px` (`0.95~1rem`), 라벨·칩·배지 `≥ 13px` (`0.8125rem`), 제목 `clamp(1.75rem, 3vw, 2.35rem)`
   - **명도 대비 (WCAG 2.1 AAA)**: 순백 `#FFFFFF` 배경 위에 진한 잉크(`#111827` 본문 17.7:1 · `#374151` 보조 10.3:1)를 사용하고, 저대비 연회색(`#80868b`, `#94a3b8`) 본문 사용을 금지한다.
   - **실시간 시인성 조절**: 사용자가 즉시 `가(보통)` / `가+(크게)` / `특대` / `명조↔고딕` / `고대비`를 전환할 수 있는 경량 컨트롤을 제공한다.
