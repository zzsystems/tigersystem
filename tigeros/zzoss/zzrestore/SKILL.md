---
name: zzrestore
description: "/zz09restore (= /zz복원) 영문 공식 명령(/zzrestore). /zz08diet로 줄인 화면이 불편할 때 원래 대화창(`/resume <원본ID>`) 복귀, 검색형 전체 HTML 열기(--open), 터미널 원문 출력(--print)으로 100% 복원한다."
---

# /zzrestore (영문 공식 3벌식 → /zz09restore)

본 명령은 ZZ-OS [09] 공식 모듈 **`/zz09restore`**의 영문 공식 명령(3벌식: `/zz09restore` · `/zzrestore` · `/zz복원`)이다.

호출 즉시 `zz09restore/SKILL.md` 및 `zz09restore/scripts/zzrestore_engine.py`를 실행하여:
1. 기본 호출 시 원본 대화 ID 기반 **`/resume <원본ID>`** 원래 화면 복귀 경로 및 `FULL.md` / `FULL.html` 링크를 즉시 제시하고,
2. 요청에 따라 `--open`(브라우저 전체 채팅 뷰어), `--print` / `--tail N`(터미널 원문 출력), `--list`(백업 목록)를 실행한다.
