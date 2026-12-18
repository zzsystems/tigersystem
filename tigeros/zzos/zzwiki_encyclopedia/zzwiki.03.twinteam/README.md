# 📖 `/zzwiki.03.twinteam` — ZZ-OS `[03]` `/zz03twinteam` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.02.start`](../zzwiki.02.start/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.04.uriteam`](../zzwiki.04.uriteam/README.md)  
> [원본 SKILL.md](../../zz03twinteam/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz03twinteam/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.03.twinteam`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [03] 공식 AX-TWIN(디지털트윈) 팀(/zz03twinteam · /zztwinteam · /zz트윈팀). 터미널 CLI 문답 과정에서 방향 이탈·이해 난해·시각적 확인 미비로 놓치기 쉬운 중요 업무를 본부장님 대신 처음부터 끝까지 참여·관리감독·문제점 도출로 보완하는 '현재 업무 지원 팀' (정규 4단계 + 독립 레드팀 2단계). 병렬 가속은 별개 모듈 /zz05swarm(/zzswarm·/zz병렬작업)과 선택 연동.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz03twinteam`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zztwinteam`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz트윈팀`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz트윈팀_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zztwinteam <원하는 작업 내용>` 또는 `/zz트윈팀 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zztwinteam + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz03twinteam\scripts\zztwinteam_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz03twinteam" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz03twinteam`**
> - **영문형**: **`/zztwinteam`**
> - **한글형**: **`/zz트윈팀`**
>
> **본질 (디지털 트윈 — 현재 CLI 문답 업무 지원·감독 팀)**:  
> 지금 터미널에서 CLI를 이용해 Antigravity와 문답을 주고받는 과정에서, 본부장님이 단독으로 대화할 때 **(1) 제대로 확인하지 못해 방향이 틀어지는 것**, **(2) 이해하기 어려운 기술·구조**, **(3) CLI 텍스트 환경의 시각적 확인 미비로 놓치게 되는 중요 업무**를 막고 개선하기 위해 처음부터 끝까지 밀착 참여·관리감독·문제점 도출을 수행하는 **'현재 업무를 돕는 디지털 트윈 팀'**이다.  
> *(※ 현재 CLI 문답 작업과 무관한 고정업무 전담팀은 **`/zz04uriteam` (`=/zzuriteam` · `/zz우리팀`)**, 꼭 필요한 공정을 선별해 병렬 가속하는 독립 명령어는 **`/zz05swarm` (`=/zzswarm` · `/zz병렬작업`)**으로 완전히 분리되어 있다.)*  
> **자립 실행 엔진**: `./scripts/zztwinteam_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. AX-TWIN 조직 편제 (평상시 정규조직 + 독립 레드팀)

### A. 정규조직 4단계 (작업 밀착 관리감독선)
| 계층 | 직책 | 핵심 역할 및 절대 권한 |
| :---: | :--- | :--- |
| **제1계층** | **최고사령관 (본부장님 · 유일한 인간)** | `[0]_아이디어` 단독 발의권 · 전 단계(`[0]~[7]`) 최종의사결정권 · `[6]_VERIFY` 후 **"개발완료" 단독 선포권** |
| **제2계층** | **총괄팀장 (AX-TWIN Chief Orchestrator / PM AI)** | 본부장님 대리 처음~끝 작업 밀착 개입·관리감독, 작업 분해, 정규↔스웜(`/zzswarm`) 전환 지휘, 실무안·레드팀 감사 통합 상신 |
| **제3계층** | **대장장이 (공장장 / Factory Master AI)** | 생산라인·도구 주조, 직병렬 공정·샤딩 편성, `[0]~[2]` 밀가루 반죽 빠른 탐색 → **`[3]_MVP`(아기호랑이)**부터 양산 기준 0-Error 정밀 구현 지휘, `/zzopensource` SOTA 오픈소스 최우선·유료 API `$0.00` 강제 |
| **제4계층** | **에이전트 (실무 실행 워커 AI)** | 대장장이(공장장) 지휘 하에 설계·개발·문서·영상·데이터 단위 실행 *(스웜 전환 시 N명 병렬 워커로 확장)* |

### B. 독립 레드팀 2단계 (Zero-Trust 문제점 도출 · 상호 견제 감사)
| 구분 | 직책 | 핵심 역할 및 권한 |
| :---: | :--- | :--- |
| **지휘** | **감사팀장 (Red Team Lead AI)** | 실무 결과물을 **Zero-Trust(결함 가정)** 관점에서 비판 검증·문제점 도출·반려권 행사 · 본부장님 직보 감사 리포트 발행 |
| **실행** | **감사팀원 (Red Team Auditors AI)** | 누락·거짓 완료·덮어쓰기·저작권/보안·경로/수치 오류 실측 감사 *(스웜 전환 시 M명 병렬 감사관으로 확장)* |

> **불변 승인 흐름**:  
> **`[실무팀 제안(총괄팀장·대장장이·에이전트)] ➔ [독립 레드팀(감사팀장·감사팀원) 문제점 도출/반려] ➔ [보완] ➔ [본부장님 최종 재가]`**

---

## 2. 별개 모듈 `/zz05swarm` (`/zzswarm` · `/zz병렬작업`)과의 선택 연동

`/zz05swarm`은 `/zz03twinteam`과 완전히 별개의 독립 병렬작업 명령어이다.  
트윈팀이 현재 업무를 관리·감독하다가 **병렬 처리 시 속도와 품질을 동시에 높일 수 있는 독립 공정**이 식별되면, 별도 모듈 **`/zz05swarm` (`=/zzswarm` · `/zz병렬작업`)**을 호출해 해당 공정만 선택적으로 병렬 병행한다.

```text
[S1 직렬] 본부장님 [0]_아이디어 발의 및 목표 확정
   ↓
[S2 직렬] 총괄팀장 작업 분해 ➔ 대장장이(공장장) 공정·샤딩(Shard) 주조
   ↓
[P1 병렬] 에이전트 워커 N명 동시 팬아웃(Fan-out) 실행 (독립 단위 병렬 처리)
   ↓
[S3 직렬] 대장장이(공장장) 산출물 취합(Fan-in) 및 1차 통합 정합성 검증
   ↓
[P2 병렬] 독립 레드팀(감사팀장 총괄 + 감사팀원 M명) 교차 Zero-Trust 감사
   ↓
[S4 직렬] 결함 보완(반려 시) ➔ 총괄팀장 종합 상신 ➔ 본부장님 최종 재가 / "개발완료" 선포
```

---

## 3. 호출 즉시 실행 프로토콜

```powershell
# 1) AX-TWIN 사령부 기동: 작업 폴더 자동 진단 & 정규/스웜 모드 브리핑
python "<본_스킬폴더>\scripts\zztwinteam_engine.py" brief --dir "<현재_작업폴더>"

# 2) 직병렬 복합작업체계(/zzswarm) 편성표 산출
python "<본_스킬폴더>\scripts\zztwinteam_engine.py" plan --dir "<현재_작업폴더>" --mode swarm --workers 4 --auditors 2 --task "<목표>"

# 3) 독립 레드팀 Zero-Trust 문제점 도출·감사 게이트 가동
python "<본_스킬폴더>\scripts\zztwinteam_engine.py" redteam --dir "<현재_작업폴더>" --target "<감사대상>"

# 4) 제조 단계([0]_IDEA ~ [7]_자산화) 스테이지-게이트 통과 조건 조회
python "<본_스킬폴더>\scripts\zztwinteam_engine.py" gate --stage 3

# 5) conversation/[001]~[999] 무손실 원문 아카이빙 (덮어쓰기 0%)
python "<본_스킬폴더>\scripts\zztwinteam_engine.py" archive --dir "<현재_작업폴더>" --title "<제목>"
```

---

## 4. 5대 통합 불변 헌법
1. **본부장님 절대 주권**: `[0]_아이디어` 단독 발의 · 전 단계 최종의사결정 · `[6]_VERIFY` 후 "개발완료" 단독 선포.
2. **아기호랑이 임계점 (`[3]_MVP`)**: `[0]~[2]` 밀가루 반죽 탐색 vs **`[3]_MVP` 이후 양산(`MASS`) 직결 0-Error 정밀 공학**.
3. **Zero-Trust 레드팀 상호 견제**: 실무팀 자가 채점 금지 — 감사팀장·감사팀원 실측 검증 통과 필수.
4. **무손실·무덮어쓰기**: `[001]~[999]` 채번 절대 덮어쓰기 금지(`/zz01basecamp` 연동) · `conversation/` 원문 100% 보존.
5. **경제성 & 3중 영구 자산화**: `/zzopensource` `$0.00` 원칙 · `[7]_자산화` 시 **로컬 SSD + TigerDB(Supabase) + 구글드라이브 20TB** 3중 저장.

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (json·datetime·pathlib)` | **PSF License (Permissive)** | 정규 4단계 + 독립 레드팀 2단계 문답 감시·품질 오케스트레이션 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz트윈팀_적용기법` (APPLIED_TECH_SBOM.md)](../../zz03twinteam/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 03 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [03] `/zz03twinteam` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 03 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-03-001"
> ```
