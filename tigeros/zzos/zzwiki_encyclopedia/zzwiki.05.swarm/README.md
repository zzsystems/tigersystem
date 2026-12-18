# 📖 `/zzwiki.05.swarm` — ZZ-OS `[05]` `/zz05swarm` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.04.uriteam`](../zzwiki.04.uriteam/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.06.cmd`](../zzwiki.06.cmd/README.md)  
> [원본 SKILL.md](../../zz05swarm/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz05swarm/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.05.swarm`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [05] 공식 선택적 병렬작업 가속 엔진(/zz05swarm · /zzswarm · /zz병렬작업). /zz03twinteam(트윈팀)·/zz04uriteam(우리팀)과 완전히 별개인 독립 명령어로, 작업 중 '꼭 필요한 독립 공정만 선택하여 병렬작업'을 병행해 작업 속도와 품질을 동시에 극대화한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz05swarm`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzswarm`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz병렬작업`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz병렬작업_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzswarm <원하는 작업 내용>` 또는 `/zz병렬작업 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzswarm + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz05swarm\scripts\zzswarm_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz05swarm" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz05swarm`**
> - **영문형**: **`/zzswarm`**
> - **한글형**: **`/zz병렬작업`**
>
> **본질 (독립 전용 가속 모듈)**:  
> `/zz03twinteam`(현재 CLI 문답 지원·감독)이나 `/zz04uriteam`(상시 고정업무)과는 **완전히 별개의 독립 명령어**이다.  
> 작업 전체를 무작정 쪼개지 않고, **꼭 필요한 공정만 정밀 선별하여 병렬작업을 병행**함으로써 **작업 속도(처리량)**와 **결과 품질(독립 교차검증)**을 동시에 끌어올린다.  
> **자립 실행 엔진**: `./scripts/zzswarm_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 선택적 병렬작업 4대 원칙 (속도 + 품질 동시 극대화)

| 원칙 | 내용 |
| :--- | :--- |
| **① 선택적 분할 (Selective Parallelism)** | 선후 의존성이 있는 공정(기준선 확정·공통 규격·최종 통합)은 **직렬 유지**, 독립 분할 가능한 공정(다중 폴더/파일 생성·리서치·모듈 구현·다각도 검증)만 **병렬 선택**한다. |
| **② 무충돌 경계 (Zero Write-Overlap)** | 병렬 워커는 반드시 서로 겹치지 않는 파일/폴더 샤드(Shard)만 담당한다. (`check` 명령으로 사전 0건 검증) |
| **③ 품질 병렬 결합 (Parallel Quality Gate)** | 병렬 실행(속도) 뒤에 독립 검증 워커의 **병렬 교차검증(품질)**을 세트로 배치해 속도가 빨라져도 품질이 떨어지지 않게 방어한다. |
| **④ 규모별 최적 런타임 자동 매칭** | • **2~6개 독립 지능 작업**: `invoke_subagent` 동시 병렬 호출<br>• **7개+ 정형 다단계 팬아웃/집계**: `run_workflow` (`parallel` + `pipeline`)<br>• **로컬 CPU 파일·데이터 배치**: `zzswarm_engine.py run-local` (`ThreadPoolExecutor`) |

---

## 2. 표준 실행 흐름 (직병렬 선택 파이프라인)

```text
[Phase 1 · 직렬 준비] 공통 규격 · 입출력 계약 · 무충돌 작업 경계 확정
   ↓
[Phase 2 · 선택적 병렬 실행] 꼭 필요한 독립 공정만 워커 N개 동시 가동 (작업 속도 N배 가속)
   ↓
[Phase 3 · 병렬 교차 검증] 독립 검증관 M명이 누락·오류·품질을 동시 감사 (품질 동시 상승)
   ↓
[Phase 4 · 직렬 취합/확정] Fan-in 통합 · [001]~[999] 무결성 점검 · 최종 결과 보고
```

---

## 3. 호출 즉시 실행 프로토콜

```powershell
# 1) 현재 폴더·공정 분석 -> 직렬 유지 vs 병렬 선택 공정 자동 분류
python "<본_스킬폴더>\scripts\zzswarm_engine.py" analyze --dir "<현재_작업폴더>" --steps "요구사항 확정,모듈별 구현,교차 검증,최종 통합"

# 2) 선택적 병렬 실행·검증 편성표 산출 (예: 실행 워커 4개 + 품질 검증 2개)
python "<본_스킬폴더>\scripts\zzswarm_engine.py" plan --dir "<현재_작업폴더>" --workers 4 --verifiers 2 --goal "<작업목표>"

# 3) 병렬 워커 간 동일 파일/폴더 쓰기 충돌 사전 검증 (충돌 0건 PASS 확인)
python "<본_스킬폴더>\scripts\zzswarm_engine.py" check --assignments "w1:mvp00,mvp01;w2:mvp02,mvp03"

# 4) 로컬 CPU 독립 배치 명령 병렬 실행 (기본 dry-run -> 확인 후 --execute 추가)
python "<본_스킬폴더>\scripts\zzswarm_engine.py" run-local --dir "<현재_작업폴더>" --workers 4 --cmd "echo {name}"
```

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (concurrent.futures·threading·json)` | **PSF License (Permissive)** | 독립 공정 선택적 병렬 실행 및 결과 병합 가속 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz병렬작업_적용기법` (APPLIED_TECH_SBOM.md)](../../zz05swarm/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 05 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [05] `/zz05swarm` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 05 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-05-001"
> ```
