---
name: zzskill_0025_jensen_microduck
vault_id: "0025"
antigravity_native: true
managed_by: zzassetization
description: "[0025] 젠슨황_마이크로덕 — 젠슨황 GTC 오리로봇(MicroDuck MD-01) 실물 MVP(13공정 A~M) + 전용 ESP32-S3 수동조종기·10대동작·오리날기 부스터·3D 웹시뮬레이터·/zzdraw KS A3 설명도·Vercel 라이브 허브까지 1인 CEO+AI로 완결하는 차세대 피지컬AI 로봇 풀스택 생산·자산화 우렁각시 스킬 (공식 호출: /zzcallup[0025] = /zz우렁각시[0025], /zzskills/zzskill[0025]_젠슨황_마이크로덕, /zzrecall[0025] 호환)"
---

# [0025] 젠슨황_마이크로덕 (Antigravity 특화 피지컬AI 로봇 풀스택 우렁각시 스킬)

> **금고 번호**: `[0025]`  
> **공식 자산화 명령**: `/zzassetization[0025]_젠슨황_마이크로덕`  
> **우렁금고 브리지**: `/zzskills/zzskill[0025]_젠슨황_마이크로덕` (`%USERPROFILE%\TigerSYSTEM\tigeros\zzskills\zzskill[0025]_jensen_microduck`)  
> **공식 호출 출구**: **`/zzcallup[0025]`** (`= /zz우렁각시[0025]`, `/우렁각시[0025]`, 구 `/zzrecall[0025]` 호환)  
> **원본 실전 사례**:
> 1. `%USERPROFILE%\TigerSYSTEM\tigerfactory\tf04_robot\로봇01_젠슨황로봇` (`[001]`~`[117]` · 474파일 · 238.89MB · 13공정 A→M 완결)
> 2. `%USERPROFILE%\TigerSYSTEM\tigerfactory\tf04_robot\로봇02_수동조작_마이크로덕` (`[001]`~`[010]` · 수동조종·10동작·부스터·3D 시뮬레이터·Vercel 라이브 허브)  
> **표준 준수**: Antigravity 특화 네이티브 규격 (외부 Claude/MCP 종속 0% · 유료 API `$0.00` 기본)

---

## 1. 핵심 요약 및 정량 성과 (Benchmark)

영상 속 미래형 이족보행 반려로봇(NVIDIA GTC 젠슨황 MicroDuck MD-01)을 **단 1명의 CEO + 멀티에이전트 AI**만으로 **역공학 → 3단계 ERP BOM → $0 멀티뷰 3D 프린팅 8파트 속파내기 → KiCad 10 4종 PCB(ERC=0) → 15-DOF STS3215 서보 캘리브레이션 → 50Hz 10분 내구 OQC → 전용 ESP32-S3 16바이트 수동조종기(10대 동작 + 오리날기 부스터) → 오프라인 3D 디지털트윈 시뮬레이터 → `/zzdraw` KS/ISO A3 설명도 → Vercel 프로덕션 허브**까지 전 공정을 완결한 초격차 피지컬AI 로봇 생산 표준입니다.

| 지표 | 전통 Non-AI R&D 방식 | 젠슨황_마이크로덕 AI 풀스택 (`[0025]`) | 혁신 효과 |
| :--- | :---: | :---: | :---: |
| **투입 인력** | 전문 R&D 팀 **7명** | CEO **1명** + 멀티에이전트 AI | 인력 **-85.7%** |
| **임계 공기 (Critical Path)** | **182일** (약 6.5개월) | **24일** | 공기 **-86.8%** |
| **직접 투입 비용** | **32,000만 원** (3.2억) | **119만 원** (PLA 2.5 + PoC 21.5 + PCB 33 + 서보 62) | 비용 **-99.6%** |
| **3D 외피·속파내기 원가** | 외주 SLA/CNC 수천만 원 | **$0** (`Hunyuan3D-2mv` + `manifold3d` 8/8 Watertight) | 리스핀 **0회** |
| **PCB 설계·검증** | Altium 수동 + 2회 리스핀 | Python S-Expr + `KiCad 10 CLI` (**ERC=0**, 4종+조종기 1종) | **1회 발주 성공** |

---

## 2. 전체 공정 아키텍처 (`/graph` — 2-Phase 19-Substage DAG)

