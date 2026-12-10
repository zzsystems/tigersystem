---
name: zzmdreader
description: "/zz18mdreader (= /zz엠디열기) 영문 공식 명령(/zzmdreader). 로컬 전용 StackEdit + Marp 마크다운 리더·에디터로 .md 파일·폴더를 즉시 열어 읽기·분할편집·슬라이드 쇼를 실행한다."
---

# /zzmdreader (영문 공식 3벌식 → /zz18mdreader)

본 명령은 ZZ-OS [18] 공식 모듈 **`/zz18mdreader`**의 영문 공식 명령(3벌식: `/zz18mdreader` · `/zzmdreader` · `/zz엠디열기`)이다.

호출 즉시 `zz18mdreader/SKILL.md` 및 `zz18mdreader/zzmdreader_launch.vbs`를 사용하여 지정한 `.md` 파일 또는 현재 작업 폴더를 로컬 전용 StackEdit + Marp 마크다운 리더·에디터 창으로 즉시 연다:
```powershell
wscript.exe "<zz18mdreader폴더>\zzmdreader_launch.vbs" "<파일_또는_폴더경로>"
```
