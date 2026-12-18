# 📖 `/zzwiki.18.mdreader` — ZZ-OS `[18]` `/zz18mdreader` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.17.wthangeul`](../zzwiki.17.wthangeul/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.19.opensource`](../zzwiki.19.opensource/README.md)  
> [원본 SKILL.md](../../zz18mdreader/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz18mdreader/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.18.mdreader`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [18] 공식 로컬 전용 StackEdit + Marp 마크다운 리더·에디터(/zz18mdreader · /zzmdreader · /zz엠디열기). Windows 탐색기 .md 더블클릭·우클릭·드래그앤드롭·폴더째 열기·4대 뷰 모드(리더/분할편집/에디터/Marp 슬라이드)·로컬 원본 Ctrl+S 즉시 저장·PDF/HTML 내보내기를 0.5초 만에 실행한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz18mdreader`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzmdreader`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz엠디열기`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz엠디열기_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzmdreader <원하는 작업 내용>` 또는 `/zz엠디열기 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzmdreader + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   채팅창에서 `/zzmdreader` 또는 `/zz엠디열기` 직접 호출
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz18mdreader" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz18mdreader`**
> - **영문형**: **`/zzmdreader`**
> - **한글형**: **`/zz엠디열기`**
>
> **엔진 경로**: `./zzmdreader.py` (`%USERPROFILE%\tigersystem\tigeros\zzos\zz18mdreader\zzmdreader.py`)  
> **무창 런처**: `./zzmdreader_launch.vbs` (`%USERPROFILE%\tigersystem\tigeros\zzos\zz18mdreader\zzmdreader_launch.vbs`)

---

## 1. 핵심 차별점 (웹 StackEdit 한계 완전 돌파)
- **탐색기 더블클릭 즉시 열기**: Windows 탐색기에서 아무 `.md` 파일이나 더블클릭하면 CMD 깜빡임 없이 전용 독립 앱 창으로 즉시 열림.
- **파일째 드래그앤드롭 & 폴더째 열기**: `.md` 파일 다중 드래그앤드롭 + `📁 폴더열기` 및 탐색기 폴더 우클릭(`📖 이 폴더를 ZZ MD Reader로 열기`)으로 폴더 내 모든 `.md` 파일을 좌측 StackEdit 스타일 트리에 일괄 마운트.
- **4대 뷰 모드 원클릭 전환**: `📖 리더` · `◫ StackEdit 분할편집(스크롤 동기화)` · `✍️ 에디터` · `🎞️ Marp 슬라이드 쇼(--- 기준 · ←/→ · F11 전체화면)`.
- **로컬 디스크 직결**: `Ctrl+S` 로컬 원본 `.md` 즉시 저장 · 외부 수정 시 2초 자동 새로고침(Hot Reload) · 로컬 상대경로 이미지 렌더링 · 단일 HTML / PDF 인쇄 내보내기.

## 2. 즉시 실행 명령어 (CLI / Antigravity)
- **특정 `.md` 파일 바로 열기**:
  ```powershell
  wscript.exe "<본_스킬폴더>\zzmdreader_launch.vbs" "<파일절대경로.md>"
  ```
- **특정 폴더 통째로 열기**:
  ```powershell
  wscript.exe "<본_스킬폴더>\zzmdreader_launch.vbs" "<폴더절대경로>"
  ```
- **탐색기 `.md` 연결 설치 / 해제**:
  - 설치: `powershell -ExecutionPolicy Bypass -File "<본_스킬폴더>\install_zzmdreader.ps1"`
  - 해제: `powershell -ExecutionPolicy Bypass -File "<본_스킬폴더>\uninstall_zzmdreader.ps1"`

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `W3C HTML5 / CSS3 / Vanilla JS + 로컬 HTTP 서버` | **W3C / PSF License** | 로컬 전용 마크다운 4대 뷰(리더·분할·에디터·슬라이드) 및 Ctrl+S 원본 저장 |
| `Markdown / Marp 호환 슬라이드 구문 표준` | **MIT / Open Spec** | 오프라인 프레젠테이션 렌더링 및 PDF/HTML 내보내기 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz엠디열기_적용기법` (APPLIED_TECH_SBOM.md)](../../zz18mdreader/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 18 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [18] `/zz18mdreader` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 18 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-18-001"
> ```
