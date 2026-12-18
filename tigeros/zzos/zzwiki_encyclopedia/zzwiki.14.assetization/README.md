# 📖 `/zzwiki.14.assetization` — ZZ-OS `[14]` `/zz14assetization` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.13.xray`](../zzwiki.13.xray/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.15.skills`](../zzwiki.15.skills/README.md)  
> [원본 SKILL.md](../../zz14assetization/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz14assetization/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.14.assetization`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [14] 공식 영구 기법·스킬 자산등록 입구(/zz14assetization · /zzassetization · /zz자산등록). 작업/기법을 Antigravity 특화 네이티브 스킬로 리메이크해 [15] /zz15skills(/zzskills·/zz스킬) 영구 금고([0001]~[9999])에 SHA-256 봉인 저장한다. 불러오기 출구는 [16] /zz16callup(/zzcallup·/zz불러오기).

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz14assetization`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzassetization`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz자산등록`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz자산등록_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzassetization <원하는 작업 내용>` 또는 `/zz자산등록 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzassetization + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz14assetization\scripts\zzassetization_bridge.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz14assetization" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz14assetization`**
> - **영문형**: **`/zzassetization`**
> - **한글형**: **`/zz자산등록`**
> - **3단 금고 파이프라인**: **`[14]` `/zz14assetization`(등록 입구) ➔ `[15]` `/zz15skills`(영구 스킬 금고) ➔ `[16]` `/zz16callup`(불러오기 출구)**
>
> **금고 본진**: `%USERPROFILE%\tigersystem\zzassetization_zzrecall` (`engine/zz_vault.py` 직결)  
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

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (hashlib SHA-256·json·shutil)` | **PSF License (Permissive)** | 영구 스킬 금고 [0001]~[9999] 패키징 및 SHA-256 무결성 봉인 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz자산등록_적용기법` (APPLIED_TECH_SBOM.md)](../../zz14assetization/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 14 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [14] `/zz14assetization` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 14 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-14-001"
> ```
