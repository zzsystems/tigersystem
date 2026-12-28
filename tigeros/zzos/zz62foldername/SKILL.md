---
name: zz62foldername
description: "10일차x10서브폴더(01~10) 번호를 보존하며 입력한 폴더명으로 자동 변환(번호_폴더명)·일괄정렬하는 실습노트 폴더명 자동화 엔진. (/zzfoldername · /zz폴더명)"
---

# /zz62foldername (= /zzfoldername · /zz폴더명) — TigerOS v4.0 번호+폴더명 자동 변환 엔진

> **공식 4조 1셋트**: `/zz62foldername` · `/zzfoldername` *(활성 표준)* · `/zz폴더명` · `/zz폴더명_적용기법`  
> **핵심 기능**: 1~7일차 + 바이브피지컬 1~3일차(10일차) 각 10개 서브폴더 번호(`01`~`10`)를 유지한 채, 사용자가 폴더명만 입력하면 자동으로 **`번호_폴더명`**(예: `01_실습` → `01_발달장애_기초자료`)으로 안전 변환하고 4대 황금폴더·`/zzbasecamp`·`/zzhumanprompt`를 100% 보존한다.  
> **자립 실행 엔진**: [scripts/zzfoldername_engine.py](./scripts/zzfoldername_engine.py) *(Python 3 stdlib · 외부 패키지 0개 · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 단일 서브폴더 번호 + 폴더명 즉시 자동 변환 (예: 01 -> 01_주제선언)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername\scripts\zzfoldername_engine.py" rename --dir "<일차폴더>" --num 1 --name "주제선언"

# 2) 여러 서브폴더 일괄 변환 (01=주제선언|02=딥리서치|03=휴먼프롬프트)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername\scripts\zzfoldername_engine.py" batch --dir "<일차폴더>" --map "01=주제선언|02=딥리서치|03=휴먼프롬프트"

# 3) 10일차 전체 서브폴더 현재 이름 일람 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername\scripts\zzfoldername_engine.py" list --dir "<워크스페이스루트>"

# 4) 기본명(01_실습~10_실습) 안전 복원 및 자가 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername\scripts\zzfoldername_engine.py" reset --dir "<일차폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername\scripts\zzfoldername_engine.py" verify
```

## 2. 4대 안전 철칙
1. **번호 접두사 불변 보존 (`01_`~`10_`)**: 어떤 이름을 입력해도 `01`~`10` 2자리 순번 접두사를 자동 유지하여 탐색기 정렬·채점 순서가 절대 깨지지 않는다.
2. **OS 금지 문자 자동 정제**: Windows/macOS/Linux 금지 특수문자(`\ / : * ? " < > |`)를 자동 제거하고 공백은 `_`로 안전 정제한다.
3. **4대 황금폴더 · `/zzbasecamp` · `/zzhumanprompt` 100% 무훼손**: 폴더명만 원자적으로 변경하며 내부 `conversation/`, `prompt/`, `result/`, `upload/`, `zzcopy/` 및 `[000]_zzhumanprompt_5대코드사전.md`를 1바이트도 손상시키지 않는다.
4. **웹앱 실습노트 양방향 직결**: 전주대 AI-T Easy 웹앱 STEP 2에서 폴더명을 입력하면 UI 칩·4대 황금폴더 헤더·채점표·PC `.bat` 자동생성기/일괄변경기에 즉시 반영된다.

## 3. 상세 레퍼런스 (Progressive Disclosure)
- 상세 매뉴얼: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz62foldername" --with-opensource`)
