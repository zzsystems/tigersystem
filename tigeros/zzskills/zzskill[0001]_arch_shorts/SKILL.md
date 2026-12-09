---
name: ts01_001_zz_arch_shorts
description: "TigerSYSTEM 실전 확정 스킬 [ts01_001] (TigerSTUDIO > ts01_video / 영상) 건축쇼츠_자동생산 (v1.1). 건축/역사 주제 9:16 숏폼(전주전동성당·세계의 위험한길·상암쓰레기산) 대본·음성·편집 자동화 별칭: /zz건축쇼츠, 호출: /zz건축쇼츠 또는 /zzrecall[ts01_001] 또는 /zzrecall[ts01*]"
---

# [ts01_001] 건축쇼츠_자동생산 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts01_video (영상)` ➔ `[....1] ts01_001`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts01_001_zz_arch_shorts/`  
> **단축 슬래시 별칭**: `/zz건축쇼츠`  
> **단일 호출**: `/zzrecall[ts01_001]`  
> **분야 일괄 호출**: `/zzrecall[ts01*]`  
> **진화·사례 추가**: `/zzassetization[ts01_001]`  
> **핵심 요약**: 건축/역사 주제 9:16 숏폼(전주전동성당·세계의 위험한길·상암쓰레기산) 대본·음성·편집 자동화  
> **태그**: 영상, 쇼츠, 건축, vf61_65

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] 원본 보이스 DNA 역공학(`[001]_VOICE_DNA_REVERSE_ENGINEERING.md`) 없이 임의 성우로 직행하지 않는다.
- [ ] 첫 3초 훅(Hooking) 자막 및 9:16(1080x1920) 스마트 센터링 안전영역을 침범하지 않는다.
- [ ] 자막은 `.ass` 시네마틱 포맷으로 생성하고 화자 라벨(`[해설]:` 등)이 화면에 노출되지 않게 100% 제거한다.
- [ ] BGM은 나레이션 구간에서 -12dB 이하로 오토더킹하여 음성 명료도를 최우선 확보한다.
- [ ] 최종 산출물 경로(`result/[NNN]_...`)는 절대 덮어쓰지 않고 순차 번호로 보존한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 보이스 DNA & 페르소나 확정**: 대상 주제(건축·역사·성지 등)에 맞춰 성우 톤(`VOICE_DNA`, 예: `VOICE_SACRED_NARRATOR_PERSONA`)을 고정한다.
2. **2단계 — 듀얼 마스터 대본 작성**: 숏폼(60초~3분)과 풀버전(6~15분) 대본을 `build_master_script.py` 규격(`.md` + `.txt`)으로 동시 작성한다.
3. **3단계 — 실사·고증 이미지 수집 & 음성 합성**: 실제 현장 사진(`download_*_real_photos.py`)과 고품질 TTS 음성을 생성하고 `STEP1_VOICE_CLONING_COMPLETION_REPORT.md`로 검수한다.
4. **4단계 — `.ass` 자막 생성 & 풀씬 렌더링**: `generate_cinematic_subtitles.py`로 타이밍을 맞춘 뒤 `render_fullscene_remake.py`(FFmpeg)로 숏폼·풀버전 마스터 MP4를 동시 컴파일한다.
5. **5단계 — 2026 최신화 확장**: 필요 시 Colab T4(LivePortrait/MuseTalk) 및 Veo 3 15% 하이브리드 컷을 접목해 실사 복원 품질을 극대화한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `build_master_script.py` — 숏폼/풀버전 마스터 대본 생성기
- `generate_cinematic_subtitles.py` — `.ass` 시네마틱 자막 타이밍 빌더
- `render_fullscene_remake.py` — FFmpeg 풀씬 합성 및 오토더킹 렌더러
- `download_*_real_photos.py` — 실제 건축물 고증 사진 수집기
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] 해상도 1080x1920(9:16 숏폼) 또는 1920x1080(풀버전) 및 FPS가 오차 없이 일치하는가?
- [ ] 자막(`.ass`)에 화자 라벨·오탈자·화면 밖 잘림이 0건인가?
- [ ] 오디오 클리핑(0dBFS 초과) 및 무음 진공 구간이 없고 BGM 오토더킹(-12dB)이 적용되었는가?
- [ ] 원본·대본·음성·자막·최종 MP4 및 `STEP1/STEP2` 완료 보고서가 순차 번호로 저장되었는가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts01_001`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
