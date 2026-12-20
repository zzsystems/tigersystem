---
name: zz44craft(d.pdf)
description: "ZZ-OS [44] 공식 전통 장인 방식 최고급 동적 PDF(Dynamic Interactive PDF) 마스터 엔진(/zz44craft(d.pdf) · /zzcraft(d.pdf) · /zz장인정신(d.pdf) · /zz장인정신(d.pdf)_적용기법). 모든 목차·본문·도면·부록·외부 웹허브/영상을 버튼 클릭 1번으로 양방향 초고속 이동·제어하는 인터랙티브 PDF(ReportLab AcroForm 클릭버튼/체크박스/위젯 + Typst ISO PDF/A+UA 내부링크 + 다중 계층 북마크)를 7단계 결정론 파이프라인과 /zzsota & /zzopensource 최정상 $0 오픈소스 풀스택으로 제작하여 링크 깨짐 0건·불법복제 시비 0% Clean-Room을 달성한다. [4조1셋트: /zz44craft(d.pdf) · /zzcraft(d.pdf) · /zz장인정신(d.pdf) · /zz장인정신(d.pdf)_적용기법]"
---

# /zz44craft(d.pdf) (= /zzcraft(d.pdf) · /zz장인정신(d.pdf) · /zz장인정신(d.pdf)_적용기법) — 전통 장인 동적 PDF(Dynamic PDF) 마스터 엔진 (`v1.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz44craft(d.pdf)`**
> - **영문형**: **`/zzcraft(d.pdf)`**
> - **한글형**: **`/zz장인정신(d.pdf)`**
> - **적용기법·법적근거형**: **`/zz장인정신(d.pdf)_적용기법`**
> - **영역 정의 (`d.pdf`)**: **Dynamic Interactive PDF** — 연동 가능한 모든 콘텐츠(목차·장/절·상세도면·원도·STL·체크리스트·부록·외부 동적 HTML 허브/3D 시뮬레이터/영상)를 **버튼 클릭 1번으로 양방향 이동·입력·체크**할 수 있는 인터랙티브 PDF 총괄
> - **타 모듈과의 명확한 구분**:
>   - **`/zz41craft(t)`**: 텍스트·공공한글(`HWPX`)·`DOCX`·정적 출판 보고서 중심
>   - **`/zz44craft(d.pdf)`**: **수백~수천 개 클릭 버튼(`/Subtype /Link` · `/GoTo` · `/URI`) · AcroForm 인터랙티브 위젯(체크박스·입력란·서명란) · 다중 계층 북마크(`/Outlines`) · 깨진 링크 `0건` 그래프 검증**에 특화된 동적 PDF 장인 엔진
> - **자립 실행 엔진**: `./scripts/zzcraft_dpdf_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*

---

## 1. 전통 장인 7단계 결정론 Dynamic PDF 파이프라인 (Zero-Broken-Link Craft)

```text
[Stage 1] 인터랙션 맵·SOW 고정 (/zz11sow) — 유형(화보집·공학마스터북·현장QC폼·강의워크북)·용지(KS A3/A4)·버튼 UI 규격 DPDF_SPEC.json 확정
    │
[Stage 2] 네비게이션 그래프 & Named Destination 설계 — 전 페이지 고유 dest_id 부여 · 양방향 점프 NAV_GRAPH.json(깨진 타깃·고아페이지 0건 단언)
    │
[Stage 3] 300-DPI 비주얼·도면 & 클릭 버튼 UI 컴포넌트 — /zz37craft(d) 도면·화보 + 통일 내비바([🏠목차][◀이전][▶다음][상세직행]) + OFL 한글 폰트
    │
[Stage 4] Dual Engine 결정론 동적 PDF 컴파일 — Track 1: ReportLab AcroForm(초고밀도 클릭버튼·체크박스·위젯) | Track 2: Typst(ISO PDF/A-2a+UA-1 내부점프)
    │
[Stage 5] 다중 계층 북마크(/Outlines) & 크로스-뷰어 호환 — Acrobat·Chrome·Edge·Foxit·모바일 뷰어 공통 PDF 1.7/2.0 표준 어노테이션 적용
    │
