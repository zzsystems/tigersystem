---
name: zzverify
description: "등록된 /zzos 전 모듈을 일일(Daily) 전수 검증해 무료정책 변경·외부API 단절·스크립트 부식(Bit-Rot)을 조기 탐지하고 대체안을 처방하는 엔진. (/zzverify · /zz부식검증)"
---

# /zzverify (= /zz부식검증 · 관리번호 #66 `/zz66verify`) — TigerOS v4.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzverify`** *(번호형: `/zz66verify` · 한글형: `/zz부식검증` · 적용기법: `/zz부식검증_적용기법`)*  
> **자립 실행 엔진**: `python "%USERPROFILE%\tigersystem\tigeros\zzos\zz66verify\scripts\zzverify_engine.py"`

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz66verify\scripts\zzverify_engine.py" daily
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz66verify\scripts\zzverify_engine.py" scan --dir "<대상폴더>"
```