```mermaid
flowchart TD
    subgraph P1["Phase 1: 로봇01_젠슨황로봇 — 실물 MVP 13공정 (Stage A → M)"]
        direction TB
        A["Stage A: 영상 12컷 역공학<br>4대축(HW/SW/MW/AI) & 3단계 ERP BOM(1-8-123)"]
        B["Stage B: 3면 정사영 턴어라운드<br>Hunyuan3D-2mv ($0, 32.8s) 250mm STL"]
        C["Stage C: manifold3d Boolean 수술<br>1단계 통목업(0.8mm평탄) + 2단계 8파트 속파내기·0.25mm핀"]
        D["Stage D: Python S-Expr + KiCad 10 CLI<br>4종 PCB (4L 2oz 15A 메인/헤드/BMS/힙허브) ERC=0"]
        E["Stage E: /zzdraw KS/ISO A3 설명도<br>중심선 폭발도·123종 전자태그·WebGL 조립뷰어"]
        F["Stage F: 보행·비전·음성 S/W<br>MuJoCo PPO RL · Rust 50Hz · 한국어 대화 AI"]
        G["Stage G: Rhino 8 자동빌더·간섭검증<br>Google Stitch 대시보드 · 23종 자동생성기"]
        H["Stage H: 3플레이트 색상별 FDM 출력<br>677g PLA / 14h06m / 2.5만원"]
        I["Stage I: 브레드보드 PoC (21.5만원)<br>I01 5대기능 자동 셀프테스트"]
        J["Stage J: JLCPCB 4종 PCB 발주·IQC<br>Gerber/BOM/CPL 0-Error (33만원)"]
        K["Stage K: 15-DOF STS3215 서보 키팅<br>K01 ID(01~15)·중립(2048) 일괄 세팅 (62만원)"]
        L["Stage L: 6단계 디지털트윈 조립<br>L01 연속성·2단계 Smoke Test (778g)"]
        M["Stage M: Sim-to-Real 50Hz OQC<br>M01 30,000프레임(10분) 내구·IMU·배터리 PASS"]

        A --> B --> C --> D --> E
        C --> G --> H --> L
        D --> J --> L
        A --> F --> M
        I --> K --> L --> M
    end

    subgraph P2["Phase 2: 로봇02_수동조작_마이크로덕 — 수동조종·부스터·라이브허브 (WBS 1 → 6)"]
        direction TB
        W1["WBS-1: 16-Byte 표준 프로토콜<br>0xAA55·50Hz·CRC16·500ms Fail-Safe<br>10대 기본동작 + 오리날기 부스터(0xFF)"]
        W2["WBS-2: 오프라인 3D 오리정원 시뮬레이터<br>8파트 STL 탑재 · 키보드/터치/Gamepad API"]
        W3["WBS-3: ESP32-S3 물리 무선 조종기 H/W<br>3종 Watertight STL + KiCad 10 PCB(ERC=0)"]
        W4["WBS-4: 실기 송수신 펌웨어 팩<br>ESP32-S3 ESP-NOW TX + RK3566 50Hz RX 브리지"]
        W5["WBS-5: 50Hz 레이턴시·Fail-Safe 검증<br>--self-test CRC16·10동작·부스터·500ms 워치독"]
        W6["WBS-6: /zzdraw A3 8쪽 + Stitch 허브<br>Vercel 프로덕션 9대 엔드포인트 HTTP 200 배포"]

        W1 --> W2 --> W6
        W1 --> W3 --> W4 --> W5 --> W6
    end

    M --> W1
    E --> W6
```

---

## 3. 재현 실행 절차 (Antigravity Native Playbook)

신규 로봇(이족보행, 사족보행 스턴트독, 반려/교육용 피지컬AI 로봇 등)에 본 스킬(`/zzcallup[0025]`)을 소환하면 아래 **4대 트랙**을 순차·병렬 완주한다.

### Track 1. 역공학 · 3단계 ERP BOM · $0 3D 프린팅 Boolean 수술 (Stage A~C)
1. **멀티모달 역공학 & BOM 확정**:
   - 타깃 로봇 영상에서 12컷 키프레임을 추출하고, **4대 축(HW / SW / MW / AI)** 풀스택 BOM과 **3단계 정전개 ERP BOM(Lv.0 완제품 1 ◀ Lv.1 중간조립품 N ◀ Lv.2 말단부품 M)** 및 3시나리오 원가표를 CSV/HTML로 확정한다.
2. **$0 멀티뷰 3D 형상 확보**:
   - 정면·측면·후면 3면 정사영 턴어라운드 시트를 정합한 뒤 `tencent/Hunyuan3D-2mv`(또는 동급 무료 멀티뷰 3D 생성)로 기준 크기(예: 250mm) 마스터 STL을 0원으로 추출한다.
3. **Python `manifold3d` 정밀 Boolean 가공 (2-Tier STL)**:
   - **1단계(전시 통목업)**: 최하단 `0.8mm` 평탄화로 베드 접지면적 확보 (`100% Watertight`).
   - **2단계(작동 MVP 8파트)**: 간섭 `0.0mm` 계단식 분할(Stepped Anatomical Split) + 실측 전자부품 수납 캐비티(SBC·배터리·센서·배선홀) 속파내기 + **FDM 전용 `0.25mm` 공차 조립핀/소켓** 자동 생성.
   - **필수 게이트**: 전 STL `Watertight = True`, `Open Edges = 0`, `Non-Manifold = 0`.

