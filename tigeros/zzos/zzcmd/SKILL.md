---
name: zzcmd
description: "WBS 공정 수립 + Mermaid DAG 실시간 시각화(/zzgraph 통합) + DoD(완료 기준) + 5대 통합 오케스트레이션을 단 한 번의 명령으로 자동 완주하는 ZZ-OS 마스터 실행 매크로(/zzcmd). '/zzcmd', 'zzcmd', 'zzcommand', '/zzgraph' 호출 시 100% 자동 가동한다."
---

# /zzcmd — WBS · Mermaid DAG (`/zzgraph` 통합) · 5대 오케스트레이션 자동 완주 엔진

> **공식 슬래시 명령**: `/zzcmd` *(내장 `/zzgraph` 완전 통합 · 별칭: `zzcmd`, `zzcommand`)*  
> **기본 연동**: `/zzopensource` (SOTA 오픈소스 우선 · 토큰 최소화) + `/zzuriteam` (4계층 상호 견제)

---

## 1. `/zzcmd` 호출 시 5대 표준 실행 파이프라인 (원스톱 완주)
1. **Mermaid DAG 공정 시각화 (`/zzgraph` 내장)**:
   - 전체 작업의 의존성·병렬 구간·검증 게이트를 `flowchart TD` 또는 `flowchart LR` Mermaid 다이어그램으로 한눈에 시각화한다.
2. **DoD (완료 정의 · Definition of Done) 정량 기준 선언**:
   - 통과/실패를 수치·파일·테스트로 객관 판정할 수 있는 체크리스트(3~7항목)를 착수 전 확정한다.
3. **WBS 단계별 자율 실행 (Autonomous Execution)**:
   - 단순 반복·대량 처리는 `/zzopensource` 원칙에 따라 결정론적 Python/CLI 스크립트로 오프로드해 0-Error 실행한다.
   - 필요 시 `update_steps`로 실시간 진행 상황을 보고한다.
4. **자율 검증 & 스마트 루프 (Smart Loop)**:
   - 산출물을 DoD 기준으로 실측 검증하고, 결함 발견 시 조기 탈출/비상 브레이크 원칙으로 즉시 자가 보완한다.
5. **`result/[001]~[999]` 영구 기록 & 최종 보고**:
   - 덮어쓰기 없이 순차 번호로 결과를 보존하고, 본부장님께 핵심 수치·클릭 링크·다음 단계만 간결히 보고한다.

---

## 2. 절대 금지선 (Rule)
- 기존 `result/[001]~[999]` 덮어쓰기 및 데이터 파괴 작업의 무승인 실행을 절대 금지한다.
- 검증 없는 "완료" 선언 금지 — 반드시 실측 증거(파일·테스트·해시)로 증명한다.
