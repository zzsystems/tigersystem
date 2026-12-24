# 📖 `/zzwiki.52.pertcpm` — ZZ-OS `[52]` `/zz52pertcpm` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.51.artsnculture`](../zzwiki.51.artsnculture/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.53.tigerbot`](../zzwiki.53.tigerbot/README.md)  
> [원본 SKILL.md](../../zz52pertcpm/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz52pertcpm/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.52.pertcpm`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: KS A 0005·ISO 5457/7200 A3 공학 도면 양식 PERT-CPM 임계경로 계산·현재단계 표시 엔진. (/zzpertcpm · /zz공정도)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz52pertcpm`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzpertcpm`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz공정도`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz공정도_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzpertcpm <원하는 작업 내용>` 또는 `/zz공정도 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzpertcpm + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz52pertcpm` · `/zzpertcpm` *(활성 표준)* · `/zz공정도` · `/zz공정도_적용기법`  
> **도면 규격 고정**: **KS A 0005**(좌측 25mm 철심여백) · **ISO 5457**(A3 `420×297mm` · 구역좌표 `1~8 × A~F` · 4면 중심마크) · **ISO 7200**(우하단 표준 표제란) · 6칸 AON 노드 · **`★ 현재 진행 단계`** 지시선  
> **자립 실행 엔진**: [scripts/zzpertcpm_engine.py](./scripts/zzpertcpm_engine.py) *(Python 3 stdlib · W3C SVG 2 · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 어느 프로젝트 폴더에서나 PERT_CPM.json 초기화
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" init --dir "<프로젝트폴더>" --title "<프로젝트명>" --days 30

# 2) KS/ISO A3 공정도 출고 (SVG + 4200x2970 PNG + A3 가로 PDF + 정량 요약 MD)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" render --spec "<PERT_CPM.json>" --out-dir "<출력폴더>"

# 3) 현재 단계·진척률 갱신 및 A3 도면 즉시 재작도
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" update --spec "<PERT_CPM.json>" --id N02 --status ACTIVE --pct 50

# 4) 터미널 즉시 공정·임계경로 상태 조회 (미지정 시 현재 폴더 또는 영구등대 마스터 공정 자동 탐지)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" status
```

## 2. 레퍼런스 & 검증 자산 (Progressive Disclosure)
- KS/ISO A3 제도 규격·JSON 스키마·StateGraph: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

_SBOM 표 추출 생략 (원본 APPLIED_TECH_SBOM.md 참조)_

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz공정도_적용기법` (APPLIED_TECH_SBOM.md)](../../zz52pertcpm/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 52 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-23 | ZZ-OS [52] `/zz52pertcpm` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 52 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-52-001"
> ```
