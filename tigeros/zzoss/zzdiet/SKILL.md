---
name: zzdiet
description: "/zz08diet (= /zz다이어트) 영문 공식 명령(/zzdiet). 터미널 대화가 길어질 때 전체 대화를 conversation/[001]~[999]에 상세 저장하고 최근 N단계 리듬을 유지하며 화면을 경량화한다. 복원은 /zz09restore(/zzrestore·/zz복원)."
---

# /zzdiet (영문 공식 3벌식 → /zz08diet)

본 명령은 ZZ-OS [08] 공식 모듈 **`/zz08diet`**의 영문 공식 명령(3벌식: `/zz08diet` · `/zzdiet` · `/zz다이어트`)이다.

호출 즉시 `zz08diet/SKILL.md` 및 `zz08diet/scripts/zzdiet_engine.py --dir "<현재_작업폴더>" --keep-steps 5`를 실행하여:
1. 전체 대화를 `conversation/[NNN]`(FULL MD · 검색형 HTML · 최근 5단계 HANDOFF MD)에 덮어쓰기 없이 상세 저장하고,
2. 작업 리듬이 끊이지 않도록 최근 5단계 요약 + 화면 경량화(`/compact` 및 0줄 새 창 승계 명령) + 원래 화면 복원(`/zz09restore` · `/resume <원본ID>`)을 즉시 안내한다.
