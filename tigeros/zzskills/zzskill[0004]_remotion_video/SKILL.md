---
name: ts01_004_zz_remotion_video
description: "TigerSYSTEM 실전 확정 스킬 [ts01_004] (TigerSTUDIO > ts01_video / 영상) 리모션_코드영상 (v1.1). React/Remotion 기반 프로그래매틱 영상·모션그래픽 자동 렌더링 (vf14) 별칭: /zz리모션, 호출: /zz리모션 또는 /zzrecall[ts01_004] 또는 /zzrecall[ts01*]"
---

# [ts01_004] 리모션_코드영상 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerSTUDIO` ➔ `[...1] ts01_video (영상)` ➔ `[....1] ts01_004`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/ts01_004_zz_remotion_video/`  
> **단축 슬래시 별칭**: `/zz리모션`  
> **단일 호출**: `/zzrecall[ts01_004]`  
> **분야 일괄 호출**: `/zzrecall[ts01*]`  
> **진화·사례 추가**: `/zzassetization[ts01_004]`  
> **핵심 요약**: React/Remotion 기반 프로그래매틱 영상·모션그래픽 자동 렌더링 (vf14)  
> **태그**: 영상, 리모션, React, vf14

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] 하드코딩된 매직 넘버 대신 `fps`, `durationInFrames`, `width`, `height` 상수를 `Root.tsx`에서 단일 관리한다.
- [ ] 외부 원격 폰트·이미지 CDN에 무단 의존하지 않고 `public/` 로컬 정적 자산(`staticFile()`)을 사용해 오프라인 렌더링 실패를 0%로 막는다.
- [ ] 컴포넌트 변경 후 반드시 `npx remotion still` 정지 프레임 미리보기로 레이아웃·텍스트 넘침을 먼저 검증한 뒤 풀 렌더링한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 컴포지션 규격 확정**: 16:9(1920x1080) 또는 9:16(1080x1920), 30/60fps, 총 프레임 수를 `Root.tsx`에 정의한다.
2. **2단계 — 데이터 주도 씬 설계**: 대본·자막·차트 수치를 JSON props로 분리해 코드 수정 없이 무한 재사용 가능한 React/TSX 씬을 작성한다.
3. **3단계 — 스프링·이징 모션 및 오디오 동기화**: `interpolate()` / `spring()`으로 모션그래픽과 `<Audio>` 타임라인을 프레임 단위로 맞춘다.
4. **4단계 — 스틸컷 사전 검증**: 주요 키프레임을 `remotion still` PNG로 추출해 텍스트 잘림·색대비를 확인한다.
5. **5단계 — 최종 MP4 렌더링**: `npx remotion render`로 무손실 고화질 MP4를 산출하고 `result/`에 저장한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- Remotion React/TypeScript 컴포넌트 템플릿 (`src/*.tsx`)
- 내장 `.agents/skills/*` Remotion 공식 베스트 프랙티스 레퍼런스
- JSON Props 기반 자막·데이터 차트 씬 엔진
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] TypeScript 컴파일 오류(`tsc --noEmit`) 및 콘솔 런타임 에러가 0건인가?
- [ ] 키프레임 스틸컷 검증에서 텍스트 오버플로우·겹침이 0건인가?
- [ ] 최종 MP4의 해상도·FPS·오디오 싱크가 컴포지션 설정과 100% 일치하는가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`ts01_004`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
