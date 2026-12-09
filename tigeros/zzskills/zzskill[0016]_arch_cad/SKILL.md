---
name: tf01_001_zz_arch_cad
description: "TigerSYSTEM 실전 확정 스킬 [tf01_001] (TigerFACTORY > tf01_cad / 캐드) 건축캐드_도면자동화 (v1.1). 건축 CAD 도면 분석·3D 설명도·자동 검토 파이프라인 (vf75) 별칭: /zz건축캐드, 호출: /zz건축캐드 또는 /zzrecall[tf01_001] 또는 /zzrecall[tf01*]"
---

# [tf01_001] 건축캐드_도면자동화 (v1.1 — 실전 증거 증류 완성본)

> **TigerID BOM 계보**: `[.1] TigerSYSTEM` ➔ `[..1] TigerFACTORY` ➔ `[...1] tf01_cad (캐드)` ➔ `[....1] tf01_001`  
> **물리 폴더 (100% 영문소문자)**: `zzskills/tf01_001_zz_arch_cad/`  
> **단축 슬래시 별칭**: `/zz건축캐드`  
> **단일 호출**: `/zzrecall[tf01_001]`  
> **분야 일괄 호출**: `/zzrecall[tf01*]`  
> **진화·사례 추가**: `/zzassetization[tf01_001]`  
> **핵심 요약**: 건축 CAD 도면 분석·3D 설명도·자동 검토 파이프라인 (vf75)  
> **태그**: 캐드, CAD, 도면, vf75

---

## 1. 절대 금지선 및 품질 기준 (Rule)
- [ ] CAD 엔진(`ezdxf`, OpenCASCADE, OBJ/STL 렌더러) 경로 오류를 원천 차단하기 위해 모든 작업·출력 경로는 **100% 영문 소문자 + 언더바(`_`)**를 사용한다.
- [ ] 단일 도면(DXF)만 생성하고 끝내지 않고, 비전공자·CEO·투자자 누구나 1초 만에 이해할 수 있도록 **5종 통합 세트(`.dxf` + `.obj` + `.pdf` + `.png` + `_3D_VIEWER.html`)**를 동시 산출한다.
- [ ] 실측 치수·벽체 두께·개구부·가구 배치 간섭(충돌)이 0건이어야 완료로 인정한다.

---

## 2. 실전 실행 절차 및 2026 최신화 기법 (Skill)
1. **1단계 — 공간 제원 및 레이어 규격 확정**: 면적·실별 치수·벽체·문/창·가구·치수선 레이어를 파라미터 JSON으로 정의한다.
2. **2단계 — 2D 정밀 CAD 평면도 생성**: `floorplan_engine.py` / `song_cad_engine.py`로 표준 레이어가 분리된 `.dxf` 도면과 PDF/PNG 도면 시트를 생성한다.
3. **3단계 — 3D 메쉬 & 웹 3D 뷰어 동시 컴파일**: `render_3d.py`로 `.obj` 3D 모델과 브라우저에서 360도 회전 가능한 `_3D_VIEWER.html`을 자동 생성한다.
4. **4단계 — 시각 검수 & A3 설명도 확장**: 렌더링 PNG에서 치수 겹침·벽체 끊김을 확인하고, 필요 시 KS/ISO A3 설명도 PDF로 패키징한다.

---

## 3. 실전 검증 자산 및 레퍼런스 모듈 (Asset)
- `floorplan_engine.py` & `song_cad_engine.py` — 2D DXF/PDF 평면도 자동 생성 엔진
- `render_3d.py` — 3D OBJ 모델 및 인터랙티브 HTML 3D 뷰어 컴파일러
- 추가 내장 파일: `assets/` 및 `cases.md`에 직결 연동된 실제 프로젝트 작업 폴더(`work_dir`)·`result/` 참조

---

## 4. 완료 검증 기준 (Harness)
- [ ] `.dxf`, `.obj`, `.pdf`, `.png`, `_3D_VIEWER.html` 5종 산출물이 모두 0바이트 오류 없이 생성되었는가?
- [ ] 평면도 PNG 육안 검수에서 치수선 겹침·벽체 간섭·한글 폰트 깨짐이 0건인가?
- [ ] `_3D_VIEWER.html`이 브라우저에서 콘솔 오류 없이 360도 회전 렌더링되는가?
- 상세 체크리스트: `verify/CHECKLIST.md` 전 항목 100% PASS 시에만 최종 납품

---

## 5. 버전 진화 이력
- `v1.0` (2026-12-07): TigerSYSTEM 시작자산 최초 등록 (`tf01_001`)
- `v1.1` (2026-12-07): 1년치 실전 프로젝트 코드·DNA·2026 최신화 청사진 기반 Rule/Skill/Asset/Harness 전면 심층 집필
