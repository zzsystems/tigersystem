---
name: zz07copy
description: "ZZ-OS [07] 공식 클립보드 화면 캡처 직결 분석 엔진(/zz07copy · /zzcopy · /zz복사). Win+Shift+S 캡처 후 Ctrl+V 없이 클립보드 이미지(또는 텍스트)를 zzcopy/[001]~[999]로 무덮어쓰기 추출·시각 판독하고 즉답 및 필요 시 result/[NNN] 보고서까지 생성한다."
---

# /zz07copy (= /zzcopy · /zz복사) — 클립보드 화면 캡처 직결 분석 엔진 (`v2.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz07copy`**
> - **영문형**: **`/zzcopy`**
> - **한글형**: **`/zz복사`**
>
> **사용법**: `(Win + Shift + S 캡처 또는 복사)` ➔ **`/zz07copy` / `/zzcopy` / `/zz복사 [질문·요구사항]`** ➔ `Enter` (`Ctrl + V` 불필요 0%)  
> **자립 실행 엔진**: `./scripts/zzcopy_engine.py` *(PIL.ImageGrab 1순위 + Windows 내장 PowerShell Clipboard 자동 Fallback · 모든 Windows PC 100% 작동)*

---

## 1. 호출 즉시 실행 3단계 (0-Error 자동 완결)

1. **클립보드 메모리 자동 낚아채기 (`zzcopy/[001]~[999]` 덮어쓰기 0%)**:
   ```powershell
   python "<본_스킬폴더>\scripts\zzcopy_engine.py" grab --dir "<현재_작업폴더>"
   ```
   - 클립보드 이미지(및 Windows `ScreenClip` 파일 경로)를 `zzcopy/[NNN]_clipboard_capture.png`로 즉시 저장한다.
   - 이미지가 없고 텍스트가 복사되어 있으면 `zzcopy/[NNN]_clipboard_capture_text.txt`로 저장한다.
2. **직접 시각 판독 (`read_file`) & 즉시 답변/조치**:
   - 저장된 PNG(또는 TXT) 절대경로를 `read_file`로 직접 열어 화면의 텍스트·표·에러·UI 구조를 정밀 판독하고, 캡처 파일 클릭 링크와 함께 본부장님의 질문·지시에 즉답·조치한다.
3. **공식 문서 보존 (심층 분석·보고서 요청 시)**:
   - 분석 결과를 영구 보존해야 할 경우 `result/[NNN]_zzcopy_답변보고서.md`로 덮어쓰기 없이 추가 저장한다:
   ```powershell
   python "<본_스킬폴더>\scripts\zzcopy_engine.py" report --dir "<현재_작업폴더>" --title "zzcopy_답변보고서" --capture "<저장경로>" --body "<분석내용>"
   ```

---

## 2. 상태 점검 명령
```powershell
python "<본_스킬폴더>\scripts\zzcopy_engine.py" status --dir "<현재_작업폴더>"
```

---

## 3. 절대 준수 원칙
- 기존 `zzcopy/[001]~[999]` 및 `result/[001]~[999]` 번호를 **절대 덮어쓰지 않는다**.
- 클립보드가 비어 있으면 추측하지 않고 *"Win+Shift+S로 다시 캡처 후 호출해 주세요"*라고 즉시 안내한다.
