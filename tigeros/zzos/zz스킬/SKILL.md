---
name: zz스킬
description: "/zz15skills (= /zzskills) 한글 공식 명령(/zz스킬). [14] /zz14assetization으로 저장된 영구 스킬 금고([0001]~[9999])의 목록 조회·검색·SHA-256 감사를 수행하고, 번호 지정 시 [16] /zz16callup(/zz불러오기)으로 자동 전환 불러오기를 실행한다."
---

# /zz스킬 (한글 공식 3벌식 → /zz15skills)

본 명령은 ZZ-OS [15] 공식 모듈 **`/zz15skills`**의 한글 공식 명령(3벌식: `/zz15skills` · `/zzskills` · `/zz스킬`)이다.

호출 즉시 `zz15skills/SKILL.md` 및 `zz15skills/scripts/zzskills_bridge.py`를 사용하여:
- 인자 없음 → 저장된 전체 스킬 일람표(`list`)
- 키워드 검색 → `find "<키워드>"`
- 무결성 감사 → `audit`
- 번호 지정(`[NNNN]`) → `[16]` `/zz16callup` 불러오기로 자동 전환 실행
