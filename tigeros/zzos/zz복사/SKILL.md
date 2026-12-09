---
name: zz복사
description: "/zzcopy 한글 공식 별칭(= /zzos[0006] · /zz_0006_zzcopy). Win+Shift+S 화면 캡처 후 Ctrl+V 없이 클립보드 이미지를 zzcopy/[NNN]_clipboard_capture.png로 즉시 추출·판독한다."
---

# /zz복사 (Alias → /zzcopy · /zzos[0006])

본 스킬은 `/zzcopy`의 한글 공식 별칭이다. 호출 시 `/zzcopy`와 100% 동일하게 즉시 실행한다:
1. 클립보드 이미지(또는 Windows `ScreenClip` 경로 리스트)를 Python `PIL.ImageGrab.grabclipboard()`로 현재 작업 폴더의 `zzcopy/[다음번호]_clipboard_capture.png`에 덮어쓰기 없이 추출·저장한다.
2. 저장된 PNG 절대경로를 `read_file`로 직접 열어 화면 내용을 정밀 판독한다.
3. 저장된 캡처 파일 클릭 링크와 함께 질문·요구사항에 즉답·조치한다.
