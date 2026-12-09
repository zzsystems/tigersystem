---
name: zzcopy
description: "Win+Shift+S 화면 캡처 후 Ctrl+V 없이 클립보드 이미지를 zzcopy/[001]~[999]_clipboard_capture.png로 자동 추출·판독하는 ZZ-OS 공식 스킬. '/zzcopy', '/zz복사', '/zzos[0006]', '/zz_0006_zzcopy' 호출 시 100% 자동 가동."
---

# /zzcopy (= /zz복사 · /zzos[0006]) — 클립보드 화면 캡처 직결 자동 분석 엔진

> **호출 별칭**: `/zzcopy` · `/zz복사` · `/zzos[0006]` · `/zz_0006_zzcopy`  
> **호출 표준**: `(Win + Shift + S 캡처)` ➔ `/zzcopy [질문/지시]` 또는 `/zz복사 [질문/지시]` ➔ `Enter` (`Ctrl + V` 불필요!)

## 실행 절차 (1초 자동 완결 · 모든 PC 100% 호환)
1. **클립보드 이미지 즉시 추출·순차 저장 (`[001]`~`[999]` 덮어쓰기 절대 금지)**:
   - 로컬 `%USERPROFILE%\tigersystem\zzassetization_zzrecall\engine\zz_copy.py`가 존재하면 이를 실행하고,
   - 없으면 Python 내장 `PIL.ImageGrab.grabclipboard()` (이미지 객체 및 Windows Snipping Tool `ScreenClip` 파일 경로 리스트 모두 지원)로 현재 작업 폴더의 `zzcopy/[다음번호]_clipboard_capture.png`에 저장한다.
2. **멀티모달 이미지 즉시 판독 (`read_file`)**:
   - 추출된 PNG 파일 절대경로를 `read_file` 도구로 직접 열어 화면 내용을 정밀 판독한다.
3. **즉답 보고 & 후속 조치**:
   - 저장된 캡처 파일 클릭 링크(`zzcopy/[NNN]_clipboard_capture.png`)와 함께 질문·요구사항에 즉각 답변 및 조치한다.
