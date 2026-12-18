# 📖 `/zzwiki.09.restore` — ZZ-OS `[09]` `/zz09restore` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.08.diet`](../zzwiki.08.diet/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.10.nightmode`](../zzwiki.10.nightmode/README.md)  
> [원본 SKILL.md](../../zz09restore/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz09restore/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.09.restore`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [09] 공식 대화·화면 100% 복원 엔진(/zz09restore · /zzrestore · /zz복원). /zz08diet(/zzdiet·/zz다이어트)로 줄여놓은 화면이 불편할 때 원래 대화창(`/resume <원본ID>`) 100% 복귀, 검색형 전체 채팅 HTML 열기(--open), 또는 터미널 원문 전체·구간 출력(--print/--tail)을 즉시 실행한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz09restore`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzrestore`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz복원`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz복원_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzrestore <원하는 작업 내용>` 또는 `/zz복원 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzrestore + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz09restore\scripts\zzrestore_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz09restore" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz09restore`**
> - **영문형**: **`/zzrestore`**
> - **한글형**: **`/zz복원`**
> - **짝꿍 경량화 명령**: **`/zz08diet`** (`= /zzdiet` · `/zz다이어트`)
>
> **단독 책임**: `/zz08diet`로 줄여둔 화면에서 작업하다가 이전 전체 맥락이 필요하거나 불편할 때, **원래 화면 그대로(`/resume <원본ID>`)** 또는 **검색형 채팅 뷰어(`--open`) / 터미널 원문(`--print`)**으로 100% 무손실 복원한다.  
> **자립 실행 엔진**: `./scripts/zzrestore_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜 (3중 복원 모드)

### ① 기본 호출 (`/zz09restore` · `/zzrestore` · `/zz복원`) — 원래 화면 복귀 경로 & 브라우저 뷰어 안내
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --dir "<현재_작업폴더>"
```
- 저장된 원본 대화 ID로 **원래 화면 그대로 돌아가는 `/resume <원본_대화_ID>` 명령**과 `conversation/[NNN]_diet_FULL_*.md` / `.html` 클릭 링크를 즉시 제공한다.

### ② 브라우저 채팅형 전체 모두보기 (`/zz09restore 열기` 또는 `--open`)
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --open
```
- 최상단 1번 턴부터 끝까지 키워드 검색이 가능한 다크 채팅 HTML 뷰어를 기본 브라우저로 즉시 연다.

### ③ 현재 터미널에 원문 직접 출력 (`/zz09restore 터미널` 또는 `--print` / `--tail 100`)
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --print
```

### ④ 저장된 과거 백업 목록 조회 (`/zz09restore 목록` 또는 `--list`)
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --list
```
*(특정 과거 시점 복원 시 `--index <번호>` 지정)*

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (json·pathlib·webbrowser)` | **PSF License (Permissive)** | /zz08diet 백업본 원본 대화 복귀·검색형 HTML 열기·구간 원문 출력 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz복원_적용기법` (APPLIED_TECH_SBOM.md)](../../zz09restore/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 09 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [09] `/zz09restore` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 09 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-09-001"
> ```
