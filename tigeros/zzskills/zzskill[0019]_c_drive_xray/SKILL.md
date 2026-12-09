---
name: zzxray
description: "C: 드라이브 속성(전체·사용·즉시 여유·DriveFS 대기 캐시·실질 여유·500GB/300GB 신호등·연결 드라이브·20TB 포털 현황)을 0.5초 만에 신속하게 진단·보고하는 ZZ-OS 공식 저장소 관제 스킬(/zzxray). '/zzxray', 'zzxray', '/zz엑스레이', '엑스레이', 'C드라이브 여유 확인', '디스크 용량 확인' 호출 시 100% 자동 가동한다."
---

# /zzxray — C: 드라이브 공간·속성 0.5초 초고속 관제

> **공식 슬래시 명령**: `/zzxray` *(별칭: `/zz엑스레이`, `/zzxray --deep`)*  
> **실행 엔진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_xray.py`  
> **PowerShell 단축기**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\zzxray.ps1`

## 절대 규칙 (Rule)
1. **100% 읽기 전용(Read-Only)**: 어떠한 파일도 삭제·이동·수정하지 않고 오직 신속한 진단·보고만 수행한다.
2. **즉답 원칙**: 기본 `/zzxray` 호출 시 1초 이내로 결과를 출력하고 핵심 수치(즉시 여유 · DriveFS 대기 캐시 · 실질 여유 · 신호등 판정)를 간결히 보고한다.
3. **신호등 기준 (`catalog/library_policy.json` 연동)**:
   - `[GREEN 정상]`: `C:` 여유 `>= 500 GB`
   - `[YELLOW 주의]`: `C:` 여유 `300 ~ 500 GB`
   - `[RED 긴급 경고]`: `C:` 여유 `<= 300 GB`

---

## 실행 절차 (SOP)

### 모드 1: 기본 초고속 진단 (`/zzxray`) — 0.5초
```powershell
python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_xray.py
```

### 모드 2: 심층 폴더별 용량 X-레이 (`/zzxray 상세` 또는 `--deep`) — 약 10초
```powershell
python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_xray.py --deep
```

### 모드 3: 초극속 확인 (`/zzxray --no-cache-scan`) — 0.05초
```powershell
python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_xray.py --no-cache-scan
```
