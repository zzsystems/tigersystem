# 📖 `/zzwiki.06.cmd` — ZZ-OS `[06]` `/zz06cmd` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.05.swarm`](../zzwiki.05.swarm/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.07.copy`](../zzwiki.07.copy/README.md)  
> [원본 SKILL.md](../../zz06cmd/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz06cmd/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.06.cmd`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: 규모(S/M/L)별 6대 기법(/grill-me·/plan·/graph·/goal·/loop·/dod) 적응형 지휘 + /zz03twinteam 조건부 자동 연동. (/zz06cmd · /zz커맨드)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz06cmd`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzcmd`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz커맨드`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz커맨드_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzcmd <원하는 작업 내용>` 또는 `/zz커맨드 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzcmd + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\scripts\zzcmd_orchestrator.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz06cmd` · `/zzcmd` · `/zz커맨드` · `/zz커맨드_적용기법`  
> **조건부 `/zz03twinteam` 자동 연동 (부담 0% 설계)**:  
> - **`S` (소형)**: `/zz03twinteam` **OFF** *(초고속 단독 처리)*  
> - **`M` (표준)**: `/zz03twinteam` **경량 레드팀 게이트 ON** *(완료 직전 결함 1회 점검)*  
> - **`L` (대형·고위험)**: `/zz03twinteam` **풀 감독 + 독립 레드팀 자동 ON**  
> **자립 실행 엔진**: [scripts/zzcmd_orchestrator.py](./scripts/zzcmd_orchestrator.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 작업 분석 -> 6대 기법 안배표 + /zz03twinteam 조건부 훅 판정/자동 실행
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\scripts\zzcmd_orchestrator.py" route --task "<작업목표>" --batch 1 --run-twinteam --dir "<작업폴더>"

# 2) /graph Mermaid DAG 생성 · /dod 성적서 · /loop 스마트 루프 판정
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\scripts\zzcmd_orchestrator.py" graph --title "<제목>" --steps "정렬,계획,모듈A,모듈B,통합" --parallel "모듈A,모듈B"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz06cmd\scripts\zzcmd_orchestrator.py" loop-check --iter 1 --max-iter 5 --passed 3 --total 3 --same-error-streak 0
```

## 2. 절대 금지선 & 레퍼런스 (Progressive Disclosure)
- 과잉 프로세스 금지(`S` 작업 트윈팀 OFF) · 동일 에러 3회 비상 브레이크 · 가짜 완료 0% · 무덮어쓰기
- 6대 기법 상세 매트릭스: [references/CMD_MATRIX.md](./references/CMD_MATRIX.md)
- 평가 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "<본폴더>" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·re)` | **PSF License (Permissive)** | S/M/L 규모 자동 판별 및 6대 기법 적응형 오케스트레이션 |
| `Mermaid.js 문법 표준` | **MIT License** | 직렬·병렬·루프·DoD DAG 공정도 텍스트 생성 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz커맨드_적용기법` (APPLIED_TECH_SBOM.md)](../../zz06cmd/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 06 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [06] `/zz06cmd` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 06 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-06-001"
> ```
