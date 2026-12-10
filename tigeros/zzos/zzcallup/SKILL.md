---
name: zzcallup
description: "/zz16callup (= /zz불러오기 · 구 /zz우렁각시·/zzrecall 호환) 영문 공식 명령(/zzcallup). [15] /zz15skills 금고([0001]~[9999])에 저장된 기법·스킬을 SHA-256 무결성 검증과 함께 즉시 불러와 실전 업무를 수행한다."
---

# /zzcallup (영문 공식 3벌식 → /zz16callup)

본 명령은 ZZ-OS [16] 공식 모듈 **`/zz16callup`**의 영문 공식 명령(3벌식: `/zz16callup` · `/zzcallup` · `/zz불러오기`, 구 `/zz우렁각시` · `/zzrecall` 영구 호환)이다.

호출 즉시 `zz16callup/SKILL.md` 및 `zz16callup/scripts/zzcallup_bridge.py`를 사용하여:
1. 번호 지정 시(`0024`, `[0024]` 등) `[15]` `/zz15skills` 금고에서 해당 스킬을 SHA-256 무결성 검증 후 즉시 불러와 업무를 재현하고,
2. 인자 없이 호출 시 `list`, 키워드 검색 시 `find "<키워드>"`, 전체 점검 시 `audit`을 실행한다.
