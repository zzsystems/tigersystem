---
name: ts01_005_zz_multi_voice
description: "TigerSYSTEM 실전 확정 스킬 [ts01_005] (TigerSTUDIO > ts01_video / 영상) 멀티보이스_성우시스템 (v1.1). 등장인물별 불변 보이스 프로필 및 감정·호흡 변조 시스템 (vf08) 별칭: /zz보이스, 호출: /zz보이스 또는 /zzrecall[ts01_005] 또는 /zzrecall[ts01*]"
---

# [ts01_005] 멀티보이스_성우시스템 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts01_video (영상)` ➔ `[....1] ts01_005`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts01_005_zz_multi_voice/`  
> **단축 슬래시 별칭**: `/zz보이스`  
> **단일 호출**: `/zzrecall[ts01_005]`  
> **분야 일괄 호출**: `/zzrecall[ts01*]`  
> **진화·사례 추가**: `/zzassetization[ts01_005]`  
> **핵심 요약**: 등장인물별 불변 보이스 프로필 및 감정·호흡 변조 시스템 (vf08)  
> **태그**: 영상, 보이스, TTS, 더빙, vf08

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] 등장인물별 고정 성우 프로필(`VOICE_CHARACTER_ROSTER_10.md`)을 중간에 무단 변경하지 않는다 (1인 1음색 불변 원칙).
- [ ] 장편(1~2시간) 오디오는 반드시 30분 단위 4파트(`part_1~4`)로 샤딩 생성하여 속도 드리프트와 API 타임아웃을 차단한다.
- [ ] 호흡·감정 변조(피치·속도·쉼표) 적용 시 음질 깨짐이나 기계음 노이즈가 발생하지 않도록 기준 파라미터 범위 내에서만 조정한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 보이스 DNA & 10인 로스터 매핑**: `VOICE_BASIC_01~05_DNA.md` 및 `VOICE_CHARACTER_ROSTER_10.md`에서 배역별 불변 성우 ID·속도·피치를 확정한다.
2. **2단계 — 타임스탬프 대본 검수**: `inspect_transcript.py`로 대사 누락·화자 오타·목표 러닝타임 대비 발화 속도를 사전 계산한다.
3. **3단계 — 다중 화자 TTS 합성**: `multi_char_tts_engine.py` / `create_clone_voice.py`로 화자별 감정·호흡을 반영해 문장 단위 클립을 합성한다.
4. **4단계 — 2시간 무드리프트 마스터링**: `generate_2hour_full_audio.py`로 30분 4파트 및 통합 마스터 MP3를 생성하고 기준 타임코드와 1% 이내 오차를 검증한다.
5. **5단계 — 라우드니스 정규화**: 최종 음성 트랙을 `-14 LUFS` (Peak `-1dBTP`) 표준으로 마스터링한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `VOICE_BASIC_01~05_DNA.md` & `VOICE_MASTER_DNA.md` — 5대 기본·마스터 보이스 DNA
- `VOICE_CHARACTER_ROSTER_10.md` — 10인 다중 화자 불변 성우 로스터
- `src/multi_char_tts_engine.py` & `src/generate_2hour_full_audio.py` — 장편 멀티화자 오디오 엔진
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] 모든 등장인물이 처음부터 끝까지 동일한 성우 프로필로 유지되었는가?
- [ ] 전체 러닝타임 오차가 원본 대비 1% 이내이며 무음 끊김·중복 발화가 0건인가?
- [ ] 최종 오디오가 `-14 LUFS` / Peak `-1dBTP` 이내로 클리핑 없이 출력되었는가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts01_005`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
