---
name: zznightmode
description: "2시간 동영상 다중 동시 복제·대규모 AI 배치·20TB 클라우드 동기화 등 야간·밤샘 대용량 연속작업 시 PC가 절전·최대절전·디스크 대기로 중단되지 않도록 7대 무중단 팩토리 세팅(AC 절전 0분·최대절전 0분·디스크 0분·화면 절약·C: 여유 사전 점검·현장 체크리스트)을 1초 만에 적용하고, 필요 시 일상 절전 모드로 원상복구하는 ZZ-OS 공식 스킬(/zznightmode). '/zznightmode', 'zznightmode', '/zz야간대용량', '/zz대용량연속작업', '/zz밤샘모드' 호출 시 100% 자동 가동한다."
---

# /zznightmode — 야간·밤샘 무중단 대용량 팩토리 모드

> **공식 슬래시 명령**: `/zznightmode` *(별칭: `/zz야간대용량`, `/zz대용량연속작업`, `/zznightmode 해제`)*  
> **실행 엔진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_heavy_mode.py`  
> **PowerShell 단축기**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\zzheavy.ps1`  
> **배포 호환성**: 관리자 권한 불필요 · 외부 패키지 0개(Python 표준 라이브러리 전용) → 수강생·동료 PC에 그대로 배포 가능!

---

## 1. 야간 대용량 연속작업 7대 황금 세팅
1. **전원 연결 시 절전(Standby) `0분`** (`standby-timeout-ac 0`): 30분 뒤 PC가 잠들어 밤샘 작업이 멈추는 사고 차단
2. **전원 연결 시 최대절전(Hibernate) `0분`** (`hibernate-timeout-ac 0`): 절전만 껐다가 3시간 뒤 최대절전으로 꺼져버리는 노트북 함정 차단
3. **디스크 절전(Disk Idle) `0분`** (`disk-timeout-ac 0`): 장시간 영상 렌더링·대용량 파일 복사 중 SSD/HDD 대기 진입 끊김 방지
4. **모니터만 10분 뒤 자동 끄기** (`monitor-timeout-ac 10`): 화면 발열·전기는 아끼고 내부 CPU/GPU/디스크 작업은 100% 유지
5. **`C:` 여유공간 사전 자동 검증**: 2시간 영상 다중 작업 전 디스크 풀 폭발 방지 (권장 300 GB+ / 최소 80 GB+)
6. **배터리 모드(DC) 안전 보존**: 충전기 뽑았을 때의 배터리 절전 정책은 건드리지 않음
7. **현장 4대 함정 자동 브리핑**: ① AC 충전기 연결 확인 ② 노트북 덮개 열어두기 ③ PowerShell 창 클릭(QuickEdit 일시정지) 금지 ④ Windows 업데이트 자동 재부팅 보류 확인

---

## 2. 실행 절차 (SOP)

### 모드 1: 야간 대용량 무중단 모드 켜기 (`/zznightmode`) — 기본값
```powershell
python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_heavy_mode.py on
```

### 모드 2: 현재 PC 준비 상태만 점검 (`/zznightmode 상태`)
```powershell
python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_heavy_mode.py status
```

### 모드 3: 일상 절전 모드(30분)로 원상복구 (`/zznightmode 해제`)
```powershell
python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_heavy_mode.py off
```

### 모드 4: 커널 절전 차단 파수꾼 (`/zznightmode 감시`)
```powershell
python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_heavy_mode.py keep-awake
```

---

## 3. 절대 금지선 (Rule)
- 배터리 전원(DC) 설정은 임의로 무제한 해제하지 않는다 (과방전 방지).
- 작업 중 강제 재부팅이나 실행 중인 다른 프로세스를 건드리지 않는다.
