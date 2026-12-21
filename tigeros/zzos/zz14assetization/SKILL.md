---
name: zz14assetization
description: "ZZ-OS [14] 공식 영구 기법·스킬 자산등록 입구(/zz14assetization · /zzassetization · /zz자산등록). 작업/기법을 Antigravity 특화 네이티브 스킬로 리메이크해 [15] /zz15skills(/zzskills·/zz스킬) 영구 금고([0001]~[9999])에 SHA-256 봉인 저장한다. 불러오기 출구는 [16] /zz16callup(/zzcallup·/zz불러오기). [4조1셋트: /zz14assetization · /zzassetization · /zz자산등록 · /zz자산등록_적용기법]"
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
4. **`/zzsota` + `/zzopensource` 자동 커밋 게이트 필수 (2중 잠금)**: `zzassetization_bridge.py commit <NNNN>` 실행 시 `APPLIED_TECH_SBOM.md`(>=200B) · `SKILL.md` 이중 방어막 표기 · `zzsota_engine.py verify --with-opensource`를 자동 검증하며, 미충족 시 `commit`이 자동 차단된다.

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

---

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource 동등·초월 품질 규격
- **적용 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`) — **단독·합동 실행 완전 호환**
- **동등·초월 품질 보증 (`G1 · SOTA ≥ Parity`)**: 저품질 타협 `0%` — 상용·기존 도구 대비 **동등 또는 동등 이상(`≥100%`)의 기술·모델·성능·출력 품질**을 기본 기준선으로 유지한다.
- **비용 `$0`·토큰 최소화 (`G2 · Open-Source First`)**: 유료 API 강제 락인 `0%` — 허용적(Permissive) SOTA 오픈소스와 로컬·결정론 스크립트 오프로드(`85~100%`)를 최우선 적용한다. *(유료 에셋은 기본 `$0` 버전을 훼손하지 않는 선택적 플러그인 슬롯으로만 분리)*
- **불법복제·도용 시비 `0%` (`G3 · Clean-Room 5중 방어`)**:
  1. 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋·비공개 프롬프트 복제 **`0건`**
  2. 공개 표준(`W3C`·`ISO`·`POSIX`·`SPDX`) 및 기능 명세로부터 **100% Clean-Room 독자 설계·구현**
  3. 상업·교육·재배포 허용 **Permissive 라이선스(`MIT`·`Apache-2.0`·`BSD`·`PSF`·`ISC`·`OFL`)** 전용 채택
  4. 강제 전파형 Copyleft(`GPL`/`AGPL`) 핵심 본체 미혼입 *(필요 시 외부 CLI 프로세스 호출로 완전 격리)*
  5. 본 모듈의 [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md) 및 아래 원커맨드 실측 감사로 언제든 법적 무결성 즉시 입증:
     ```powershell
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz14assetization" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz14assetization`** (번호형) · **`/zzassetization`** (영문형) · **`/zz자산등록`** (한글형) · **`/zz자산등록_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz자산등록_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
