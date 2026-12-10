---
name: zz13xray
description: "ZZ-OS [13] 공식 저장용량 X-레이 관제 & 고갈 방지 경보 엔진(/zz13xray · /zzxray · /zz엑스레이). 작업 중 저장용량 고갈을 미연에 방지하기 위해 300GB 이하 시 시작 경고창을 띄우고, 100GB 이하로 내려오면 위험경보를 반복 발령한다. /zz10nightmode 진행 시에는 작업 전(preflight) 미리 공간을 확보하되, 일단 작업이 시작되면 팝업 차단 없이(--nightmode) 쉬지 않고 끝까지 완주하도록 보장한다."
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
