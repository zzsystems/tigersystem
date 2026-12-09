# [0025] 젠슨황_마이크로덕 — `/dod` 18항목 포렌식 검증 체크리스트

## A. 역공학 · BOM · 3D 프린팅 STL (Stage A~C)
- [ ] 영상/레퍼런스 역공학 및 4대축(HW/SW/MW/AI) + 3단계 정전개 ERP BOM(Lv.0 1 ◀ Lv.1 N ◀ Lv.2 M) 확정
- [ ] 3면 정사영(Front/Side/Back) 정합 및 $0 멀티뷰 3D 마스터 STL 확보
- [ ] 1단계 전시 통목업 바닥 평탄화(`0.8mm`) 및 2단계 작동 MVP 분할·속파내기·전자캐비티 가공 완료
- [ ] 전 STL 파일 `Watertight = True`, `Open Edges = 0`, `Non-Manifold = 0` & FDM `0.25mm` 공차 핀/소켓 검증 PASS

## B. KiCad 10 PCB · Rhino 8 간섭검증 · `/zzdraw` 설명도 (Stage D~G)
- [ ] 모든 PCB(본체 4종 + 조종기 1종) `kicad-cli` `ERC = 0 Errors` 및 Gerber/Drill/BOM/CPL/STEP 출력 완료
- [ ] 다축 서보 고전류 레일(`2oz` 구리, GND/BAT 내층 동박)과 로직 `+5V` 독립 Buck 레귤레이터 분리 확인
- [ ] Rhino 8 분할 STL + PCB STEP 1:1 로드 및 기구-전자 간섭 `0.0mm` 확인
- [ ] `/zzdraw` KS/ISO A3 설명도(중심선 폭발도·전자태그 매트릭스·HTML & 북마크 PDF) 발행 완료

## C. 실물 PoC · 15-DOF 캘리브레이션 · Smoke Test · 50Hz OQC (Stage H~M)
- [ ] `I01_poc_5core_hardware_selftest.py` 5대 핵심 기능(전원/I2C/1Mbps STS3215 Ping/비전/I2S 오디오) ALL PASS
- [ ] `K01_sts3215_15dof_id_calibrator.py` 15축 ID(`01~15`)·중립(`2048`)·소프트 리미트 검증 PASS
- [ ] `L01_smoke_test_runner.py` 전원인가 전 연속성 검사(`7.4V-GND > 10kΩ`, `5V-GND > 1kΩ`) 및 총중량(`<= 800g`) PASS
- [ ] `M01_microduck_mvp_master_runtime.py` 50Hz 30,000프레임(10분) 내구 OQC·리셋 `0회` 출하 승인 PASS

## D. 수동조종기 · 10대동작·부스터 · 3D 시뮬레이터 · 배포 (Phase 2)
- [ ] 16-Byte 프로토콜(`0xAA55`, `CRC-16/CCITT-FALSE`, `50Hz`) 1:1 일치 (`ESP32-S3 TX` == `RK3566 RX`)
- [ ] `02_rk3566_microduck_rc_rx_bridge.py --self-test` CRC16·10대동작·오리날기 부스터·`500ms` Fail-Safe(`2048`) ALL PASS
- [ ] 오프라인 3D 시뮬레이터 HTML + Stitch 통합 허브 + Vercel 프로덕션 전 경로 `HTTP 200 OK`

## E. ZZ-OS 자산화 · 무결성 봉인 (Assetization DoD)
- [ ] `assets/verify_microduck_dod.py` 실행 결과 `ALL PASS (0 Errors)`
- [ ] `zz_vault.py commit 0025` SHA-256 봉인 및 `zz_vault.py audit` 전체 금고 오류 0건 PASS
- [ ] `.gemini` 4대 기둥(`OS·Skill·Rule·Asset`) 동일 번호 `[0025]` 대칭 동기화 완료
