# 📖 `/zzwiki.61.smartnotebook` — ZZ-OS `[61]` `/zz61smartnotebook` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.60.smartresearch`](../zzwiki.60.smartresearch/README.md) &nbsp;|&nbsp; ▶ 다음 없음  
> [원본 SKILL.md](../../zz61smartnotebook/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz61smartnotebook/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.61.smartnotebook`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: $0 Clean-Room 멀티소스 지식 노트북·6대 KPI 인포그래픽·12장 편집가능 PPTX·오디오 대담 통합 변환 엔진. (/zzsmartnotebook · /zz스마트노트북)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz61smartnotebook`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzsmartnotebook`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz스마트노트북`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz스마트노트북_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzsmartnotebook <원하는 작업 내용>` 또는 `/zz스마트노트북 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzsmartnotebook + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook\scripts\zzsmartnotebook_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz61smartnotebook` · `/zzsmartnotebook` · `/zz스마트노트북` · `/zz스마트노트북_적용기법`  
> **브랜드 통일 표준**: 외부 노트북 서비스 명칭을 쓰지 않고 **100% Clean-Room 독자 브랜드 `SmartNotebook`**으로 통일 · `/zz60smartresearch`(`/zzsmartresearch`)와 네이티브 직결  
> **자립 실행 엔진**: [scripts/zzsmartnotebook_engine.py](./scripts/zzsmartnotebook_engine.py) *(Python 3 stdlib + MIT `python-pptx` · 외부 CDN 0건 · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 모듈 정보 및 무손실 탑재 10대 시각·슬라이드 변환 기법 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook\scripts\zzsmartnotebook_engine.py" info
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook\scripts\zzsmartnotebook_engine.py" techniques

# 2) 임의의 보고서(.md/.pdf/.txt) -> SmartNotebook 소스팩(.md) + 인포그래픽 보드(.html) + 12장 편집가능 PPTX(.pptx) 즉시 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook\scripts\zzsmartnotebook_engine.py" convert --input "<원본파일>" --topic "<주제>" --out "<출력접두사>"

# 3) 모듈 자가 무결성 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook\scripts\zzsmartnotebook_engine.py" verify
```

## 2. 절대 불변 5대 철칙
1. **수집 단계부터 시각 재료 사전 구조화 (Visual-First)**: 6대 Hero KPI 빅넘버 · 연도별 시계열 타임라인 · 좌우 대립 구도(기대 vs 현실 · 한국 vs 글로벌) · 12장 결론형 슬라이드 스토리보드를 최상단에 고정 배치.
2. **1클릭 3종 동시 출고**: ① SmartNotebook 최적화 통합 소스팩(`.md`) + ② Zero-CDN 인터랙티브 인포그래픽 보드(`.html`) + ③ 100% 수정가능 16:9 네이티브 PowerPoint(`.pptx`).
3. **3종 맞춤 프롬프트 기본 탑재**: 슬라이드 덱용 · 1페이지 인포그래픽용 · 2인 애널리스트 오디오 대담용 한국어 프롬프트를 자동 생성해 어떤 AI 노트북 도구에서도 1클릭 복붙 활용.
4. **환각 0% & `/zz58humanprompt` 준수**: 입력 원문에 실측된 숫자와 `[출처]` 번호만 인용하고 12대 AI 클리셰(`혁신적인·패러다임·획기적인` 등) `0건` 유지.
5. **Clean-Room `$0` 주권**: 타사 상표·코드·UI 복제 `0%`, 유료 API 강제 락인 `0건`, `/zz60smartresearch` 웹앱 및 AWS `zzarchive.kr` `#021`과 완전 연동.

## 3. 상세 레퍼런스 (Progressive Disclosure)
- **10대 변환 기법 완전 명세**: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- **평가·트리거 시험지**: [evals/evals.json](./evals/evals.json)
- **오픈소스 SBOM & Clean-Room 근거**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` + `/zz58humanprompt` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

_SBOM 표 추출 생략 (원본 APPLIED_TECH_SBOM.md 참조)_

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz스마트노트북_적용기법` (APPLIED_TECH_SBOM.md)](../../zz61smartnotebook/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 61 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-27 | ZZ-OS [61] `/zz61smartnotebook` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 61 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-61-001"
> ```
