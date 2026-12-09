---
name: ts01_007_zz_nextstory_sequel
description: "TigerSYSTEM 실전 확정 스킬 [ts01_007] (TigerSTUDIO > ts01_video / 영상) 속편연장_스토리생성 (v1.1). 기존 쇼츠·영상의 디지털 DNA 역공학 및 캐릭터·톤 일관성을 유지한 속편·길이 연장 자동 양산 엔진 (vf10) 별칭: /zz속편연장, 호출: /zz속편연장 또는 /zzrecall[ts01_007] 또는 /zzrecall[ts01*]"
---

# [ts01_007] 속편연장_스토리생성 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts01_video (영상)` ➔ `[....1] ts01_007`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts01_007_zz_nextstory_sequel/`  
> **단축 슬래시 별칭**: `/zz속편연장`  
> **단일 호출**: `/zzrecall[ts01_007]`  
> **분야 일괄 호출**: `/zzrecall[ts01*]`  
> **진화·사례 추가**: `/zzassetization[ts01_007]`  
> **핵심 요약**: 기존 쇼츠·영상의 디지털 DNA 역공학 및 캐릭터·톤 일관성을 유지한 속편·길이 연장 자동 양산 엔진 (vf10)  
> **태그**: 영상, 속편, 스토리연장, ShotsCLONE, vf10

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] 원작(1편)의 디지털 DNA(보이스 톤·색감 LUT·화면비·자막 스타일·캐릭터 외형)를 역공학 추출하기 전에 속편 생성을 시작하지 않는다.
- [ ] 인물 얼굴 일관성은 ArcFace 골든존(`0.74~0.84`) 기준을 준수하며, 무리한 단일 생성 대신 **40:35:25 하이브리드 샷 배합**(실사/스톡 40% + OTS/실루엣/소품 35% + I2V 인물 25%)으로 위화감을 차단한다.
- [ ] 유료 API 폭주를 방지하고 로컬 + 무료 Colab T4 + Google AI Ultra 자원을 단계적으로 배분한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 원작 DNA 역공학 & 4막 속편 기획**: 원작의 서사·톤·캐릭터 시트를 추출하고 속편 4막 구조(예: K-Space `발사 → 달전이 → 달착륙 → 화성전이`) 마스터 대본과 `scenes.json`을 작성한다.
2. **2단계 — 전 씬 포토리얼리스틱 프롬프트 마스터화**: `ALL_TEXT_PHOTOREALISTIC_PROMPT_MASTER.json/.md`로 모든 컷의 카메라·조명·인물 일관성 프롬프트를 고정한다.
3. **3단계 — 4막 멀티화자 음성 & `.ass` 자막 생성**: 파트별 오디오 생성 후 `TIMELINE_SYNC_ACCURACY_REPORT.txt`로 타이밍을 보정한다.
4. **4단계 — 하이브리드 노트북 렌더링**: `VF10_HYBRID_PIPELINE.ipynb` + 로컬 FFmpeg로 4파트 풀씬 영상 및 하이라이트를 합성한다.
5. **5단계 — 2026 LongCLONE-200 폐루프 자가치유 QC**: 미달 컷만 선별 재생성해 100% 완성본과 `FINAL_COMPLETION_REPORT.md`를 발행한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `vf10_nextStory_create_skill/src/` — 속편 4막 서사·프롬프트·오디오·비디오 통합 엔진
- `[038]_VF10_K_SPACE_HYBRID_PIPELINE.ipynb` — Colab 하이브리드 렌더링 노트북
- `[040]_ALL_TEXT_PHOTOREALISTIC_PROMPT_MASTER.json` — 전 씬 프롬프트 마스터 규격
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] 원작 대비 캐릭터 외형·보이스 톤·색감·자막 스타일이 이질감 없이 이어지는가?
- [ ] 4막 파트별 오디오·비디오·자막 싱크 정확도 리포트가 100% PASS인가?
- [ ] 하이라이트 영상과 풀마스터 영상 모두 깨진 컷·무음 진공·워터마크 잔상이 0건인가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts01_007`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
