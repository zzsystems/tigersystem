# [tf02_001] 목요일402_피지컬자동화 — 고급사례 장부 (Golden Cases)

> 무거운 최종 과실(동영상·대용량 파일)은 `result/` 또는 원래 작업 폴더에 두고,  
> 이 문서에는 **1줄 목차 + 사례별 상세 카드(성과 요약 · URL · 기존 작업 폴더 · 2단계 폴더 계층구조 스냅샷)**를 자동 누적합니다.

## 전체 고급사례 목차
| 코드 | 날짜 | TigerID | 사례명 | 핵심 돌파구 | 버전 | 결과물 위치 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| c001 | 2026-12-07 | tf02_001 | MOTHER402_03 전동자동차 | 회로 BOM + 펌웨어 + 13대 빵판 결선 원칙 1체형 검증 프로세스 | v1.0 | `%USERPROFILE%\TigerSYSTEM\TigerFACTORY\tf02_physical\legacy_115_mother402_03\result` |
| c002 | 2026-12-07 | tf02_001 | MOTHER402_04 블루투스도어락 | 회로 BOM + 펌웨어 + 13대 빵판 결선 원칙 1체형 검증 프로세스 | v1.0 | `%USERPROFILE%\TigerSYSTEM\TigerFACTORY\tf02_physical\legacy_116_mother402_04\result` |
| c003 | 2026-12-07 | tf02_001 | MOTHER402_03 전동자동차 | 회로 BOM + 펌웨어 + 13대 빵판 결선 원칙 1체형 검증 프로세스 | v1.0 | `%USERPROFILE%\TigerSYSTEM\TigerFACTORY\tf02_physical\legacy_117_mother402_03\result` |

---

## 고급사례 상세 카드

### [c001] MOTHER402_03 전동자동차 (2026-12-07 · tf02_001 v1.0)
- **결과물 위치 (`result`)**: `%USERPROFILE%\TigerSYSTEM\TigerFACTORY\tf02_physical\legacy_115_mother402_03\result`
- **기존 작업 폴더**: `%USERPROFILE%\TigerSYSTEM\TigerFACTORY\tf02_physical\legacy_115_mother402_03`
- **성과 요약**: 1년치 실전 레거시 발굴·이식 (65.5 MB, 48개 파일)
- **핵심 기법 / 돌파구**: 회로 BOM + 펌웨어 + 13대 빵판 결선 원칙 1체형 검증 프로세스
- **결과물 폴더 계층구조 (자동 스냅샷)**:
```text
result/
├── [001]_esp32_battery_monitor_wokwi/
│   ├── build/
│   ├── [001]_esp32_battery_monitor_wokwi.ino
│   ├── diagram.json
│   ├── libraries.txt
│   ├── scenario_test.yaml
│   ├── sim_serial.log
│   └── wokwi.toml
├── [002]_esp32_battery_monitor_real/
│   ├── build/
│   └── [002]_esp32_battery_monitor_real.ino
├── [003]_ESP32_브레드보드_결선도.svg
├── [004]_ESP32_브레드보드_결선도.png
├── [005]_Wokwi_OLED_정상주행_75pct.png
├── [006]_Wokwi_OLED_저전압경고_15pct.png
... (외 11개 항목 생략)
```
- **작업 폴더 계층구조 (자동 스냅샷)**:
```text
legacy_115_mother402_03/
├── conversation/
│   └── CONVERSATION_TOTAL.md
├── prompt/
├── result/
│   ├── [001]_esp32_battery_monitor_wokwi/
│   ├── [002]_esp32_battery_monitor_real/
│   ├── [003]_ESP32_브레드보드_결선도.svg
│   ├── [004]_ESP32_브레드보드_결선도.png
│   ├── [005]_Wokwi_OLED_정상주행_75pct.png
│   ├── [006]_Wokwi_OLED_저전압경고_15pct.png
│   ├── [007]_Wokwi_OLED_SW_eFuse_트립차단.png
│   ├── [008]_Wokwi_시뮬레이션_1차검증_성적서.md
│   ├── [009]_ESP32_실물핀배치_정밀결선도.svg
│   ├── [010]_ESP32_실물핀배치_정밀결선도.png
│   ├── [011]_실물ESP32_원클릭_업로드및검증.ps1
... (외 9개 항목 생략)
```

