# 📖 `/zzwiki.04.uriteam` — ZZ-OS `[04]` `/zz04uriteam` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.03.twinteam`](../zzwiki.03.twinteam/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.05.swarm`](../zzwiki.05.swarm/README.md)  
> [원본 SKILL.md](../../zz04uriteam/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz04uriteam/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.04.uriteam`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [04] 공식 우리팀(/zz04uriteam · /zzuriteam · /zz우리팀). 현재 CLI 문답 작업(/zz03twinteam)과 무관하게 '미리 정한 복수의 업무를 정해진 규칙에 맞게 수행'하는 독립 고정업무 팀 [(1)아침 일과 (2)저녁 결산 (3)외부 API 반복업무 (4)수시 돌발업무 (5)행사·연락·이벤트].

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz04uriteam`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzuriteam`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz우리팀`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz우리팀_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzuriteam <원하는 작업 내용>` 또는 `/zz우리팀 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzuriteam + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam\scripts\zzuriteam_desk.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz04uriteam`**
> - **영문형**: **`/zzuriteam`**
> - **한글형**: **`/zz우리팀`**
>
> **본질 (트윈팀과 완전히 다른 성격)**:  
> 본부장님이 지금 Antigravity CLI에서 진행 중인 문답 작업과는 **완전히 무관하게**, **미리 정한 복수의 업무를 정해진 규칙에 맞게 독립적으로 수행·정리·보고**하는 상시 고정업무 전담팀이다. (독립 장부: `%USERPROFILE%\.gemini\zzos\uriteam_desk.json`)  
> *(※ 지금 CLI 문답 과정에서 방향 이탈·이해 난해·시각적 확인 미비를 막아주는 '현재 업무 지원 디지털트윈 팀'은 **`/zz03twinteam` (`=/zztwinteam` · `/zz트윈팀`)**이다.)*  
> **자립 실행 엔진**: `./scripts/zzuriteam_desk.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 우리팀 5대 전담 고정업무 영역 (확정 구분)

| 번호 | 코드 | 전담 영역 | 핵심 수행 내용 |
| :---: | :---: | :--- | :--- |
| **(1)** | `morning` | **아침 하루일과 브리핑** | 아침에 오늘 하루 일과·핵심 일정·우선순위·체크포인트를 정리해 알려주기 |
| **(2)** | `evening` | **저녁 일일 결산 리포트** | 저녁에 오늘 진행된 일·완료 성과·미완료/내일 이월 사항을 정리해 알려주기 |
| **(3)** | `api` | **외부 API 고정 반복업무** | 외부 API·크론·자동화 파이프라인과 연동된 고정적 반복업무의 실행 결과·정상/이상 여부 보고 |
| **(4)** | `incident` | **수시 돌발업무 처리결과** | 수시로 발생한 돌발업무의 접수·처리 경과·최종 결과를 누락 없이 정리해 보고 |
| **(5)** | `event` | **각종 행사·연락·이벤트** | 각종 행사, 미팅, 중요 연락 팔로업, 기념일 및 주요 이벤트 사전·실시간 알림 |

---

## 2. 호출 즉시 실행 프로토콜

```powershell
# 0) 기본 호출: 5대 고정업무 통합 브리핑 데스크 출력
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" brief

# 1) 영역별 집중 브리핑
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" morning   # (1) 아침 하루일과
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" evening   # (2) 저녁 오늘 진행 결산
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" api       # (3) 외부 API 반복업무 결과
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" incident  # (4) 수시 돌발업무 처리결과
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" event     # (5) 행사·연락·이벤트 알림

# 2) 미리 시켜놓을 고정업무·돌발업무·이벤트 영구 등록
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" add --cat api --title "네이버/구글 알림 모니터링" --schedule "매일 08:00" --source "Webhook API"

# 3) 실행 결과·처리 결과 기록 (타임스탬프·이력 자동 누적)
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" log --id A001 --status OK --result "정상 수집 14건 · 이상 없음"

# 4) 완료·종료 항목 보관 처리 (물리 삭제 금지 · 이력 보존)
python "<본_스킬폴더>\scripts\zzuriteam_desk.py" archive --id I001
```

---

## 3. 운영 원칙 및 자동 스케줄 연동
1. **작업 공간 비간섭 원칙**: 현재 작업 중인 폴더(`mvp_test` 등)에 임시 파일을 섞지 않고, 전용 독립 장부(`%USERPROFILE%\.gemini\zzos\uriteam_desk.json`)에서 분리 관리한다.
2. **무허위(Zero-Fabrication) 보고 원칙**: 등록되거나 실제 실행된 내역만 사실 기반으로 보고하며, 미등록 영역은 빈 상태 그대로 투명하게 알린다.
3. **정기 자동 알림 확장**: 본부장님이 원하시면 Antigravity CLI의 `/schedule` (cron 데몬)과 연동해 매일 아침(예: `08:30`) `(1) 아침 브리핑`, 매일 저녁(예: `18:30`) `(2) 저녁 결산`, 주기적 `(3) 외부 API` 점검을 자동 알림으로 상설 가동할 수 있다.

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (json·datetime·pathlib)` | **PSF License (Permissive)** | 5대 독립 고정업무(아침·저녁·API·돌발·행사) 규칙 기반 실행 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz우리팀_적용기법` (APPLIED_TECH_SBOM.md)](../../zz04uriteam/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 04 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [04] `/zz04uriteam` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 04 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-04-001"
> ```
