---
name: zz14assetization
description: "ZZ-OS [14] 공식 영구 기법·스킬 자산등록 입구(/zz14assetization · /zzassetization · /zz자산등록). 작업/기법을 Antigravity 특화 네이티브 스킬로 리메이크해 [15] /zz15skills(/zzskills·/zz스킬) 영구 금고([0001]~[9999])에 SHA-256 봉인 저장한다. 불러오기 출구는 [16] /zz16callup(/zzcallup·/zz불러오기)."
---

# /zz14assetization (= /zzassetization · /zz자산등록) — 영구 기법·스킬 등록 입구 (`v2.1`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz14assetization`**
> - **영문형**: **`/zzassetization`**
> - **한글형**: **`/zz자산등록`**
> - **3단 금고 파이프라인**: **`[14]` `/zz14assetization`(등록 입구) ➔ `[15]` `/zz15skills`(영구 스킬 금고) ➔ `[16]` `/zz16callup`(불러오기 출구)**
>
> **금고 본진**: `C:\Users\note\tigersystem\zzassetization_zzrecall` (`engine/zz_vault.py` 직결)  
> **자립 브리지 엔진**: `./scripts/zzassetization_bridge.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 대원칙 (절대 불변)
1. **외부 스킬 원형 그대로 반입 금지**: 외부(Claude 등)에서 참고한 기법이라도 **반드시 Antigravity 특화 네이티브 규격으로 완전히 리메이크**한 뒤 이 입구로만 봉인한다.
2. **유일한 입구 (`[14]` ➔ `[15]`)**: 모든 검증된 작업기법의 스킬화·번호 부여(`[0001]~[9999]`)·원장 기록은 `/zz14assetization`을 통해 **`[15]` `/zz15skills` 금고**(`zzskills/zzskill[NNNN]_<slug>`)에 영구 저장한다.
3. **공식 출구 불러오기 (`[15]` ➔ `[16]`)**: 저장된 스킬을 실제 업무에 재현할 때는 **`[16]` `/zz16callup` (`=/zzcallup` · `/zz불러오기`)**으로 SHA-256 검증 후 소환한다.

---

## 2. 호출 즉시 실행 프로토콜

### 모드 1: 인자 없이 호출 → `[0001]~[9999]` 등록 자산 일람표 즉시 출력
```powershell
python "<본_스킬폴더>\scripts\zzassetization_bridge.py" list
```

### 모드 2: 신규 작업·기법 `/zz15skills` 금고 등록 (`register` → 본문 작성 → `commit` → `audit`)
```powershell
# 1) 자동 채번 및 /zz15skills 금고 슬롯 생성
python "<본_스킬폴더>\scripts\zzassetization_bridge.py" register `
  --name "생성될_스킬명" `
  --slug "english_slug" `
  --work "원본 작업명" `
  --technique "핵심 작업기법 요약" `
  --summary "1줄 핵심 설명" `
  --tag "영상|문서|웹앱|데이터|시스템|캐드|피지컬|기타"

# 2) Antigravity 특화 SKILL.md · 체크리스트 본문 작성 후 SHA-256 봉인 및 전수 감사
python "<본_스킬폴더>\scripts\zzassetization_bridge.py" commit <NNNN> --bump none -m "Antigravity 특화 스킬 봉인"
python "<본_스킬폴더>\scripts\zzassetization_bridge.py" audit
```

### 모드 3: 키워드 검색 & 무결성 감사
```powershell
python "<본_스킬폴더>\scripts\zzassetization_bridge.py" find "<키워드>"
python "<본_스킬폴더>\scripts\zzassetization_bridge.py" audit
```
