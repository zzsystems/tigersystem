# 📖 `/zzwiki.12.dod` — ZZ-OS `[12]` `/zz12dod` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.11.sow`](../zzwiki.11.sow/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.13.xray`](../zzwiki.13.xray/README.md)  
> [원본 SKILL.md](../../zz12dod/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz12dod/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.12.dod`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [12] 공식 완료 기준 실측 체크 & 성적서 발행 엔진(/zz12dod · /zzdod · /zz완료체크 · Definition of Done). 짝꿍 /zz11sow(/zzsow·/zz과업지시서)에 고정된 완료 기준(C01..CM)을 1:1 자동 로드하여 실측 증거와 물리 산출물을 대조 채점하고, 증거 없는 가짜 완료를 0% 차단한 뒤 result/[001]~[999]_dod_*_완료성적서.md를 발행한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz12dod`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzdod`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz완료체크`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz완료체크_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzdod <원하는 작업 내용>` 또는 `/zz완료체크 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzdod + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz12dod\scripts\zzdod_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz12dod" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz12dod`**
> - **영문형**: **`/zzdod`** *(Definition of Done)*
> - **한글형**: **`/zz완료체크`**
> - **짝꿍 과업지시서**: **`/zz11sow`** (`= /zzsow` · `/zz과업지시서`)
>
> **단독 책임**: `/zz11sow`에서 설정한 과업지시서의 모든 완료 기준(`C01..CM`)과 산출물을 **1:1로 자동 대조·실측 검증**하여, 증거 없는 거짓 완료를 원천 차단하고 **`result/[NNN]_dod_<과업명>_완료성적서.md`**를 발행한다.  
> **자립 실행 엔진**: `./scripts/zzdod_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜

```powershell
# 1) 현재 폴더의 활성 SOW(prompt/*_sow_*.md)에서 1:1 완료체크 기준 자동 로드
python "<본_스킬폴더>\scripts\zzdod_engine.py" template --dir "<현재_작업폴더>"

# 2) 실측 증거 + 물리 파일 검증으로 1:1 채점 및 result/[NNN]_dod_*_완료성적서.md 발행
python "<본_스킬폴더>\scripts\zzdod_engine.py" check `
  --dir "<현재_작업폴더>" `
  --verify-paths "result/[001]_산출물.md" `
  --results "C01=PASS:파일 2,410 bytes 확인|C02=PASS:pytest 12/12 통과|C03=PASS:audit 0-Duplicate" `
  --save
```

---

## 2. Zero Fake Pass Guard (가짜 완료 0% 차단 원칙)
1. **기본값 미검증(`PENDING`)**: 실측 결과에 포함되지 않은 SOW 항목은 자동으로 불합격 처리한다.
2. **빈 증거 자동 반려**: `PASS:`처럼 실측 증거가 비어 있으면 엔진이 자동으로 **`FAIL (증거 미제출 — 가짜 완료 차단)`**으로 강등한다.
3. **물리 파일 실측**: `--verify-paths`에 지정된 파일이 없거나 `0 bytes`이면 즉시 `FAIL` 판정한다.
4. **최종 선포권 보존**: DoD 100% `PASS` 성적서 발행 후에도 최종 **"개발완료" 선포는 오직 본부장님**께 상신한다.

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (json·os·pathlib·re)` | **PSF License (Permissive)** | SOW 기준 1:1 실측 검증·물리파일 크기 검사·가짜완료 0% 차단 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz완료체크_적용기법` (APPLIED_TECH_SBOM.md)](../../zz12dod/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 12 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [12] `/zz12dod` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 12 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-12-001"
> ```
