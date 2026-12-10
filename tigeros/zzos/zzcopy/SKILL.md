---
name: zzcopy
description: "/zz07copy (= /zz복사) 영문 공식 명령(/zzcopy). Win+Shift+S 캡처 후 Ctrl+V 없이 클립보드 이미지·텍스트를 zzcopy/[001]~[999]로 무덮어쓰기 추출·시각 판독하고 즉답·보고한다."
---

# /zzcopy (영문 공식 3벌식 → /zz07copy)

본 명령은 ZZ-OS [07] 공식 모듈 **`/zz07copy`**의 영문 공식 명령(3벌식: `/zz07copy` · `/zzcopy` · `/zz복사`)이다.

호출 즉시 `zz07copy/SKILL.md` 및 `zz07copy/scripts/zzcopy_engine.py`를 사용하여:
1. `grab --dir "<현재_작업폴더>"`로 클립보드 이미지(또는 텍스트)를 `zzcopy/[NNN]_clipboard_capture.png`로 덮어쓰기 없이 추출한다.
2. 저장된 파일을 `read_file`로 직접 열어 화면 내용을 정밀 판독한 뒤, 파일 클릭 링크와 함께 질문·요구사항에 즉답·조치한다.
3. 보고서 저장 요청 시 `report`로 `result/[NNN]_zzcopy_답변보고서.md`를 생성한다.
