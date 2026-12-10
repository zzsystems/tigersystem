---
name: zzswarm
description: "/zz05swarm (= /zz병렬작업) 영문 공식 명령(/zzswarm). /zztwinteam과 완전히 별개로, 작업 중 꼭 필요한 독립 공정만 선택하여 병렬작업을 병행함으로써 속도와 품질을 동시에 극대화한다."
---

# /zzswarm (영문 공식 3벌식 → /zz05swarm)

본 명령은 ZZ-OS [05] 공식 모듈 **`/zz05swarm`**의 영문 공식 명령(3벌식: `/zz05swarm` · `/zzswarm` · `/zz병렬작업`)이다.
`/zz03twinteam`(트윈팀) 및 `/zz04uriteam`(우리팀)과 **완전히 별개의 독립 가속 명령어**이다.

호출 즉시 `zz05swarm/SKILL.md` 및 `zz05swarm/scripts/zzswarm_engine.py`를 사용하여:
1. 전체 공정을 `analyze`로 진단해 **직렬 유지 공정**과 **병렬 선택 공정**을 정밀 분류하고,
2. `plan` / `check`로 쓰기 충돌 0건의 선택적 병렬 실행 + 병렬 품질 교차검증 편성표를 수립·가동해 **속도와 품질을 동시에 극대화**한다.
