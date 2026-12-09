---
name: ts01_003_zz_lipsync_motion
description: "TigerSYSTEM 실전 확정 스킬 [ts01_003] (TigerSTUDIO > ts01_video / 영상) 입동작_립싱크엔진 (v1.1). 음소-입모양 정밀 동기화 및 표정·안면 모션 합성 기술 (vf51) 별칭: /zz입동작, 호출: /zz입동작 또는 /zzrecall[ts01_003] 또는 /zzrecall[ts01*]"
---

# [ts01_003] 입동작_립싱크엔진 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts01_video (영상)` ➔ `[....1] ts01_003`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts01_003_zz_lipsync_motion/`  
> **단축 슬래시 별칭**: `/zz입동작`  
> **단일 호출**: `/zzrecall[ts01_003]`  
> **분야 일괄 호출**: `/zzrecall[ts01*]`  
> **진화·사례 추가**: `/zzassetization[ts01_003]`  
> **핵심 요약**: 음소-입모양 정밀 동기화 및 표정·안면 모션 합성 기술 (vf51)  
> **태그**: 영상, 입동작, 립싱크, vf51

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] 오디오 음소(Viseme) 분석(`audio_viseme_analyzer.py`) 없이 단순 랜덤 입열림 애니메이션을 적용하지 않는다.
- [ ] 유료 API 낭비를 금지하고 `$0 무료 Colab T4 GPU(MuseTalk 1.5 / LivePortrait)` 우선, 로컬 CPU(`run_local_lipsync.ps1`)는 폴백으로 운용한다.
- [ ] 속마음 독백 구간에서는 입술 폐쇄 락(Lip-Close Lock)을 강제해 화자 혼동을 원천 차단한다.
- [ ] Colab 패키징·언패킹 시 경로는 반드시 영문소문자+언더바를 사용해 Linux UTF-8 깨짐을 0%로 막는다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 오디오 음소·구간 정밀 분석**: `audio_viseme_analyzer.py`로 발화 구간과 음소 타이밍(`test_viseme.json`)을 추출한다.
2. **2단계 — Colab 패키징 (`run_colab_pack.ps1`)**: 인물 기준 이미지·오디오·실행 노트북(`.ipynb`)을 경량 번들로 묶어 Colab T4 GPU에 투입한다.
3. **3단계 — GPU 립싱크 & 표정 합성**: Colab에서 MuseTalk 1.5(입모양 1:1) + LivePortrait(눈깜빡임·미세 표정 지터)을 구동한다.
4. **4단계 — 회수 & 후처리 (`run_colab_unpack.ps1`)**: 생성된 클립을 로컬로 회수하고 `add_subtitles_soft.py`로 자막 및 최종 마스터 MP4를 완성한다.
5. **5단계 — 오프라인 긴급 폴백**: GPU 사용 불가 시 `run_local_lipsync.ps1`으로 로컬 토킹 아바타를 즉시 생성한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `src/audio_viseme_analyzer.py` — 음소-입모양(Viseme) 타이밍 분석기
- `command/run_colab_pack.ps1` & `run_colab_unpack.ps1` — Colab T4 입출력 브리지
- `command/run_local_lipsync.ps1` — 로컬 CPU 폴백 립싱크 실행기
- `*.ipynb` — Colab T4 MuseTalk/LivePortrait 원클릭 노트북
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] 음성 발화 시작·종료 시점과 입술 개폐 오차가 ±40ms 이내인가?
- [ ] 얼굴 정체성(ArcFace 유사도) 및 목·어깨 경계선에 워핑 깨짐이 없는가?
- [ ] 속마음/무음 구간에서 입이 쓸데없이 움직이지 않는가?
- [ ] 최종 MP4 재생 시 프레임 드랍 및 음향 싱크 밀림이 0건인가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts01_003`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
