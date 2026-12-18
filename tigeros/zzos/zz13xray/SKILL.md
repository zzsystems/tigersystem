---
name: zz13xray
description: "ZZ-OS [13] 공식 저장용량 X-레이 관제 & 고갈 방지 경보 엔진(/zz13xray · /zzxray · /zz엑스레이). 작업 중 저장용량 고갈을 미연에 방지하기 위해 300GB 이하 시 시작 경고창을 띄우고, 100GB 이하로 내려오면 위험경보를 반복 발령한다. /zz10nightmode 진행 시에는 작업 전(preflight) 미리 공간을 확보하되, 일단 작업이 시작되면 팝업 차단 없이(--nightmode) 쉬지 않고 끝까지 완주하도록 보장한다. [4조1셋트: /zz13xray · /zzxray · /zz엑스레이 · /zz엑스레이_적용기법]"
---

# /zz13xray (= /zzxray · /zz엑스레이) — 저장용량 X-레이 관제 & 고갈 방지 경보 엔진 (`v2.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz13xray`**
> - **영문형**: **`/zzxray`**
> - **한글형**: **`/zz엑스레이`**
>
> **절대 원칙**: **100% 읽기 전용(Read-Only)** — 어떠한 파일도 임의로 삭제·이동하지 않고 초고속 진단·경보·정리 후보 안내만 수행한다.  
> **자립 실행 엔진**: `./scripts/zzxray_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 4단계 저장용량 경보 & `/zz10nightmode` 무중단 연동 규격

| 상태 | 여유 공간 기준 (`C:` 기본) | 일반 주간 작업 동작 | `/zz10nightmode` 야간 작업 동작 |
| :---: | :---: | :--- | :--- |
| **`OPTIMAL`** | `>= 500 GB` | 최상 정상 (팝업 없음) | 즉시 착수 `PASS` |
| **`NORMAL`** | `300 ~ 500 GB` | 정상 (팝업 없음) | 즉시 착수 `PASS` |
| **`WARN`** | **`100 < 여유 <= 300 GB`** | **작업 시작 시 경고 팝업창 1회 발령** + 대용량 폴더 안내 | **착수 전(`preflight`)**: 미리 공간 확보 안내<br>**작업 시작 후(`--nightmode`)**: 팝업 차단 0% · 로그만 기록하며 무중단 계속 |
| **`CRITICAL`** | **`여유 <= 100 GB`** | **위험경보 반복 발령 (`watch`: 주기적 팝업 + 비프음 + 경보)** | **착수 전(`preflight`)**: 사전 공간 확보 필수 안내<br>**작업 시작 후(`--nightmode`)**: 작업 중단 없이 로그(`xray_night_alerts.log`)에 기록 후 아침 보고 |

---

## 2. 호출 즉시 실행 프로토콜

```powershell
# 1) 기본 초고속 진단 (<=300GB 시 시작 경고창 자동 발령 · <=100GB 시 위험경보)
python "<본_스킬폴더>\scripts\zzxray_engine.py" scan

# 2) 실시간 반복 위험경보 파수꾼 (100GB 이하 시 60초마다 위험경보 반복 발령)
python "<본_스킬폴더>\scripts\zzxray_engine.py" watch --interval 60

# 3) /zz10nightmode 착수 전 사전 공간 확보 점검 (300GB 미만 시 대용량 정리 후보 TOP 안내)
python "<본_스킬폴더>\scripts\zzxray_engine.py" preflight --min-gb 300

# 4) /zz10nightmode 야간 본작업 중 비차단 감시 (팝업 0% · 1초도 쉬지 않고 완주 보장)
python "<본_스킬폴더>\scripts\zzxray_engine.py" watch --interval 300 --nightmode

# 5) 주요 폴더별 대용량 점유 X-레이 정밀 진단 (읽기 전용)
python "<본_스킬폴더>\scripts\zzxray_engine.py" deep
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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz13xray`** (번호형) · **`/zzxray`** (영문형) · **`/zz엑스레이`** (한글형) · **`/zz엑스레이_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz엑스레이_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
