---
name: zzbasecamp
description: "/zz01basecamp 단축 동일 명령(/zzbasecamp). 최상위 폴더에 패턴(BS00~99, NAMWON00~19 등)별 다중 서브폴더 + 각 4대 폴더(conversation, prompt, result, upload) + [001]~[999] 규칙을 0.1초 만에 일괄 구축한다."
---

# /zzbasecamp (Alias → /zz01basecamp)

본 명령은 공식 모듈 **`/zz01basecamp`**와 100% 동일하게 작동하는 단축 명령이다.
호출 즉시 인접 `zz01basecamp/scripts/zzbasecamp_engine.py`를 사용하여:
1. 폴더 형식이 주어지지 않았으면 먼저 형식(예: `BS00~99`, `NAMWON00~19`, `단일`)을 요청한다.
2. 형식을 입력받으면 모든 서브폴더 내부에 4대 폴더(`conversation`, `prompt`, `result`, `upload`)를 일괄 구축하고 `audit --recursive`로 `[001]~[999]` 무결성(누락·중첩·덮어쓰기 0%)을 검증 보고한다.
