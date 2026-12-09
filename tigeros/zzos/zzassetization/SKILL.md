---
name: zzassetization
description: "ZZ-OS 영구 기법·스킬 금고([0001]~[9999])의 유일한 입구(/zzassetization = /자산등록 = /zz자산등록). 인자 없이 호출하면 현재 저장된 [0001]~[9999]의 원본 작업·핵심 기법·생성된 우렁각시 스킬 일람표를 즉시 보여주고, 작업/기법을 지정해 호출하면 외부(Claude 등) 종속성이 0%인 Antigravity 특화 네이티브 스킬로 리메이크하여 내부 블랙박스 금고(/zzskills = /우렁금고 = zzskills/zzskill[NNNN]_<slug>)에 자동 봉인한다. 사용자가 /zzassetization, /자산등록, /zz자산등록, '자산화해줘', '방금 작업 기법 저장해줘'를 요청할 때 100% 자동 가동한다."
---

# /zzassetization (= /자산등록) — 영구 기법·스킬 금고 유일한 입구 (`[0001]` ~ `[9999]`)

> **동일 효력 병행 명령어**: `/zzassetization` == **`/자산등록`** == **`/zz자산등록`**  
> **금고 본진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall`  
> **입구 엔진**: `%USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py`  
> **내부 금고 (`/zzskills` = `/우렁금고`)**: `zzskills\zzskill[NNNN]_<slug>` *(시스템 전용 블랙박스 — 직접 관리 불필요)*

## 대원칙 (절대 불변)
1. **외부 스킬 원형 그대로 반입 금지**: 외부(Claude 등)에서 참고한 기법이라도 **반드시 Antigravity 특화 네이티브 규격으로 완전히 리메이크**한 뒤 이 입구로만 봉인한다.
2. **유일한 입구**: 모든 작업기법의 스킬화·번호 부여(`[0001]`~`[9999]`)·원장 기록은 오직 `/zzassetization` 하나를 통해서만 수행한다.
3. **우렁각시 격리**: 생성된 `zzskills/zzskill[NNNN]_<slug>`는 `skills.json`에 직접 노출하지 않으며, 오직 공식 출구(`/zzcallup[NNNN]` = `/zz우렁각시[NNNN]`, 구 `/zzrecall[NNNN]` 호환)를 통해서만 소환된다.

---

## 모드 1: `/zzassetization` (인자 없이 호출 → `[0001]~[9999]` 일람표 즉시 출력)
```powershell
python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py list
```

---

## 모드 2: `/zzassetization [작업/기법]` (신규 기법 Antigravity 특화 스킬화 봉인)
1. **기법 증류 & Antigravity 특화 리메이크**: 핵심 기법·절차·금지선(Rule)·검증 체크리스트(Harness)를 Antigravity 네이티브 도구 기반으로 재설계한다.
2. **자동 채번 및 내부 금고 봉인 (`register`)**:
   ```powershell
   python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py register `
     --name "생성될_스킬명" `
     --slug "english_slug" `
     --work "원본 작업명" `
     --technique "핵심 작업기법 요약" `
     --summary "1줄 핵심 설명" `
     --tag "분야(영상/문서/웹앱/데이터/시스템/캐드/피지컬/기타)"
   ```
3. **실전 본문 채우기 & SHA-256 최종 봉인 (`commit` + `audit`)**:
   ```powershell
   python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py commit <NNNN> --bump none -m "Antigravity 특화 스킬 본문 봉인"
   python %USERPROFILE%\TigerSYSTEM\zzassetization_zzrecall\engine\zz_vault.py audit
   ```
4. **완료 보고**: 부여된 번호 `[NNNN]`과 공식 호출 명령 **`/zzcallup[NNNN]`** (`= /zz우렁각시[NNNN]`, 구 `/zzrecall[NNNN]` 호환)을 간결히 보고한다.
