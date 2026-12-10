---
name: zz완료체크
description: "/zz12dod (= /zzdod · Definition of Done) 한글 공식 명령(/zz완료체크). /zz11sow(/zz과업지시서)의 완료 기준(C01..CM)을 1:1 실측 대조하고 가짜 완료를 차단한 뒤 result/[NNN]_dod_*_완료성적서.md를 발행한다."
---

# /zz완료체크 (한글 공식 3벌식 → /zz12dod)

본 명령은 ZZ-OS [12] 공식 모듈 **`/zz12dod`**의 한글 공식 명령(3벌식: `/zz12dod` · `/zzdod` · `/zz완료체크`)이다.

호출 즉시 `zz12dod/SKILL.md` 및 `zz12dod/scripts/zzdod_engine.py`를 실행하여:
1. 활성 과업지시서(`prompt/[NNN]_sow_*.md`)의 완료 기준(`C01..CM`)을 1:1 로드(`template`)하고,
2. 실제 파일·명령 실행·테스트 증거를 대조(`check --save`)해 가짜 완료 0% 차단 후 `result/[NNN]_dod_*_완료성적서.md`를 발행한다.
