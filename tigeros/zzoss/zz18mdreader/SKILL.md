---
name: zz18mdreader
description: "ZZ-OS [18] 공식 로컬 전용 StackEdit + Marp 마크다운 리더·에디터(/zz18mdreader · /zzmdreader · /zz엠디열기). Windows 탐색기 .md 더블클릭·우클릭·드래그앤드롭·폴더째 열기·4대 뷰 모드(리더/분할편집/에디터/Marp 슬라이드)·로컬 원본 Ctrl+S 즉시 저장·PDF/HTML 내보내기를 0.5초 만에 실행한다."
---

# 📖 /zz18mdreader (= /zzmdreader · /zz엠디열기) — 로컬 전용 StackEdit + Marp 마크다운 리더·에디터 (`v1.1`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz18mdreader`**
> - **영문형**: **`/zzmdreader`**
> - **한글형**: **`/zz엠디열기`**
>
> **엔진 경로**: `./zzmdreader.py` (`C:\Users\note\tigersystem\tigeros\zzoss\zz18mdreader\zzmdreader.py`)  
> **무창 런처**: `./zzmdreader_launch.vbs` (`C:\Users\note\tigersystem\tigeros\zzoss\zz18mdreader\zzmdreader_launch.vbs`)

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
