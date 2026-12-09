---
name: zzcopy
description: "Win+Shift+S 화면 캡처 후 Ctrl+V 없이 '/zzcopy [질문/지시]'만 입력하면 클립보드 이미지를 zzcopy/[001]~[999]_clipboard_capture.png로 자동 추출·순차 저장하고 즉시 멀티모달 분석·답변하는 ZZ-OS 공식 클립보드 직결 스킬(/zzcopy). '/zzcopy', 'zzcopy' 호출 시 100% 자동 가동한다."
---

# /zzcopy — Win+Shift+S 화면 캡처 클립보드 직결 자동 분석 엔진

> **공식 슬래시 명령**: `/zzcopy` *(순수 영문 소문자 표준 · `-`, `_`, 공백 없음)*  
> **호출 표준**: `(Win + Shift + S 캡처)` ➔ `/zzcopy [본부장님의 질문 및 요구사항]` ➔ `Enter` (`Ctrl + V` 불필요!)  
> **추출 엔진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_copy.py`

---

## 실행 절차 (Antigravity Native — 1초 자동 완결)

1. **클립보드 이미지 즉시 추출·순차 저장 (`[001]`~`[999]` 덮어쓰기 절대 금지)**:
   ```powershell
   python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_copy.py --dir "<현재_작업폴더>"
   ```
   - 출력된 `[ZZCOPY IMAGE PASS] <절대경로>.png` 경로를 확인한다.
   - *(이미지가 없고 텍스트만 복사된 경우 `[ZZCOPY TEXT PASS] <절대경로>.txt`로 자동 저장됨)*

2. **멀티모달 이미지 즉시 판독 (`read_file`)**:
   - 추출된 PNG 파일 절대경로를 Antigravity 내장 `read_file` 도구로 즉시 열어 화면 내용을 정밀 판독한다.

3. **즉답 보고 & 후속 조치**:
   - 저장된 캡처 파일 클릭 링크(`zzcopy/[NNN]_clipboard_capture.png`)와 함께 본부장님의 질문·요구사항에 즉각 답변 및 조치한다.

---

## 절대 금지선 (Rule)
- 기존 `zzcopy/[001]~[999]` 캡처 파일 덮어쓰기 절대 금지 (항상 다음 순차 번호 부여).
- 클립보드 이미지 추출을 생략하고 화면 내용을 추측하지 않는다.
