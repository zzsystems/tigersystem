# 📖 `/zzwiki.33.osli` — ZZ-OS `[33]` `/zz33osli` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.32.modal`](../zzwiki.32.modal/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.34.skillsli`](../zzwiki.34.skillsli/README.md)  
> [원본 SKILL.md](../../zz33osli/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz33osli/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.33.osli`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 3) 특화 스튜디오 · 감사 · SOTA 방어막 (`30 ~ 36`)
- **방어막 등급**: 🔍 단순조회 전용 모듈 (Read-Only Lookup)
- **핵심 요약**: tigeros/zzos 등록 모듈 일람·번호 일치(#==/zzNN)·4조1셋트·SBOM 무결성 감사 조회. (/zz33osli · /zzos목록)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz33osli`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzosli`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zzos목록`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zzos목록_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzosli <원하는 작업 내용>` 또는 `/zzos목록 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzosli + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz33osli\scripts\zzosli_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz33osli" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz33osli` · `/zzosli` · `/zzos목록` · `/zzos목록_적용기법`  
> **자립 실행 엔진**: [scripts/zzosli_engine.py](./scripts/zzosli_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz33osli\scripts\zzosli_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz33osli\scripts\zzosli_engine.py" --all
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz33osli\scripts\zzosli_engine.py" --filter "오픈소스"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz33osli" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (json·pathlib·re·argparse)` | **PSF License (Permissive)** | /zzos 4조 1셋트·활성 상태·SBOM 구비 여부 실시간 스캔 및 감사 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zzos목록_적용기법` (APPLIED_TECH_SBOM.md)](../../zz33osli/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 33 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [33] `/zz33osli` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 33 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-33-001"
> ```
