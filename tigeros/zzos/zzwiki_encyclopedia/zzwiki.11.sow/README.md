# 📖 `/zzwiki.11.sow` — ZZ-OS `[11]` `/zz11sow` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.10.nightmode`](../zzwiki.10.nightmode/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.12.dod`](../zzwiki.12.dod/README.md)  
> [원본 SKILL.md](../../zz11sow/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz11sow/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.11.sow`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [11] 공식 과업지시서(Statement of Work) 발행·기준선 고정 엔진(/zz11sow · /zzsow · /zz과업지시서 · 통용 /zz과업지시). 작업 착수 전 목표·범위·제외사항·필수 산출물(D01..DK)·정량 완료기준(C01..CM)을 prompt/[001]~[999]_sow_*.md로 구조화 저장하고, 짝꿍 /zz12dod(/zzdod·/zz완료체크)와 1:1 자동 연동한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz11sow`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzsow`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz과업지시서`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz과업지시서_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzsow <원하는 작업 내용>` 또는 `/zz과업지시서 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzsow + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz11sow\scripts\zzsow_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz11sow" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz11sow`**
> - **영문형**: **`/zzsow`** *(Statement of Work)*
> - **한글형**: **`/zz과업지시서`** *(통용 키워드: `/zz과업지시`)*
> - **짝꿍 완료검증**: **`/zz12dod`** (`= /zzdod` · `/zz완료체크`)
>
> **단독 책임**: 작업 시작 전 본부장님의 과업을 **목표 · 포함/제외 범위 · 필수 산출물(`D01..DK`) · 정량 완료 기준(`C01..CM`) · 제약 조건**으로 명확히 문서화하여 `prompt/[NNN]_sow_<제목>.md`에 고정하고, 완료 시 `/zz12dod`가 1:1로 자동 채점할 수 있는 기준선을 수립한다.  
> **자립 실행 엔진**: `./scripts/zzsow_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜

```powershell
# 1) 신규 과업지시서(SOW) 발행 -> prompt/[NNN]_sow_<제목>.md (덮어쓰기 0%)
python "<본_스킬폴더>\scripts\zzsow_engine.py" create `
  --dir "<현재_작업폴더>" `
  --title "<과업 제목>" `
  --goal "<핵심 목표>" `
  --deliverables "산출물1|산출물2" `
  --criteria "합격기준1|합격기준2|합격기준3" `
  --stage 3

# 2) 현재 활성 과업지시서(SOW) 기준선 확인
python "<본_스킬폴더>\scripts\zzsow_engine.py" show --dir "<현재_작업폴더>"

# 3) 과업지시서 발행 이력 목록 조회
python "<본_스킬폴더>\scripts\zzsow_engine.py" list --dir "<현재_작업폴더>"
```

---

## 2. `/zz11sow` ↔ `/zz12dod` 1:1 계약-검증 사이클
1. **착수 (`/zz11sow`)**: 과업 목표·산출물(`D01..DK`)·완료 기준(`C01..CM`)을 `prompt/[NNN]_sow_*.md`에 확정 *(내부 `SOW_JSON` 내장 → 외부 DB 의존 0건)*
2. **수행**: 확정된 SOW 범위를 벗어나지 않고 작업 수행 (필요 시 `/zz03twinteam` · `/zz05swarm` · `/zz06cmd` 활용)
3. **검증 (`/zz12dod`)**: 본 SOW의 `C01..CM`을 1:1 자동 로드하여 실측 증거 대조 후 `result/[NNN]_dod_*_완료성적서.md` 발행 → 본부장님 최종 재가

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (json·datetime·pathlib·re)` | **PSF License (Permissive)** | 과업지시서(SOW) 구조화 발행 및 내장 SOW_JSON 기준선 고정 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz과업지시서_적용기법` (APPLIED_TECH_SBOM.md)](../../zz11sow/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 11 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [11] `/zz11sow` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 11 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-11-001"
> ```
