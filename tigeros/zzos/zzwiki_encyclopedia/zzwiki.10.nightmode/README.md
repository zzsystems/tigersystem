# 📖 `/zzwiki.10.nightmode` — ZZ-OS `[10]` `/zz10nightmode` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.09.restore`](../zzwiki.09.restore/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.11.sow`](../zzwiki.11.sow/README.md)  
> [원본 SKILL.md](../../zz10nightmode/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz10nightmode/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.10.nightmode`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [10] 공식 야간·대용량 무중단 연속작업 통합 사령부(/zz10nightmode · /zznightmode · /zz야간작업). 야간 대용량 연속작업 시 쉼 없이 끝까지 완주하는 데 필요한 제반 명령어[/zzdag(빙빙 돌지 않고 앞단계→끝단계 한 방향 완주 순서도) + /zzswarm(선택적 병렬작업) + /zzgoal(끝까지 무정지 연속진행) + PC 무중단 전원·디스크·커널 절전차단 세팅]을 한곳에 통합 집행한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz10nightmode`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zznightmode`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz야간작업`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz야간작업_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zznightmode <원하는 작업 내용>` 또는 `/zz야간작업 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zznightmode + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode\scripts\zznightmode_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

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

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 + Windows powercfg` | **PSF / OS Built-in** | AC 절전·최대절전·디스크 대기 0분 무중단 세팅 및 원복 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz야간작업_적용기법` (APPLIED_TECH_SBOM.md)](../../zz10nightmode/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 10 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [10] `/zz10nightmode` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 10 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-10-001"
> ```
