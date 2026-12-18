# 📖 `/zzwiki.45.craft(d.html)` — ZZ-OS `[45]` `/zz45craft(d.html)` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.44.craft(d.pdf)`](../zzwiki.44.craft%28d.pdf%29/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.46.wiki`](../zzwiki.46.wiki/README.md)  
> [원본 SKILL.md](../../zz45craft%28d.html%29/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz45craft%28d.html%29/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.45.craft(d.html)`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 4) 전통 장인 방식 결정론 마스터 시리즈 (`37 ~ 45`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [45] 공식 전통 장인 방식 최고급 동적 HTML(Dynamic Interactive HTML · 선택적 Supabase DB 연동) 마스터 엔진(/zz45craft(d.html) · /zzcraft(d.html) · /zz장인정신(d.html) · /zz장인정신(d.html)_적용기법). 연동 가능한 모든 콘텐츠(문서·도면·3대BOM·3D뷰어·영상·오디오·QC체크리스트)를 버튼 클릭 1번으로 즉시 이동·전환·전체화면 제어하는 외부 CDN 0건 자립형 동적 HTML 허브를 구축하며, 추가 요청 시 오픈소스 Supabase(PostgreSQL+Auth+Realtime+Storage+RLS) DB 연동을 통한 실시간 클라우드 고급화까지 /zzsota & /zzopensource Clean-Room으로 지원한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz45craft(d.html)`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzcraft(d.html)`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz장인정신(d.html)`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz장인정신(d.html)_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzcraft(d.html) <원하는 작업 내용>` 또는 `/zz장인정신(d.html) <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzcraft(d.html) + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz45craft(d.html)\scripts\zzcraft_dhtml_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz45craft(d.html)" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz45craft(d.html)`**
> - **영문형**: **`/zzcraft(d.html)`**
> - **한글형**: **`/zz장인정신(d.html)`**
> - **적용기법·법적근거형**: **`/zz장인정신(d.html)_적용기법`**
> - **영역 정의 (`d.html`)**: **Dynamic Interactive HTML Hub** — 연동 가능한 모든 콘텐츠(목차·장/절·도면 모달·3대 BOM 전환·3D 시뮬레이터·영상/오디오·QC 체크리스트·검색/필터·CSV 내보내기)를 **버튼 클릭 1번으로 초고속 이동·전환·전체화면(`F`/`ESC`) 제어**하는 동적 HTML 총괄 + **추가 요청 시 Supabase DB(PostgreSQL·Auth·Realtime·Storage·RLS) 실시간 고급화 지원**
> - **타 모듈과의 명확한 구분**:
>   - **`/zz40craft(webapp)`**: React/Vite/FastAPI 기반 범용 풀스택 웹·앱·PWA 개발 총괄
>   - **`/zz44craft(d.pdf)`**: PDF 문서 내 클릭 버튼·AcroForm 인터랙션 특화
>   - **`/zz45craft(d.html)`**: **브라우저 기반 클릭 네비게이션 동적 HTML 마스터 허브(Tier 1 오프라인 `$0` 자립선 + Tier 2 요청 시 Supabase DB 실시간 클라우드 고급화)** 특화 엔진
> - **자립 실행 엔진**: `./scripts/zzcraft_dhtml_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*

---

## 1. 2-Tier 진화 아키텍처 (오프라인 `$0` 기본선 + 선택적 Supabase DB 고급화)

| 등급 | 모드 | 핵심 저장·연동 기술 | 활용 시나리오 |
| :---: | :--- | :--- | :--- |
| **Tier 1 (기본)** | **오프라인 자립 동적 HTML (`$0`)** | 외부 CDN `0건` 단일/로컬 HTML · `localStorage` · `IndexedDB` · `DuckDB-WASM` · `CSV/JSON` 내보내기 | USB/폐쇄망·강의현장·공학 마스터 허브·즉시 더블클릭 실행 |
| **Tier 2 (고급화)** | **Supabase DB 실시간 클라우드 확장** *(추가 요청 시 장착)* | `Supabase` (`PostgreSQL` · `Auth` · `Realtime` · `Storage` · `RLS` 보안 정책 · 무료 티어 `$0` 또는 Docker 셀프호스팅) + **오프라인 `localStorage` 자동 Fallback** | 다중 사용자 동시 QC 검수·로그인/권한·실시간 댓글/통계·클라우드 도면·대시보드 운영 |

---

## 2. 전통 장인 7단계 결정론 Dynamic HTML 파이프라인 (Zero-Error Interactive Craft)

```text
[Stage 1] 허브 기획·버튼맵·SOW 고정 (/zz11sow) — 유형(오프라인 허브 · Supabase 실시간 허브 · 공학/BOM/3D 허브 · 강의 포털) DHTML_SPEC.json 확정
    │
[Stage 2] 버튼 라우팅 맵 & 데이터/DB 스키마 설계 — 전 섹션·탭·모달 route_id 1:1 고정 · (요청 시) Supabase schema.sql + RLS 보안 정책 생성
    │
[Stage 3] 독자 UI 디자인 토큰 & 미디어/3D 에셋 연동 — 고정 내비바·다크/라이트 토글·[⛶ 전체화면](F/ESC) 모달·/zz37craft(d)·/zz38craft(v)·Three.js 연결
    │
[Stage 4] 결정론 동적 HTML & 상태 영속화 정밀 코딩 — 외부 CDN 0건(Tier 1) · TDZ 방지 안전 스코프 · (요청 시) Supabase 어댑터 + 오프라인 자동 Fallback
    │
[Stage 5] 정적 문법 & 헤드리스 브라우저 실측 검증 — node --check 0오류 · Playwright/Edge 데스크톱+모바일 스크린샷 · 버튼 클릭 시뮬레이션 · 콘솔 에러 0건
    │
[Stage 6] 장인 전수 동적 HTML·보안 정량 QA — zzcraft_dhtml_engine.py qa(클릭버튼 > 0·JS 문법·외부 CDN 0건·service_role 노출 0건·Supabase RLS 검증)
    │
[Stage 7] 오프라인/클라우드 출고 & 봉인 — result/[001]~[999] (동적 .html + schema.sql + 에셋) + Vercel/GH Pages $0 배포 + /zz36sota verify + /zz12dod
```

---

## 3. 6대 영역 최고급 `$0` SOTA 오픈소스 풀스택 (Dynamic HTML + Supabase 확장)

| 영역 | 장인 품질 기준 | 채택 `$0` SOTA Permissive 오픈소스 스택 | 라이선스 |
| :--- | :--- | :--- | :---: |
| **1. 오프라인 동적 HTML 코어** | 외부 CDN `0건` · 버튼 클릭 전환 · 전체화면(`F`/`ESC`) | `W3C HTML5 / CSS3 / ES2024` · `localStorage` · `IndexedDB` · Fullscreen API | **W3C / ECMA Standard** |
| **2. 클라우드 DB 고급화 (선택)** | 다중 사용자 실시간 동기화·인증·스토리지·RLS 보안 | `Supabase` (`PostgreSQL` · `@supabase/supabase-js` · `PostgREST` · `GoTrue` · `Realtime`) | **Apache-2.0 / MIT / PostgreSQL** |
| **3. 인-브라우저 고속 데이터·차트** | 서버 없이 수십만 행 SQL 필터·인터랙티브 차트 | `DuckDB-WASM` · `ECharts` · `Plotly` · `Chart.js` | **MIT / Apache-2.0** |
| **4. 3D/VR · 미디어 모달 통합** | 60fps 3D FK 시뮬레이터 · 도면 줌/팬 · 영상/음성 연동 | `Three.js` · `WebXR` · HTML5 `<video>/<audio>` · `/zz20diorama` · `/zz21panorama` | **MIT / W3C** |
| **5. 한글 `0-Tofu`·접근성 UI** | WCAG AA 명도비 · 반응형(모바일~4K) · 키보드 단축키 | `Pretendard` · `Noto Sans KR` · `D2Coding` · ARIA 랜드마크 | **SIL OFL 1.1 / W3C** |
| **6. 전수 정량·보안·브라우저 QA** | 콘솔 에러 `0건` · `service_role` 유출 `0건` · RLS 강제 | `zzcraft_dhtml_engine.py qa` · `node --check` · `Playwright` · `Vercel/GH Pages ($0)` | **PSF / MIT / Apache-2.0** |

---

## 4. 절대 품질·보안 금지선 (Craftsman Dynamic HTML Iron Rules)
1. **정적 HTML 위장 금지 (실제 클릭 인터랙션 실측)**: 버튼 클릭 이동/탭/모달/이벤트 리스너가 실제로 동작하는지 `zzcraft_dhtml_engine.py qa`로 검증한다.
2. **JS 문법·TDZ·콘솔 에러 `0건`**: 모든 인라인/외부 JS는 `node --check` `0오류`를 통과해야 하며, 후속 주입 시 `const/let` Temporal Dead Zone(`ReferenceError`)이 발생하지 않도록 안전한 스코프와 가드 조건을 강제한다.
3. **Supabase DB 고급화 보안 철칙 (Zero Secret Leak & Mandatory RLS)**:
   - 프론트엔드 HTML/JS에는 절대로 **`service_role` 키를 넣지 않는다(`0건`)** — 오직 공개용 `anon key` + 환경 설정 슬롯만 허용한다.
   - 모든 Supabase 테이블에는 **`ALTER TABLE ... ENABLE ROW LEVEL SECURITY;`** 및 명시적 `CREATE POLICY`를 필수 적용한다.
   - Supabase 미연결 시에도 `localStorage` 기본선으로 100% 정상 동작하는 오프라인 Fallback을 유지한다.
4. **오프라인 모드 시 외부 CDN `0건` & 전체화면 토글 필수**: 모든 핵심 도면·모달·시뮬레이터에 `[ ⛶ 전체화면 ]` / `[ 🗗 원래대로 ]` (`F` / `ESC`) 토글을 기본 탑재한다.

---

## 5. 호출 즉시 실행 프로토콜

```powershell
# 1) 전통 장인 7단계 동적 HTML(Dynamic HTML) 마스터 공정 & 2-Tier(Supabase) 안내 (기본 실행)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz45craft(d.html)\scripts\zzcraft_dhtml_engine.py"

# 2) 6대 영역 최고급 $0 SOTA Permissive 오픈소스 동적 HTML + Supabase 풀스택 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz45craft(d.html)\scripts\zzcraft_dhtml_engine.py" stack

# 3) [Tier 1 오프라인] 작업 목표 -> 동적 HTML 설계 명세서(DHTML_SPEC.json) 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz45craft(d.html)\scripts\zzcraft_dhtml_engine.py" plan `
  --task "8-Part 공학·강의 통합 버튼클릭 동적 HTML 마스터 허브" `
  --type "offline_master_hub" `
  --dir "<대상폴더>"

# 4) [Tier 2 Supabase 고급화] 동적 HTML 설계 명세서 + RLS 보안 적용 Supabase schema.sql 동시 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz45craft(d.html)\scripts\zzcraft_dhtml_engine.py" plan `
  --task "다중사용자 실시간 QC·강의 포털 동적 HTML 허브 (Supabase DB 연동)" `
  --type "supabase_realtime_hub" `
  --with-supabase `
  --dir "<대상폴더>"

# 5) 산출물 폴더 정량·보안 QA 실측 (클릭버튼 > 0·JS node --check·외부CDN·service_role 유출 0건·Supabase RLS)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz45craft(d.html)\scripts\zzcraft_dhtml_engine.py" qa --dir "<산출물폴더>" --offline

# 6) /zz36sota & /zz19opensource 이중 방어막 Clean-Room + $0 무결성 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz45craft(d.html)\scripts\zzcraft_dhtml_engine.py" audit --dir "<대상폴더>"
```

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·pathlib·re·subprocess·tempfile)` | **PSF License (Permissive)** | 동적 HTML 설계·Supabase RLS 스키마 스캐폴드 · 클릭버튼/JS/외부CDN/보안/RLS 정량 QA 실측 |
| `W3C HTML5 · CSS3 · ECMAScript · Fullscreen API · IndexedDB · localStorage` | **W3C / ECMA Open Standard** | 외부 CDN `0건` 오프라인 자립형 동적 HTML 허브 · 버튼 네비게이션 · 전체화면 토글(`F`/`ESC`) |
| `Supabase (PostgreSQL · @supabase/supabase-js · PostgREST · Realtime · Storage)` | **Apache-2.0 / MIT / PostgreSQL License** | 추가 요청 시 다중사용자 실시간 DB·인증·스토리지·RLS 보안 고급화 (무료 티어 `$0` 또는 셀프호스팅) |
| `DuckDB-WASM · ECharts · Plotly · Three.js · WebXR` | **MIT / Apache-2.0** | 브라우저 인-메모리 SQL 분석 · 인터랙티브 대시보드 차트 · 60fps 3D/VR 뷰어 연동 |
| `Playwright · Node.js · Pretendard / Noto Sans KR / D2Coding` | **Apache-2.0 / MIT / SIL OFL 1.1** | `node --check` JS 구문 검증 · 헤드리스 브라우저 실측 스크린샷 QA · 한글 `0-Tofu` 오픈 폰트 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz장인정신(d.html)_적용기법` (APPLIED_TECH_SBOM.md)](../../zz45craft%28d.html%29/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 45 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [45] `/zz45craft(d.html)` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 45 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-45-001"
> ```
