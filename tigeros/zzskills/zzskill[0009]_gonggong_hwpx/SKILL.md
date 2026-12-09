---
name: ts02_002_zz_gonggong_hwpx
description: "TigerSYSTEM 실전 확정 스킬 [ts02_002] (TigerSTUDIO > ts02_doc / 문서) 공공한글_HWPX_제어 (v1.1). 대한민국 정부·행정 표준 HWPX 무인 컴파일 및 COM 리모컨 제어 (vf11~18) 별칭: /zz공공한글, 호출: /zz공공한글 또는 /zzrecall[ts02_002] 또는 /zzrecall[ts02*]"
---

# [ts02_002] 공공한글_HWPX_제어 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts02_doc (문서)` ➔ `[....1] ts02_002`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts02_002_zz_gonggong_hwpx/`  
> **단축 슬래시 별칭**: `/zz공공한글`  
> **단일 호출**: `/zzrecall[ts02_002]`  
> **분야 일괄 호출**: `/zzrecall[ts02*]`  
> **진화·사례 추가**: `/zzassetization[ts02_002]`  
> **핵심 요약**: 대한민국 정부·행정 표준 HWPX 무인 컴파일 및 COM 리모컨 제어 (vf11~18)  
> **태그**: 문서, HWPX, 공공한글, vf11_18

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] HWPX 표 중첩 및 떠다니는 개체 깨짐을 막기 위해 모든 표·이미지에 **`TreatAsChar=1` 및 본문 폭(`139.3mm` 기준) 정밀 리사이징**을 강제한다.
- [ ] 원본 내장 이미지(`BIN0001` 등)는 Pillow 분해·클린 정제(`clean_BIN0001.png`) 후 삽입하여 배경 오염을 차단한다.
- [ ] HWPX 컴파일 후 반드시 한컴오피스/PDF 변환을 거쳐 페이지별 `VisionCheck_p01~pNN.png`로 실제 렌더링 결과를 육안 검증한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 공공서식 DNA & 스타일 규격 분석**: 원본 HWP/HWPX/PDF에서 `DNA.md`, `STYLE.md`, `DESIGN.md`를 추출해 여백·글꼴·표 셀 폭을 고정한다.
2. **2단계 — 이미지 자산 클린 분해**: 내장 바이너리 이미지를 추출·정제(`pillow_decomp.png`)하여 고해상도 클린 에셋으로 준비한다.
3. **3단계 — 무인 HWPX 컴파일 & COM 리모컨 제어**: `vf17_hwpx_clone_engine.py` / `build_gonggong_master.py`로 Zero-Drift HWPX 및 공인 DOCX/PDF를 동시 생성한다 (`HWP_REMOCON.md` 규격).
4. **4단계 — 페이지별 VisionCheck 검증**: 모든 페이지를 고해상도 PNG(`VisionCheck_p01.png`~)로 렌더링해 표 겹침·줄바꿈·여백 이탈 0건을 확인한다.
5. **5단계 — 완료 보고서 발행**: `복제완료보고서.md`와 함께 `.hwpx` + `.docx` + `.pdf` 3종 세트를 납품한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `scripts/vf17_hwpx_clone_engine.py` & `scripts/build_gonggong_master.py` — 공공한글 Zero-Drift 엔진
- `HWP_REMOCON.md` & `vf15_hwp_remocon` — 한컴 COM OLE 무인 원격 제어 모듈
- `DNA.md`, `STYLE.md`, `VERIFY.md`, `문서의기본.md` — 대한민국 행정문서 표준 규격서
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] 한컴오피스에서 `.hwpx`를 열었을 때 XML 파싱 경고나 표 겹침이 0건인가?
- [ ] `TreatAsChar=1` 및 본문 폭 초과(우측 잘림) 개체가 0건인가?
- [ ] 전 페이지 `VisionCheck_pNN.png` 육안 대조에서 원본과 1:1 레이아웃 일치가 확인되었는가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts02_002`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
