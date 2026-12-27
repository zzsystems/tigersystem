# 📖 `/zzwiki.60.smartresearch` — ZZ-OS `[60]` `/zz60smartresearch` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.59.smartbook`](../zzwiki.59.smartbook/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.61.smartnotebook`](../zzwiki.61.smartnotebook/README.md)  
> [원본 SKILL.md](../../zz60smartresearch/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz60smartresearch/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.60.smartresearch`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: $0 무제한 10축 150+직접URL·100+도메인·원문정독·A++교차검증·1클릭 MD/PDF 딥리서치 스튜디오. (/zzsmartresearch · /zz스마트리서치)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz60smartresearch`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzsmartresearch`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz스마트리서치`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz스마트리서치_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzsmartresearch <원하는 작업 내용>` 또는 `/zz스마트리서치 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzsmartresearch + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\api_research_serverless.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz60smartresearch` · `/zzsmartresearch` · `/zz스마트리서치` · `/zz스마트리서치_적용기법`  
> **순수 범용 14대 기법 결정체**: 비용 `$0.00` 무제한 · 외부 CDN `0건` · 유료 API 락인 `0%` · 110항목 실측 **D01~D04 `95.6%` / 문서 `107.5%` / 종합 `124.0%`** (vs Gemini 원본)  
> **자립 실행 엔진**: [scripts/zzsmartresearch_engine.py](./scripts/zzsmartresearch_engine.py) *(Python 3 stdlib + 선택적 BS4[MIT]/PyMuPDF · `$0`)*  
> **범용 웹앱 본체**: [scripts/zzsmartresearch_webapp.html](./scripts/zzsmartresearch_webapp.html) *(Zero-CDN 단일 파일 배포 가능)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 모듈 정보 및 무손실 탑재 14대 핵심 기법 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" info
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" techniques

# 2) 새 프로젝트 폴더에 일반 배포용 zzDeepResearch Studio v5.0 즉시 설치
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" scaffold --dir "<대상폴더>"

# 3) 로컬 무제한 서버 즉시 실행 (10축 150+ 직접URL · 100+ 고유도메인 · 원문정독 · 1클릭 MD/PDF)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" serve --port 8787 --open

# 4) 터미널 배치 심층 리서치 (.md + .pdf + .json 자동 생성) 및 자가 무결성 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" run --topic "<주제>" --out "<출력접두사>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" verify
```

## 2. 절대 불변 5대 철칙
1. **직접 원문 URL & 도메인 다양성 상한제**: 리다이렉트 래퍼 `0건` · 일반 도메인 최대 2건 / 애그리게이터 최대 1건 제한으로 **100+ 고유 직접 퍼블리셔 도메인** 확보.
2. **4-Round 재귀 탐색 & 병렬 원문 정독**: 10축 단문 병렬 뉴스(한·영) + 학술(OpenAlex·CrossRef·arXiv·EPMC) + GitHub + 위키(규정 UA) + 엔티티 재귀 추적 + **상위 85페이지 Full-Text 병렬 정독**.
3. **6대 정량 팩트 교차·상충 검증 & `A++` 인장**: 투자·비율·출하·공학·경제성·표준 6대 정량 지표 채굴, 다중 도메인 교차검증/상충 양면검증 자동 판별, 깨진 각주 `0건` 자동 감사.
4. **무보일러플레이트 한국어 소화 & `/zz58humanprompt` 5대 코드**: 10개 장 고유 전개(반복 문장 `0건`), `KILLCRITIC`·`X10THINK`·`/HUMAN`·`ALT3`·`ELI10` 및 AI 클리셰 `0점` 자동 순화.
5. **Dual-Mode 0-에러 & 5종 즉시 출판**: 로컬 서버(12초 완주 · 무헤더 A4 PDF) + 정적 `file://` 단독 실행 모두 콘솔 에러 `0건`, 1클릭 `[⬇ MD]` / `[⬇ PDF]` / HTML / 16:9 슬라이드 / JSON 출판.

## 3. 상세 레퍼런스 (Progressive Disclosure)
- **14대 기법 완전 명세 & 110항목 실측 근거**: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- **평가·트리거 시험지**: [evals/evals.json](./evals/evals.json)
- **오픈소스 SBOM & Clean-Room 5중 방어**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` + `/zz58humanprompt` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

_SBOM 표 추출 생략 (원본 APPLIED_TECH_SBOM.md 참조)_

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz스마트리서치_적용기법` (APPLIED_TECH_SBOM.md)](../../zz60smartresearch/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 60 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-27 | ZZ-OS [60] `/zz60smartresearch` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 60 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-60-001"
> ```
