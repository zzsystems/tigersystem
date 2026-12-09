---
name: ts01_002_zz_arch_longform
description: "TigerSYSTEM 실전 확정 스킬 [ts01_002] (TigerSTUDIO > ts01_video / 영상) 건축롱폼_실사영상 (v1.1). 지적도·설계도 기반 건축 롱폼 실사화 영상 파이프라인 (vf71) 별칭: /zz건축롱폼, 호출: /zz건축롱폼 또는 /zzrecall[ts01_002] 또는 /zzrecall[ts01*]"
---

# [ts01_002] 건축롱폼_실사영상 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts01_video (영상)` ➔ `[....1] ts01_002`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts01_002_zz_arch_longform/`  
> **단축 슬래시 별칭**: `/zz건축롱폼`  
> **단일 호출**: `/zzrecall[ts01_002]`  
> **분야 일괄 호출**: `/zzrecall[ts01*]`  
> **진화·사례 추가**: `/zzassetization[ts01_002]`  
> **핵심 요약**: 지적도·설계도 기반 건축 롱폼 실사화 영상 파이프라인 (vf71)  
> **태그**: 영상, 롱폼, 건축, 지적도, vf71

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] 건축 실사 10단계 시퀀스(`S01` 항공뷰 → `S02` 대지분석 → `S03` AI분석 → `S04` 법규검토 → `S05` 배치도 → `S06` 평면도 → `S07` 입면도 → `S08` 조감도 → `S09` 실사렌더 → `S10` 클로징)의 논리적 순서를 생략하지 않는다.
- [ ] 60분 이상 장편 건축 영상은 반드시 15분×4파트(Part 1~4) 분할 렌더링으로 메모리·싱크 드리프트를 0초로 통제한다.
- [ ] 지적도·법규 수치(건폐율·용적률·일조권 등)는 임의 창작을 금지하고 입력 자료 근거만 사용한다.
- [ ] OpenCV/FFmpeg 경로 오류 방지를 위해 작업 폴더는 100% 영문소문자+언더바를 유지한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 지적도·대지·법규 분석**: 입력 지적도 및 설계 조건을 바탕으로 `S01~S10` 10대 핵심 비주얼 시퀀스(`*.jpg`)를 확정한다.
2. **2단계 — Zero-Token 마스터 대본 & 메타데이터 생성**: `build_004_architecture_script.py` / `build_020_60min_architecture_script.py`로 JSON·MD·TXT 대본과 `tts_clips_metadata.json`을 생성한다.
3. **3단계 — 파트별 음성·립싱크·자막 빌드**: `part_1~4` 15분 단위 음성(`.mp3`)과 `.ass`/`.srt` 자막을 생성하고, 필요 시 `audio_viseme_analyzer.py` + `colab_cloud_bridge.py`로 해설자 립싱크를 합성한다.
4. **4단계 — 파트 병합 & 하이라이트 추출**: `run_architecture_remake_pipeline.ps1`으로 4파트를 무손실 병합해 60분 풀마스터 + 5분 하이라이트 쇼케이스를 동시 산출한다.
5. **5단계 — 2026 최신화 확장**: `S08~S09` 조감도·실사 구간에 Veo 3 4K 카메라 무빙 컷을 15% 배합해 극장판 건축 프레젠테이션으로 격상한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `run_architecture_remake_pipeline.ps1` — 건축 롱폼 원클릭 파이프라인
- `build_020_60min_architecture_script.py` — 60분 4파트 대본 빌더
- `audio_viseme_analyzer.py` & `colab_cloud_bridge.py` — 음소 분석·Colab GPU 브리지
- `add_subtitles_soft.py` — 다국어/소프트·하드 자막 합성기
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] `S01~S10` 10단계 건축 비주얼이 누락 없이 순서대로 반영되었는가?
- [ ] 15분×4파트 병합 후 전체 재생시간과 음성 길이가 0.5초 이내로 일치하는가?
- [ ] 60분 풀마스터(`optimized.mp4`)와 5분 데모 하이라이트가 정상 재생되는가?
- [ ] 지적도·법규 수치가 원본 입력과 100% 일치하는가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts01_002`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
