---
name: zz과업지시서
description: "/zz11sow (= /zzsow · 통용 /zz과업지시) 한글 공식 명령(/zz과업지시서). 과업의 목표·범위·산출물(D01..DK)·완료기준(C01..CM)을 prompt/[NNN]_sow_*.md로 고정하고 /zz12dod(/zz완료체크)와 1:1 연동한다."
---

# /zz과업지시서 (한글 공식 3벌식 → /zz11sow)

본 명령은 ZZ-OS [11] 공식 모듈 **`/zz11sow`**의 한글 공식 명령(3벌식: `/zz11sow` · `/zzsow` · `/zz과업지시서`)이다.

호출 즉시 `zz11sow/SKILL.md` 및 `zz11sow/scripts/zzsow_engine.py`를 사용하여:
1. 본부장님의 과업(목표 · 범위 · 제외사항 · 필수 산출물 `D01..DK` · 정량 완료 기준 `C01..CM`)을 `prompt/[NNN]_sow_<제목>.md`에 덮어쓰기 없이 발행하고,
2. 작업 완료 시 짝꿍 모듈 **`/zz12dod` (`=/zzdod` · `/zz완료체크`)**가 1:1로 자동 검증할 수 있는 기준선을 확정한다.
