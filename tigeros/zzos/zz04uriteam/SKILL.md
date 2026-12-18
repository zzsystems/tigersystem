---
name: zz04uriteam
description: "ZZ-OS [04] 공식 우리팀(/zz04uriteam · /zzuriteam · /zz우리팀). 현재 CLI 문답 작업(/zz03twinteam)과 무관하게 '미리 정한 복수의 업무를 정해진 규칙에 맞게 수행'하는 독립 고정업무 팀 [(1)아침 일과 (2)저녁 결산 (3)외부 API 반복업무 (4)수시 돌발업무 (5)행사·연락·이벤트]. [4조1셋트: /zz04uriteam · /zzuriteam · /zz우리팀 · /zz우리팀_적용기법]"
---

# /zz04uriteam (= /zzuriteam · /zz우리팀) — 상시 고정업무 · 비서/관제 전담팀 (`v1.0`)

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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz04uriteam" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz04uriteam`** (번호형) · **`/zzuriteam`** (영문형) · **`/zz우리팀`** (한글형) · **`/zz우리팀_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz우리팀_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
