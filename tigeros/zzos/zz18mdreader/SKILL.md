---
name: zz18mdreader
description: "ZZ-OS [18] 공식 로컬 전용 StackEdit + Marp 마크다운 리더·에디터(/zz18mdreader · /zzmdreader · /zz엠디열기). Windows 탐색기 .md 더블클릭·우클릭·드래그앤드롭·폴더째 열기·4대 뷰 모드(리더/분할편집/에디터/Marp 슬라이드)·로컬 원본 Ctrl+S 즉시 저장·PDF/HTML 내보내기를 0.5초 만에 실행한다. [4조1셋트: /zz18mdreader · /zzmdreader · /zz엠디열기 · /zz엠디열기_적용기법]"
---

# 📖 /zz18mdreader (= /zzmdreader · /zz엠디열기) — 로컬 전용 StackEdit + Marp 마크다운 리더·에디터 (`v1.1`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz18mdreader`**
> - **영문형**: **`/zzmdreader`**
> - **한글형**: **`/zz엠디열기`**
>
> **엔진 경로**: `./zzmdreader.py` (`C:\Users\note\tigersystem\tigeros\zzos\zz18mdreader\zzmdreader.py`)  
> **무창 런처**: `./zzmdreader_launch.vbs` (`C:\Users\note\tigersystem\tigeros\zzos\zz18mdreader\zzmdreader_launch.vbs`)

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
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz18mdreader" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz18mdreader`** (번호형) · **`/zzmdreader`** (영문형) · **`/zz엠디열기`** (한글형) · **`/zz엠디열기_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz엠디열기_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