### [c002] MOTHER402_04 블루투스도어락 (2026-12-07 · tf02_001 v1.0)
- **결과물 위치 (`result`)**: `%USERPROFILE%\TigerSYSTEM\TigerFACTORY\tf02_physical\legacy_116_mother402_04\result`
- **기존 작업 폴더**: `%USERPROFILE%\TigerSYSTEM\TigerFACTORY\tf02_physical\legacy_116_mother402_04`
- **성과 요약**: 1년치 실전 레거시 발굴·이식 (10.7 MB, 102개 파일)
- **핵심 기법 / 돌파구**: 회로 BOM + 펌웨어 + 13대 빵판 결선 원칙 1체형 검증 프로세스
- **결과물 폴더 계층구조 (자동 스냅샷)**:
```text
result/
├── [001]_bluetooth_doorlock_mvp/
│   ├── build/
│   ├── doorlock_mvp/
│   ├── diagram.json
│   ├── scenario.yaml
│   └── wokwi.toml
├── [008]_elderly_assist_doorlock_mvp/
│   ├── build/
│   ├── elderly_doorlock_mvp/
│   ├── diagram.json
│   ├── scenario.yaml
│   └── wokwi.toml
├── [011]_node_a_bed_sensor_tx/
│   ├── bed_sensor_tx/
│   ├── build/
... (외 30개 항목 생략)
```
- **작업 폴더 계층구조 (자동 스냅샷)**:
```text
legacy_116_mother402_04/
├── conversation/
│   └── CONVERSATION_TOTAL.md
├── prompt/
├── result/
│   ├── [001]_bluetooth_doorlock_mvp/
│   ├── [008]_elderly_assist_doorlock_mvp/
│   ├── [011]_node_a_bed_sensor_tx/
│   ├── [012]_node_b_door_actuator_rx/
│   ├── [016]_node_a_bed_tx_clean/
│   ├── [017]_node_b_door_rx_clean/
│   ├── [020]_final_smartphone_doorlock_mvp/
│   ├── [023]_mvp_bt_appinventor_doorlock/
│   ├── [026]_live_app_wokwi_bridge/
│   ├── [002]_wokwi_simulation_serial_log.txt
│   ├── [003]_breadboard_wiring_and_upload_guide.md
... (외 22개 항목 생략)
```

### [c003] MOTHER402_03 전동자동차 (2026-12-07 · tf02_001 v1.0)
- **결과물 위치 (`result`)**: `%USERPROFILE%\TigerSYSTEM\TigerFACTORY\tf02_physical\legacy_117_mother402_03\result`
- **기존 작업 폴더**: `%USERPROFILE%\TigerSYSTEM\TigerFACTORY\tf02_physical\legacy_117_mother402_03`
- **성과 요약**: 1년치 실전 레거시 발굴·이식 (95.4 MB, 95개 파일)
- **핵심 기법 / 돌파구**: 회로 BOM + 펌웨어 + 13대 빵판 결선 원칙 1체형 검증 프로세스
- **결과물 폴더 계층구조 (자동 스냅샷)**:
```text
result/
├── [001]_esp32_battery_monitor_wokwi/
│   ├── build/
│   ├── [001]_esp32_battery_monitor_wokwi.ino
│   ├── diagram.json
│   ├── libraries.txt
│   ├── scenario_test.yaml
│   ├── sim_serial.log
│   └── wokwi.toml
├── [002]_esp32_battery_monitor_real/
│   ├── build/
│   └── [002]_esp32_battery_monitor_real.ino
├── [003]_ESP32_브레드보드_결선도.svg
├── [004]_ESP32_브레드보드_결선도.png
├── [005]_Wokwi_OLED_정상주행_75pct.png
├── [006]_Wokwi_OLED_저전압경고_15pct.png
... (외 11개 항목 생략)
```
- **작업 폴더 계층구조 (자동 스냅샷)**:
```text
legacy_117_mother402_03/
├── conversation/
│   └── CONVERSATION_TOTAL.md
├── prompt/
├── result/
│   ├── [001]_esp32_battery_monitor_wokwi/
│   ├── [002]_esp32_battery_monitor_real/
│   ├── [003]_ESP32_브레드보드_결선도.svg
│   ├── [004]_ESP32_브레드보드_결선도.png
│   ├── [005]_Wokwi_OLED_정상주행_75pct.png
│   ├── [006]_Wokwi_OLED_저전압경고_15pct.png
│   ├── [007]_Wokwi_OLED_SW_eFuse_트립차단.png
│   ├── [008]_Wokwi_시뮬레이션_1차검증_성적서.md
│   ├── [009]_ESP32_실물핀배치_정밀결선도.svg
│   ├── [010]_ESP32_실물핀배치_정밀결선도.png
│   ├── [011]_실물ESP32_원클릭_업로드및검증.ps1
... (외 11개 항목 생략)
```
