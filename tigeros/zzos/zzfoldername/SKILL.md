---
name: zzfoldername
description: "10일차x10서브폴더(01~10) 번호를 보존하며 입력한 폴더명으로 자동 변환(번호_폴더명)·일괄정렬하는 실습노트 폴더명 자동화 엔진. (/zzfoldername · /zz폴더명)"
---

# /zzfoldername (= /zz폴더명 · 관리번호 #62 `/zz62foldername`) — TigerOS v4.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzfoldername`** *(번호형: `/zz62foldername` · 한글형: `/zz폴더명` · 적용기법: `/zz폴더명_적용기법`)*  
> **자립 실행 엔진**: `python "%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername\scripts\zzfoldername_engine.py"`

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername\scripts\zzfoldername_engine.py" rename --dir "<일차폴더>" --num 1 --name "주제선언"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername\scripts\zzfoldername_engine.py" batch --dir "<일차폴더>" --map "01=주제선언|02=딥리서치"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername\scripts\zzfoldername_engine.py" list --dir "<워크스페이스루트>"
```

## 2. 원본 및 상세 레퍼런스
- 원본 SKILL 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername\SKILL.md`
- 상세 매뉴얼 & SBOM: `%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername\references\DETAIL_GUIDE.md` · `APPLIED_TECH_SBOM.md`
