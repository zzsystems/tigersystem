# 📖 `/zzwiki.06.cmd` — ZZ-OS `[06]` `/zz06cmd` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.05.swarm`](../zzwiki.05.swarm/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.07.copy`](../zzwiki.07.copy/README.md)  
> [원본 SKILL.md](../../zz06cmd/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz06cmd/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.06.cmd`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [06] 공식 6대 기법 적응형 작업 실행 오케스트레이터(/zz06cmd · /zzcmd · /zz커맨드). 작업 규모·모호성·위험도에 맞춰 /graph, /grill-me, /plan, /goal, /loop, /dod 6대 기법을 적절하게 안배하여 0-Error 완주까지 지휘한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz06cmd`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzcmd`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz커맨드`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz커맨드_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzcmd <원하는 작업 내용>` 또는 `/zz커맨드 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzcmd + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\scripts\zzcmd_orchestrator.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz06cmd`**
> - **영문형**: **`/zzcmd`**
> - **한글형**: **`/zz커맨드`**
>
> **단독 책임**: 작업의 규모(`S/M/L`)·모호성·위험도·반복성에 맞춰 **`/graph` · `/grill-me` · `/plan` · `/goal` · `/loop` · `/dod`** 6대 기법을 과부족 없이 **적절하게 안배**하여 착수부터 최종 검증까지 원스톱으로 진행하는 실행 총괄 엔진.  
> **자립 실행 엔진**: `./scripts/zzcmd_orchestrator.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 6대 핵심 기법의 역할 정의

| 기법 | 역할 | 언제 켜는가 (안배 기준) |
| :--- | :--- | :--- |
| **`/grill-me`** | 착수 전 핵심 변곡점·모호점 인터랙티브 질문 | 요구사항이 모호하거나 아키텍처 갈림길·데이터 삭제/배포 등 고위험 결정이 있을 때 |
| **`/plan`** | 실행 가능한 WBS 단계·경로·리스크 수립 | 모든 작업의 뼈대 (단발은 경량 2~4줄, 중대형은 상세 WBS) |
| **`/graph`** | 직렬·병렬·루프·게이트를 Mermaid DAG로 시각화 | 3단계 이상 복합 공정, 분기·병렬 구간이 있어 한눈에 흐름 파악이 필요할 때 |
| **`/goal`** | 목표 달성까지 중간 멈춤 없는 장기·자율 완주 지향 | 다단계·장기·대량 산출물 목표를 끝까지 밀어붙여 완주해야 할 때 |
| **`/loop`** | `실행 → 실측 검증 → 표적 보완` 스마트 자율 루프 | DoD 미달·에러 발생 시 자동 재시도 (**조기 탈출** 통과 즉시 종료 · **비상 브레이크** 동일 에러 3회 시 `/grill-me` 전환) |
| **`/dod`** | 수치·파일·실측 증거 기반 완료 기준(Definition of Done) | **전 작업 필수 게이트** — 실측 증거 없는 "완료" 선언 0% 차단 |

---

## 2. 작업 규모별 6대 기법 적응형 안배 매트릭스 (`S / M / L`)

| 등급 | `/grill-me` | `/plan` | `/graph` | `/goal` | `/loop` | `/dod` | 타 모듈 선택 연동 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`S` (경량·명확)** | 생략 *(위험 시 조건부)* | 경량 | 생략 | 생략 | 오류 시 최대 2회 | **필수** | 단독 초고속 완료 |
| **`M` (표준·설계)** | **모호/위험 시 ON** | **표준 WBS** | **ON (DAG)** | 조건부 | **최대 5회 · 조기탈출** | **필수** | 병렬 필요 시 `/zz05swarm`, 문답 감시 `/zz03twinteam` |
| **`L` (대형·장기·고위험)** | **필수 ON** | **상세 WBS** | **필수 ON** | **필수 ON** | **최대 10회 · 조기탈출** | **전수 감사** | `/zz03twinteam` + `/zz05swarm` 동시 연동 |

---

## 3. 호출 즉시 실행 프로토콜

```powershell
# 1) 작업 분석 -> 6대 기법 최적 안배표 자동 산출 (S/M/L 자동 판별)
python "<본_스킬폴더>\scripts\zzcmd_orchestrator.py" route --task "<작업목표>" --batch 1

# 2) /graph: 직렬·병렬·루프·DoD 포함 Mermaid DAG 공정도 즉시 생성
python "<본_스킬폴더>\scripts\zzcmd_orchestrator.py" graph --title "<제목>" --steps "요구사항 정렬,공통 규격,모듈 A,모듈 B,통합" --parallel "모듈 A,모듈 B"

# 3) /dod: 정량 완료 기준 체크리스트·성적서 생성
python "<본_스킬폴더>\scripts\zzcmd_orchestrator.py" dod --goal "<작업목표>" --checks "산출물 생성,단위 테스트 통과,덮어쓰기 0건"

# 4) /loop: 스마트 루프 지속 / 조기 탈출 / 동일에러 3회 비상 브레이크 판정
python "<본_스킬폴더>\scripts\zzcmd_orchestrator.py" loop-check --iter 1 --max-iter 5 --passed 3 --total 3 --same-error-streak 0
```

---

## 4. 절대 금지선 (Rule)
1. **과잉 프로세스 금지**: 단순 작업에 불필요한 질문·다이어그램·루프를 남발해 토큰과 시간을 낭비하지 않는다.
2. **헛바퀴 루프 금지**: 동일 에러가 **3회 연속** 반복되면 즉시 비상 브레이크를 걸고 `/grill-me`로 본부장님께 보고한다.
3. **가짜 완료 금지**: `/dod`의 모든 항목은 실제 실행 출력·파일 확인·테스트 증거로 증명한 뒤 보고한다.
4. **무덮어쓰기**: 기존 `result/[001]~[999]` 덮어쓰기 및 무승인 데이터 삭제를 절대 금지한다.

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·re)` | **PSF License (Permissive)** | S/M/L 규모 자동 판별 및 6대 기법 적응형 오케스트레이션 |
| `Mermaid.js 문법 표준` | **MIT License** | 직렬·병렬·루프·DoD DAG 공정도 텍스트 생성 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz커맨드_적용기법` (APPLIED_TECH_SBOM.md)](../../zz06cmd/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 06 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [06] `/zz06cmd` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 06 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-06-001"
> ```
