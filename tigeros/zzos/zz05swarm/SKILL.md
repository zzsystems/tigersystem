---
name: zz05swarm
description: "ZZ-OS [05] 공식 선택적 병렬작업 가속 엔진(/zz05swarm · /zzswarm · /zz병렬작업). /zz03twinteam(트윈팀)·/zz04uriteam(우리팀)과 완전히 별개인 독립 명령어로, 작업 중 '꼭 필요한 독립 공정만 선택하여 병렬작업'을 병행해 작업 속도와 품질을 동시에 극대화한다. [4조1셋트: /zz05swarm · /zzswarm · /zz병렬작업 · /zz병렬작업_적용기법]"
---

# /zz05swarm (= /zzswarm · /zz병렬작업) — 선택적 병렬작업 가속 & 품질 동시 향상 엔진 (`v1.0`)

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

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource 동등·초월 품질 규격
- **적용 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`) — **단독·합동 실행 완전 호환**
- **동등·초월 품질 보증 (`G1 · SOTA ≥ Parity`)**: 저품질 타협 `0%` — 상용·기존 도구 대비 **동등 또는 동등 이상(`≥100%`)의 기술·모델·성능·출력 품질**을 기본 기준선으로 유지한다.
- **비용 `$0`·토큰 최소화 (`G2 · Open-Source First`)**: 유료 API 강제 락인 `0%` — 허용적(Permissive) SOTA 오픈소스와 로컬·결정론 스크립트 오프로드(`85~100%`)를 최우선 적용한다. *(유료 에셋은 기본 `$0` 버전을 훼손하지 않는 선택적 플러그인 슬롯으로만 분리)*
- **불법복제·도용 시비 `0%` (`G3 · Clean-Room 5중 방어`)**:
  1. 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋·비공개 프롬프트 복제 **`0건`**
  2. 공개 표준(`W3C`·`ISO`·`POSIX`·`SPDX`) 및 기능 명세로부터 **100% Clean-Room 독자 설계·구현**
  3. 상업·교육·재배포 허용 **Permissive 라이선스(`MIT`·`Apache-2.0`·`BSD`·`PSF`·`ISC`·`OFL`)** 전용 채택
  4. 강제 전파형 Copyleft(`GPL`/`AGPL`) 핵심 본체 미혼입 *(필요 시 외부 CLI 프로세스 호출로 완전 격리)*
  5. 본 모듈의 [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md) 및 아래 원커맨드 실측 감사로 언제든 법적 무결성 즉시 입증:
     ```powershell
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz05swarm" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz05swarm`** (번호형) · **`/zzswarm`** (영문형) · **`/zz병렬작업`** (한글형) · **`/zz병렬작업_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz병렬작업_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