[Stage 6] 장인 전수 링크·버튼·위젯 정량 QA — zzcraft_dpdf_engine.py qa(/Link·/GoTo·/URI·/AcroForm·/Widget·/Outlines 실측 + NAV_GRAPH 0결함) + PNG 육안검수
    │
[Stage 7] 연동 패키지 출고 & 봉인 — result/[001]~[999] (동적 .pdf + NAV_GRAPH.json + 연동 에셋) + /zz36sota verify + /zz12dod 성적서
```

---

## 2. 6대 영역 최고급 `$0` SOTA 오픈소스 풀스택 (Dynamic PDF 전문)

| 영역 | 장인 품질 기준 | 채택 `$0` SOTA Permissive 오픈소스 스택 | 라이선스 |
| :--- | :--- | :--- | :---: |
| **1. 초고밀도 버튼·AcroForm 엔진** | 수천 개 클릭 버튼 + 체크박스/텍스트/서명 위젯 | `ReportLab` (`canvas.linkRect` · `linkURL` · `bookmarkPage` · `acroForm`) | **BSD-3** |
| **2. ISO `PDF/A+UA` 동적 마스터북** | 전자태그 + 본문 `<label>` 양방향 점프 버튼 | `Typst` (`--pdf-standard a-2a,ua-1` · `#link(<dest>)` · `#outline`) | **Apache-2.0** |
| **3. PDF 어노테이션·링크 후가공** | 기존 PDF에 클릭 버튼·북마크·메타 무손실 주입 | `pypdf` · `pikepdf` · `qpdf`(CLI 격리) *(AGPL `PyMuPDF` 필요 시 CLI 격리)* | **BSD-3 / MPL-2.0 / Apache-2.0** |
| **4. 300-DPI 도면·버튼 그래픽** | 벡터 선명도·통일 내비게이션 배지·아이콘 | `Matplotlib` · `Pillow` · `CairoSVG` · `/zz37craft(d)` 벡터/도면 | **PSF / MIT / Apache-2.0** |
| **5. 한글 `0-Tofu` 오픈 폰트** | 버튼 라벨·폼 입력·북마크 한글 깨짐 `0건` | `Noto Sans KR` · `Pretendard` · `NanumGothic` (TTF 서브셋 임베딩) | **SIL OFL 1.1** |
| **6. 전수 링크·위젯 정량 QA** | 정적 PDF 혼입 차단 · 깨진 타깃 `0건` 자동 실측 | `zzcraft_dpdf_engine.py qa` (`/Link`·`/GoTo`·`/URI`·`/Widget`·`/Outlines`·`NAV_GRAPH`) | **PSF (Python stdlib)** |

- **연계 실전 스킬 금고 (`zzskills`)**: `zzskill[0028]` (**56쪽 · 1,328클릭버튼 · 106 AcroForm 위젯 ReportLab 동적 화보 PDF**) · `zzskill[0027]` (**8-Part Typst ISO `PDF/A-2a + PDF/UA-1` 원도/STL/3대BOM 직행버튼 마스터북 PDF**)

---

## 3. 절대 품질 금지선 (Craftsman Dynamic PDF Iron Rules)
1. **정적 PDF 위장 금지 (실제 클릭 어노테이션 실측 필수)**: 버튼 모양 그림만 그려놓고 클릭이 안 되는 가짜 동적 PDF를 `zzcraft_dpdf_engine.py qa`로 원천 차단한다(`/Subtype /Link` 또는 `/Subtype /Widget` 실측 `> 0` 필수).
2. **깨진 링크(`Dangling Target`) `0건` & 고아 페이지 `0건`**: `NAV_GRAPH.json`에 등록된 모든 내부 버튼 목적지(`dest_id`)는 실존 페이지에 1:1 매핑되어야 하며, 모든 페이지에 `[🏠목차]` 및 `[◀이전]/[▶다음]` 복귀 경로를 배치한다.
3. **Typst `/Artifact` 링크 함정 방지**: ISO `PDF/A-2a + PDF/UA-1` 모드에서 `page.header`/`page.footer`는 `/Artifact` 영역이므로 클릭 버튼은 반드시 **본문 영역 상단/하단 컨테이너**에 배치한다.
4. **크로스-뷰어 안전 표준 & `0-Tofu`**: 브라우저(Chrome/Edge) PDF 뷰어에서 차단되는 비표준 PDF JavaScript에 과도 의존하지 않고, 표준 `/GoTo`·`/URI`·`/Outlines`·`AcroForm` 기반으로 100% 호환되게 구축한다.

