# 📖 `/zzwiki.10.nightmode` — ZZ-OS `[10]` `/zz10nightmode` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.09.restore`](../zzwiki.09.restore/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.11.sow`](../zzwiki.11.sow/README.md)  
> [원본 SKILL.md](../../zz10nightmode/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz10nightmode/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.10.nightmode`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: 야간·대용량 무중단 연속작업(DAG·병렬·목표완주·절전차단) 통합 관제 사령부. (/zz10nightmode · /zz야간작업)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz10nightmode`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zznightmode`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz야간작업`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz야간작업_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zznightmode <원하는 작업 내용>` 또는 `/zz야간작업 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zznightmode + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode\scripts\zznightmode_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz10nightmode` · `/zznightmode` · `/zz야간작업` · `/zz야간작업_적용기법`  
> **자립 실행 엔진**: [scripts/zznightmode_engine.py](./scripts/zznightmode_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode\scripts\zznightmode_engine.py"
python "<본_스킬폴더>\scripts\zznightmode_engine.py" on --dir "<현재_작업폴더>"
python "<본_스킬폴더>\scripts\zznightmode_engine.py" plan --dir "<현재_작업폴더>" --goal "<야간목표>" --workers 4 --edges "S1_규격확정->P1_배치A,S1_규격확정->P2_배치B,P1_배치A->S2_통합검증,P2_배치B->S2_통합검증,S2_통합검증->S3_아침보고서"
python "<본_스킬폴더>\scripts\zznightmode_engine.py" dag --edges "A->B,B->C,B->D,C->E,D->E"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz10nightmode" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 + Windows powercfg` | **PSF / OS Built-in** | AC 절전·최대절전·디스크 대기 0분 무중단 세팅 및 원복 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz야간작업_적용기법` (APPLIED_TECH_SBOM.md)](../../zz10nightmode/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 10 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [10] `/zz10nightmode` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 10 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-10-001"
> ```