### Track 2. KiCad 10 CLI 무인 PCB · Rhino 8 간섭검증 · `/zzdraw` KS A3 (Stage D~G)
1. **Python S-Expression + `kicad-cli` 자동 EDA**:
   - 기구 내부 캐비티 실측 치수에 1:1 맞춘 다중 보드(예: 4층 2oz 15A 서보전원 메인캐리어 + 2층 헤드센서 + BMS + 힙서보허브)를 생성하고, `kicad-cli`로 **ERC=0**, Gerber/Drill, `JLCPCB_BOM.csv`, `JLCPCB_CPL.csv`, 3D STEP, 회로도 PDF를 무인 일괄 추출한다.
   - **고전류 서보 설계 원칙**: 다축 서보 동시 기동 리셋 방지를 위해 `In1.Cu = GND 전면 동박`, `In2.Cu = +7V4_BAT 전면 동박`, 외층 `2oz` 구리 + 로직 `+5V` 독립 Buck 레귤레이터 분리.
2. **Rhino 8 자동 로드 및 전자부품 간섭 검증**:
   - `assets/rhino8_8part_mvp_autoload_inspector.py` 패턴으로 분할 STL + PCB STEP/전자블록을 레이어별 컬러 코딩하여 `0.0mm` 간섭 여부를 시각 확인한다.
3. **`/zzdraw` & `/zzdrawing` KS/ISO A3 설명도 출판**:
   - 비전공자·CEO·수강생이 1초 만에 이해할 수 있도록 3D 중심선 폭발조립도, 전 부품 정밀 전자태그 상호연동 매트릭스, 2.5D 실제 외형 도해를 담은 KS A3 전자도면집(HTML + 북마크 PDF) 및 WebGL 인터랙티브 조립 뷰어를 동시 발행한다.

### Track 3. 실물 제작 · HIL 셀프테스트 · 15-DOF 캘리브레이션 · 50Hz OQC (Stage H~M)
1. **3플레이트 색상별 FDM 네스팅 (Stage H)**: 분할 절단면 바닥 안착 배치로 서포트 70% 절감.
2. **브레드보드 PoC 5대 기능 자동 검증 (Stage I)**: `assets/I01_poc_5core_hardware_selftest.py`로 전원 레일(`5V/7.4V`), I2C 센서(`BMI270`+`VL53L5CX`), `1Mbps` 반이중 STS3215 Ping(`0xFFFF`), 비전(`IMX219`), I2S 오디오(`MAX98357A`)를 1회 검증.
3. **JLCPCB 제조파일 0-Error 감사 (Stage J)**: Gerber/BOM/CPL 전수 감사 후 1회 5세트 발주.
4. **15-DOF STS3215 ID & 중립각 캘리브레이션 (Stage K)**: `assets/K01_sts3215_15dof_id_calibrator.py`로 `ID 01~15` 및 중립 `2048` 일괄 설정·소프트 리미트 잠금.
5. **6단계 조립 & 2단계 Smoke Test (Stage L)**: `assets/L01_smoke_test_runner.py`로 전원 인가 전 쇼트 연속성 검사(`7.4V-GND > 10kΩ`, `5V-GND > 1kΩ`) 후 USB-C 로직 부팅 → 배터리 메인 스위칭 순차 통과 및 총중량(`<= 800g`) 확인.
6. **50Hz 30,000프레임(10분) 내구 OQC (Stage M)**: `assets/M01_microduck_mvp_master_runtime.py`로 이족보행 위상·IMU PID 밸런스(`±1.8°` 이내)·ToF 장애물 회피·한국어 음성 리액션·배터리 방전(`7.42V→7.08V`)·리셋 `0회` 최종 출하 판정.

### Track 4. 수동조종기 · 10대 동작 + 부스터 · 3D 시뮬레이터 · Vercel 마스터 허브 (Phase 2)
1. **16-Byte 표준 제어 패킷 (`assets/ref_rc_16ch_10action_booster_protocol.md`)**:
   - 프레임 구조: `Header(0xAA 0x55)` + `SEQ(1B)` + `ACTION_ID(1B, 0x01~0x0A)` + `JOY_X/Y(4B)` + `FLAGS(1B: bit0=BOOSTER, bit1=ESTOP, bit2=QUACK)` + `SPEED/BATT/RSV(5B)` + **`CRC-16/CCITT-FALSE(2B)`** = 정확히 `16 Bytes`.
   - **3-in-1 입력 동시 지원**: 웹/모바일 가상 조이스틱 + USB/BT Gamepad API + ESP32-S3 물리 무선 조종기(`50Hz ESP-NOW`).
   - **500ms 워치독 Fail-Safe**: 통신 두절 `500ms` 초과 또는 E-Stop 플래그 감지 시 즉시 전 관절 중립(`2048`) 안전정지·연착륙.
