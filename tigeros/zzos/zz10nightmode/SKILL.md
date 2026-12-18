---
name: zz10nightmode
description: "ZZ-OS [10] 공식 야간·대용량 무중단 연속작업 통합 사령부(/zz10nightmode · /zznightmode · /zz야간작업). 야간 대용량 연속작업 시 쉼 없이 끝까지 완주하는 데 필요한 제반 명령어[/zzdag(빙빙 돌지 않고 앞단계→끝단계 한 방향 완주 순서도) + /zzswarm(선택적 병렬작업) + /zzgoal(끝까지 무정지 연속진행) + PC 무중단 전원·디스크·커널 절전차단 세팅]을 한곳에 통합 집행한다. [4조1셋트: /zz10nightmode · /zznightmode · /zz야간작업 · /zz야간작업_적용기법]"
---

# /zz10nightmode (= /zznightmode · /zz야간작업) — 야간 대용량 무중단 연속작업 통합 사령부 (`v2.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz10nightmode`**
> - **영문형**: **`/zznightmode`**
> - **한글형**: **`/zz야간작업`** *(통용 키워드: `/zz야간대용량`, `/zz밤샘모드`)*
>
> **단독 책임**: 야간·밤샘 대용량 연속작업 시 PC가 잠들거나 AI가 중간에 멈추거나 빙빙 도는 사고 없이 **앞단계에서 끝까지 쉼 없이 완주**하는 데 필요한 **하드웨어 무중단 세팅 + 3대 완주 명령어(`/zzdag` · `/zzswarm` · `/zzgoal`)**를 한곳에 통합 집행한다.  
> **자립 실행 엔진**: `./scripts/zznightmode_engine.py` *(Python 표준 라이브러리 전용 · 관리자 권한 불필요 · 외부 패키지 0개)*

---

## 1. 야간 연속완주 3대 핵심 통합 명령어

| 통합 기법 | 공식 의미 및 야간 완주 역할 |
| :--- | :--- |
| **`/zzdag`** *(Directed Acyclic Graph)* | **"빙빙 도는 일(순환·무한루프) 없이, 앞 단계에서 끝 단계까지 한 방향으로 깔끔하게 완주되는 작업순서도"**. Kahn 위상정렬 알고리즘으로 착수 전 **순환(Cycle) 0건**을 수학적으로 증명하고, 직렬/병렬 실행 Wave와 Mermaid 순서도를 자동 생성한다. |
| **`/zzswarm`** *(`/zz05swarm` 연동)* | `/zzdag`에서 판별된 **동일 Wave 내 독립 공정**만 선택적으로 병렬 워커(`N`개)에 배정해 야간 처리 속도와 품질 교차검증을 동시에 극대화한다. |
| **`/zzgoal`** *(`/goal` 연동)* | 중간에 사람 개입 없이 체크포인트 기반으로 **마지막 단계(`/dod` 전수 실측 + 아침 결산 보고서)**까지 쉼 없이 연속 완주한다. *(동일 에러 3회 반복 시 헛바퀴를 끊고 결함 티켓 격리 후 잔여 Wave 계속 진행)* |

---

## 2. PC 하드웨어 무중단 7대 황금 세팅 (관리자 권한 불필요)
1. AC 전원 연결 시 절전(`standby-timeout-ac 0`) · 최대절전(`hibernate-timeout-ac 0`) · 디스크 절전(`disk-timeout-ac 0`)
2. AC 모니터만 10분 뒤 자동 꺼짐(`monitor-timeout-ac 10` — 화면 발열·전기 절약, 연산 100% 유지)
3. **`/zz13xray` 저장공간 2단계 연동**:
   - **착수 전 (`preflight --min-gb 300`)**: `C:` 여유 공간 `300 GB+` 사전 확보 점검 (부족 시 대용량 폴더 정리 후보 안내)
   - **일단 작업 시작 후 (`--nightmode`)**: 팝업·경고창으로 작업을 절대 멈추지 않고(Zero-Blocking), 비차단 로그(`xray_night_alerts.log`)만 기록하며 끝까지 무중단 완주 보장!
4. 배터리(DC) 절전 정책 안전 보존 (과방전 방지)
5. Windows 커널 절전 차단 파수꾼 (`keep-awake`: `SetThreadExecutionState`)
6. 현장 4대 함정 자동 브리핑 (AC 충전기 · 덮개 열어두기 · PowerShell 클릭 일시정지 금지 · Windows 업데이트 재부팅 보류)

---

## 3. 호출 즉시 실행 프로토콜 (원스톱 통합 기동)

```powershell
# 1) PC 야간 무중단 세팅 ON + 디스크·현장 점검 + 3대 통합 명령어 브리핑
python "<본_스킬폴더>\scripts\zznightmode_engine.py" on --dir "<현재_작업폴더>"

# 2) /zzdag + /zzswarm + /zzgoal 야간 대용량 통합 완주 계획 생성 (순환 0건 자동 증명)
python "<본_스킬폴더>\scripts\zznightmode_engine.py" plan --dir "<현재_작업폴더>" --goal "<야간목표>" --workers 4 --edges "S1_규격확정->P1_배치A,S1_규격확정->P2_배치B,P1_배치A->S2_통합검증,P2_배치B->S2_통합검증,S2_통합검증->S3_아침보고서"

# 3) /zzdag 단독 검증 (빙빙 도는 순환 Cycle 감지 시 즉시 FAIL 차단)
python "<본_스킬폴더>\scripts\zznightmode_engine.py" dag --edges "A->B,B->C,B->D,C->E,D->E"

# 4) 현재 PC 준비 상태만 비변경 점검 / 작업 완료 후 일상 절전 원상복구 / 커널 절전 차단 파수꾼
python "<본_스킬폴더>\scripts\zznightmode_engine.py" status --dir "<현재_작업폴더>"
python "<본_스킬폴더>\scripts\zznightmode_engine.py" off
python "<본_스킬폴더>\scripts\zznightmode_engine.py" keep-awake --minutes 480
```

---

## 4. 절대 금지선 (Rule)
- 순환(Cycle)이 감지된 작업순서도로는 절대 야간 연속작업을 개시하지 않는다 (`dag` 0-Cycle PASS 필수).
- 배터리(DC) 절전 설정은 임의로 해제하지 않으며, 아침 작업 완료 시 `/zz10nightmode 해제`(`off`)로 일상 절전 복구를 안내한다.
- 모든 야간 산출물은 `result/[001]~[999]` 순차 채번(덮어쓰기 0%)으로 저장하고 아침 최종 보고서를 남긴다.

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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz10nightmode`** (번호형) · **`/zznightmode`** (영문형) · **`/zz야간작업`** (한글형) · **`/zz야간작업_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz야간작업_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
