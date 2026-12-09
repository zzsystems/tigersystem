# [0025] 젠슨황_마이크로덕 — 실전 작업 사례 장부

## 사례 01. 로봇01_젠슨황로봇 — MicroDuck MD-01 실물 MVP 13공정 완결 (`[001]`~`[117]`)
- **등록 시각**: 2026-12-09T07:40:00+09:00
- **작업 폴더**: `%USERPROFILE%\TigerSYSTEM\tigerfactory\tf04_robot\로봇01_젠슨황로봇`
- **결과 경로**: `%USERPROFILE%\TigerSYSTEM\tigerfactory\tf04_robot\로봇01_젠슨황로봇\result`
- **기존 자산 연계**: `피지컬TECH.05_마이크로덕` (474개 파일 / 238.89 MB · 4대 헌법 100% PASS)
- **핵심 성과 (`/dod` 실측)**:
  - **Stage A (역공학·BOM)**: `[001]`~`[012]`, `[099]`~`[109]` — 영상 12컷 역공학, 4대축(HW/SW/MW/AI) 123종 전품목 BOM, 3단계 정전개 ERP BOM(완제품 1 ◀ 중간제품 8 ◀ 말단부품 123)
  - **Stage B~C (3D 프린팅 STL)**: `[039]`~`[056]` — `Hunyuan3D-2mv` 0원 250mm STL + `manifold3d` 1단계 전시 통목업 2종(`0.8mm` 평탄화 `74.1 cm²`) + 2단계 작동 MVP 8파트 속파내기·전자캐비티·`0.25mm` 조립핀 (**10/10 STL 100% Watertight PASS**, `816,092` 폴리곤, `677.0g` PLA, `14.1시간`)
  - **Stage D (KiCad 10 4종 PCB)**: `[057]`~`[065]` — `PCB-01` 4L 2oz 메인캐리어(`62×46mm`, 15A 서보 레일), `PCB-02` 헤드센서(`36×22mm`), `PCB-03` PowerBMS(`38×20mm`), `PCB-04` HipServoHub(`44×16mm`) — **ERC 0-Error PASS**, Gerber/Drill/STEP/PDF/3D Raytrace 완비
  - **Stage E~G (`/zzdraw` · Rhino 8 · Stitch)**: `[066]`~`[076]`, `[087]`~`[117]` — 중심선 폭발조립도, 123종 정밀 전자태그 상호연동 매트릭스, `/zzdraw` KS/ISO A3 전자도면집·PDF, Rhino 8 자동 로드/간섭검증, 바이브코딩 실습교재
  - **Stage H~M (실물제작·검증·OQC)**: `[077]`~`[086]` — 3플레이트 FDM 출력, 브레드보드 PoC 5대기능 PASS, JLCPCB 4종 IQC PASS, 15-DOF STS3215 ID(`01~15`)·중립(`2048`) 캘리브레이션, 6단계 조립·Smoke Test(`778g`), 50Hz 30,000프레임(10분) 내구 OQC 출하 승인
  - **정량 ROI (`[095]`)**: 전통 7명·182일·3.2억 원 → CEO 1명+AI·**24일**·**119만 원** (기간 **-86.8%**, 비용 **-99.6%**)

---

## 사례 02. 로봇02_수동조작_마이크로덕 — 전용 ESP32-S3 수동조종기·10대동작·오리날기 부스터·3D 시뮬레이터·Vercel 마스터 허브 (`[001]`~`[010]`)
- **등록 시각**: 2026-12-09T07:40:00+09:00
- **작업 폴더**: `%USERPROFILE%\TigerSYSTEM\tigerfactory\tf04_robot\로봇02_수동조작_마이크로덕`
- **결과 경로**: `%USERPROFILE%\TigerSYSTEM\tigerfactory\tf04_robot\로봇02_수동조작_마이크로덕\result`
- **프로덕션 라이브 URL**: `https://microduck-md01-master-hub.vercel.app` (9대 엔드포인트 전수 `HTTP 200 OK`)
- **핵심 성과 (`/dod` 실측)**:
  - `[001]` 2단계 수동조종기 WBS 마스터 로드맵 (6대 공정 DAG)
  - `[002]` 16채널·10대 기본동작(`0x01~0x0A`) + 특특특별 **오리날기 부스터(`0xFF`, 0m→6.5m 비행)** · 16-Byte 표준 프로토콜 (`0xAA55`, `50Hz`, `CRC16`, `500ms Fail-Safe`)
  - `[003]` 오프라인 3D 오리정원 수동조종 시뮬레이터 (실제 8파트 STL 탑재 · 키보드/터치/Gamepad API)
  - `[004]` ESP32-S3 전용 물리 조종기 3종 Watertight STL 팩 (상판·하판·조이스틱/부스터캡 + 매니폴드 검증 JSON)
  - `[005]` ESP32-S3 조종기 KiCad 10 PCB 제조 패키지 (ERC=0, Gerber/BOM/CPL/회로도 PDF/3D 검수시트)
  - `[006]` 실기 연동 펌웨어 팩 (`01_esp32s3_microduck_rc_tx.ino` + `02_rk3566_microduck_rc_rx_bridge.py` `--self-test` PASS)
  - `[007]`~`[010]` `/zzdraw` KS A3 8쪽 설명도(HTML/PDF) + Google Stitch 통합 시작화면 + Vercel 프로덕션 배포 완료

---

## 향후 재활용 적용 가이드 (Cross-Robot Transfer)
- **사족보행 스턴트독 (`로봇05_쿠팡스턴트독`)** 및 신규 피지컬AI 로봇 착수 시 `/zzcallup[0025]` 호출만으로:
  1. 13공정(A~M) + 수동조종 6공정(WBS 1~6) WBS DAG 및 3단계 ERP BOM 스키마 즉시 복제
  2. `manifold3d` 0.25mm 공차 분할·속파내기 & `KiCad 10 CLI` 4L 2oz 서보전원 PCB 패턴 재사용
  3. 16-Byte `0xAA55 + CRC16 + 500ms Fail-Safe` 조종기 프로토콜·펌웨어 및 `verify_microduck_dod.py` 검증 하네스 즉시 이식