2. **실기 펌웨어 & 브리지 (`assets/01_esp32s3_microduck_rc_tx.ino`, `assets/02_rk3566_microduck_rc_rx_bridge.py`)**:
   - ESP32-S3 TX 펌웨어(`static_assert(sizeof == 16)`)와 RK3566 RX→STS3215 Sync-Write(`0x83`) 브리지를 1:1 매칭하고 `--self-test`로 CRC16·10대동작·부스터·500ms Fail-Safe를 자동 검증한다.
3. **오프라인 3D 디지털트윈 시뮬레이터 & Vercel 통합 배포**:
   - 실제 분할 STL을 탑재한 단일 파일 HTML 3D 시뮬레이터(10대 동작 + 특특특별 부스터 비행)와 Google Stitch 마스터 시작화면을 구성하여 Vercel 프로덕션에 배포하고 전 엔드포인트 `HTTP 200 OK`를 검증한다.

---

## 4. 절대 금지선 (Mandatory Rules)

1. **원본·순차 번호 덮어쓰기 절대 금지**: 기존 워크스페이스 `result/[001]~[999]` 산출물은 절대 덮어쓰지 않고 순차 채번으로만 추가 보존한다.
2. **비밀폐(Non-Manifold) STL 출력 금지**: 3D 프린팅용 모든 STL은 반드시 `Watertight = True`, `Open Edges = 0` 검증 통과 및 FDM 공차(`0.25mm`) 적용 후 출고한다.
3. **ERC 미검증 PCB 발주 금지**: 모든 KiCad 10 회로도는 `kicad-cli` `ERC = 0 Errors` 및 다축 서보 고전류 전원 분리(`2oz` 구리 + 독립 로직 Buck) 확인 전 발주 금지.
4. **Fail-Safe·CRC16 누락 수동조종 금지**: 무선 조종 패킷은 반드시 `CRC-16/CCITT-FALSE` 무결성 검사와 **`500ms` 신호 단절 시 전 관절 중립(`2048`) 안전정지**를 강제한다.
5. **전원 인가 전 쇼트 테스트 생략 금지**: 실물 조립 후 반드시 `7.4V-GND`·`5V-GND` 연속성/저항 검사를 통과한 뒤에만 USB-C 로직 → 배터리 메인 순으로 전원을 인가한다.
6. **외부 종속성 0% & 유료 API $0.00 원칙**: Claude 전용 문법/MCP 종속을 완전 배제하고 Antigravity 네이티브 도구 + 무료 오픈소스/로컬 파이프라인(`Hunyuan3D-2mv`, `manifold3d`, `KiCad CLI`, `Python`, `Vercel`)으로 완결한다.

---

## 5. 동봉 재활용 자산 (`assets/`) 및 `/dod` 자동 검증기

- `assets/verify_microduck_dod.py` — **통합 `/dod` 자동 검증 하네스** (`I01`·`K01`·`L01`·`M01`·`RK3566 RX --self-test` 일괄 실행 및 0-Error 판정)
- `assets/I01_poc_5core_hardware_selftest.py` — Stage I 5대 하드웨어 기능 셀프테스트 (`--sim` / `--hw`)
- `assets/K01_sts3215_15dof_id_calibrator.py` — Stage K 15-DOF Feetech STS3215 ID(`01~15`)·중립(`2048`) 캘리브레이터
- `assets/L01_smoke_test_runner.py` — Stage L 전원인가 전 쇼트 검사 & 2단계 Smoke Test 검증기
- `assets/M01_microduck_mvp_master_runtime.py` — Stage M 50Hz 30,000프레임(10분) 내구·IMU·배터리 OQC 런타임
- `assets/rhino8_8part_mvp_autoload_inspector.py` — Rhino 7/8 8파트 STL + 내부 전자부품 1:1 간섭 자동 로드 검증 스크립트
- `assets/01_esp32s3_microduck_rc_tx.ino` — ESP32-S3 전용 수동조종기 50Hz 16-Byte ESP-NOW 송신 펌웨어
- `assets/02_rk3566_microduck_rc_rx_bridge.py` — RK3566 16-Byte 수신·10동작·부스터·500ms Fail-Safe·STS3215 Sync-Write 브리지 (`--self-test` 내장)
- `assets/ref_13stage_nonai_vs_ai_benchmark.csv` — 과거 Non-AI vs AI 13공정 정량 비교 마스터 데이터
- `assets/ref_rc_16ch_10action_booster_protocol.md` — 16채널·10대동작·오리날기 부스터 프로토콜 표준 명세서