---

## 4. 호출 즉시 실행 프로토콜

```powershell
# 1) 전통 장인 7단계 동적 PDF(Dynamic PDF) 마스터 공정 안내 (기본 실행)
python "C:\Users\note\tigersystem\tigeros\zzos\zz44craft(d.pdf)\scripts\zzcraft_dpdf_engine.py"

# 2) 6대 영역 최고급 $0 SOTA Permissive 오픈소스 동적 PDF 풀스택 조회
python "C:\Users\note\tigersystem\tigeros\zzos\zz44craft(d.pdf)\scripts\zzcraft_dpdf_engine.py" stack

# 3) 작업 목표 -> 동적 PDF 설계 명세서(DPDF_SPEC.json) + 양방향 버튼 그래프(NAV_GRAPH.json) 생성
python "C:\Users\note\tigersystem\tigeros\zzos\zz44craft(d.pdf)\scripts\zzcraft_dpdf_engine.py" plan `
  --task "2026 AI 최신트렌드 클릭 네비게이션 동적 PDF 인터랙티브 교재 제작" `
  --type "interactive_catalog_pdf" `
  --pages 24 `
  --dir "<대상폴더>"

# 4) 산출물 폴더 정량 QA 실측 (PDF /Link·/GoTo·/URI·/AcroForm·/Widget·/Outlines + NAV_GRAPH 0결함 검증)
python "C:\Users\note\tigersystem\tigeros\zzos\zz44craft(d.pdf)\scripts\zzcraft_dpdf_engine.py" qa --dir "<산출물폴더>"

# 5) /zz36sota & /zz19opensource 이중 방어막 Clean-Room + $0 무결성 감사
python "C:\Users\note\tigersystem\tigeros\zzos\zz44craft(d.pdf)\scripts\zzcraft_dpdf_engine.py" audit --dir "<대상폴더>"
```

---

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource 동등·초월 품질 규격
- **적용 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`) — **단독·합동 실행 완전 호환**
- **동등·초월 품질 보증 (`G1 · SOTA ≥ Parity`)**: 저품질 타협 `0%` — 상용·기존 도구 대비 **동등 또는 동등 이상(`≥100%`)의 기술·모델·성능·출력 품질**을 기본 기준선으로 유지한다.
- **비용 `$0`·토큰 최소화 (`G2 · Open-Source First`)**: 유료 API 강제 락인 `0%` — 허용적(Permissive) SOTA 오픈소스와 로컬·결정론 스크립트 오프로드(`85~100%`)를 최우선 적용한다. *(유료 에셋은 기본 `$0` 버전을 훼손하지 않는 선택적 플러그인 슬롯으로만 분리)*
- **불법복제·도용 시비 `0%` (`G3 · Clean-Room 5중 방어`)**:
  1. 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋·비공개 프롬프트 복제 **`0건`**
  2. 공개 표준(`W3C`·`ISO`·`POSIX`·`SPDX`) 및 기능 명세로부터 **100% Clean-Room 독자 설계·구현**
  3. 상업·교육·재배포 허용 **Permissive 라이선스(`MIT`·`Apache-2.0`·`BSD`·`PSF`·`ISC`·`OFL`)** 전용 채택
  4. 강제 전파형 Copyleft(`GPL`/`AGPL`) 핵심 본체 미혼입 *(필요 시 외부 CLI 프로세스 호출로 완전 격리)*
  5. 본 모듈의 [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md) 및 아래 원커맨드 실측 감사로 언제든 법적 무결성 즉시 입증:
     ```powershell
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz44craft(d.pdf)" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz44craft(d.pdf)`** (번호형) · **`/zzcraft(d.pdf)`** (영문형) · **`/zz장인정신(d.pdf)`** (한글형) · **`/zz장인정신(d.pdf)_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz장인정신(d.pdf)_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
