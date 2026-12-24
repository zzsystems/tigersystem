# 📖 `/zzwiki.50.skillcreator` — ZZ-OS `[50]` `/zz50skillcreator` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.49.3dmetaverse`](../zzwiki.49.3dmetaverse/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.51.artsnculture`](../zzwiki.51.artsnculture/README.md)  
> [원본 SKILL.md](../../zz50skillcreator/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz50skillcreator/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.50.skillcreator`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: TigerOS v3.0 스킬 생성·REA 추출·재정비·예산 다이어트·Eval/트리거 검증·Dual-Display 공장. (/zz50skillcreator · /zz스킬생성기)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz50skillcreator`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzskillcreator`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz스킬생성기`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz스킬생성기_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzskillcreator <원하는 작업 내용>` 또는 `/zz스킬생성기 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzskillcreator + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz50skillcreator` · `/zzskillcreator` · `/zz스킬생성기` · `/zz스킬생성기_적용기법`  
> **4단 생명주기**: **`[50] /zz50skillcreator`(제조·검증)** ➔ **`[14] /zz14assetization`(봉인)** ➔ **`[15] /zz15skills`(금고)** ➔ **`[16] /zz16callup`(소환)**  
> **2-Plane 원칙**: 공장(Build-Time: REA·EDD·Eval·Compounding)과 현장(Run-Time: 초경량 StateGraph·0.5초 Harness)을 물리 분리해 품질 100%·현장 부담 0%를 달성한다.  
> **자립 실행 엔진**: [scripts/zzskillcreator_engine.py](./scripts/zzskillcreator_engine.py) *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · `$0`)*

---

## 1. 핵심 3모드 실행 프로토콜

```powershell
# [진단] 보유 zzos/zzskills 전수 예산·품질 100점 성적표 발행
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" audit --out "<보고서.md>"

# [문지기] 신규 스킬 zzos vs zzskills 3문항 리트머스 자동 판정 (경계 수호)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" classify --name "<스킬명>" --desc "<설명>" --target zzos

# [제조] Mode A(REA 사례추출) / Mode B(신규) / Mode C(재정비) 3계층 표준 골격 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" scaffold --tier zzskills --domain zz_video --slug "<slug>" --title "<제목>" --dual-display --out "<대상폴더>"

# [그래프] Executable StateGraph 실행 명세 생성·검증·Mermaid 자동 시각화
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" graph --spec "<graph_spec.json>" --mermaid

# [평가] With-Skill vs Without-Skill 정량 벤치마크 + 브라우저 육안 리뷰어(eval_viewer.html) 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" eval --skill-dir "<스킬폴더>" --out-dir "<평가출력폴더>"

# [트리거] description 길이(<=120자)·Positive/Negative 경계·충돌 진단
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" tune-desc --skill-dir "<스킬폴더>"

# [다이어트] 컨텍스트 예산 탈락 0건용 슬림 skills.json 패키지 + 백업/적용 스크립트 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" diet --out-dir "<패키지폴더>"

# [검증] 3계층 규격·description·스크립트 문법·Dual-Display·Clean-Room 일괄 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" verify --skill-dir "<스킬폴더>"

# [유니버설 출고] 1-Source -> 4대 플랫폼(Antigravity CLI 수강생·ChatGPT·Claude·Gemini/Colab) 자동 배포팩
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" export-universal --skill-dir "<스킬폴더>" --out-dir "<배포출력폴더>"
```

---

## 2. 절대 금지선 (Iron Rules)
1. **경계 수호 (`GEMINI.md` 제5조)**: 특정 작품·도메인 사례(`로마의휴일`, `몽골영화` 등)를 `zzos`로 등록하려 하면 `classify` 문지기가 자동 차단하고 `zzskills` 금고로 설득한다.
2. **3계층 점진적 공개 강제**: `description` 120자 이내 · `SKILL.md` 본문 80줄 내외 · 긴 문서/SBOM은 [references/](./references/) · 반복 공정은 `scripts/`로 고정한다.
3. **2027 3단계 온라인 진출 호환**: 작업형 스킬은 [DUAL_DISPLAY_TEMPLATE.html](./references/DUAL_DISPLAY_TEMPLATE.html) (상단 입력 · 하단 좌 Direct / 우 Craft · 각 `⛶ 전체화면`) + ① 모두아이 · ② AWS `zzarchive.kr` · ③ 유튜브 홍보 키트 호환을 기본으로 한다.
4. **무덮어쓰기 & 실측 증거**: 기존 자산 무단 덮어쓰기 0건, 모든 완료 보고는 `verify` + `/zz12dod` 실측 증거로만 제출한다.

---

## 3. 상세 레퍼런스 (필요 시 로드 — Progressive Disclosure)
- **TigerOS v3.0 확장 DB 스키마 (10대 도메인 · 예약 슬롯 · `meta.json` v3.0 · StateGraph)**: [references/SKILL_SCHEMA_V3.json](./references/SKILL_SCHEMA_V3.json)
- **Eval 루브릭 · 트리거 튜닝 · 복리 진화(Compounding) 매뉴얼**: [references/EVAL_RUBRIC.md](./references/EVAL_RUBRIC.md)
- **시그니처 Dual-Display (좌 Direct / 우 Craft + 독립 전체화면) 표준 템플릿**: [references/DUAL_DISPLAY_TEMPLATE.html](./references/DUAL_DISPLAY_TEMPLATE.html)
- **오픈소스 SBOM & Clean-Room 법적 근거**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 구성 요소 | 버전 / 규격 | 라이선스 | Clean-Room 독자 구현 용도 |
| :--- | :--- | :--- | :--- |
| **Python 3 Standard Library** (`pathlib`, `json`, `re`, `ast`, `html`, `argparse`, `datetime`, `shutil`, `hashlib`) | Python 3.x | **PSF** | `zzskillcreator_engine.py` 8대 자립 서브커맨드(감사·문지기·스캐폴드·StateGraph·Eval·트리거·다이어트·검증) 외부 패키지 0개 구현 |
| **W3C HTML5 / CSS3 / ES2024 / Fullscreen API** | W3C / ECMA Standard | **Open Standard** | 외부 CDN 0건 자립형 `DUAL_DISPLAY_TEMPLATE.html`(상단 입력 · 하단 좌 Direct / 우 Craft · 각 패널 독립 전체화면) 및 `eval_viewer.html` |
| **JSON (RFC 8259) & Markdown / Mermaid Syntax** | IETF / Open Standard | **Open Standard** | `SKILL_SCHEMA_V3.json`, `meta.json` v3.0, `evals.json`, Executable StateGraph 명세 및 자동 DAG 시각화 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz스킬생성기_적용기법` (APPLIED_TECH_SBOM.md)](../../zz50skillcreator/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 50 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-23 | ZZ-OS [50] `/zz50skillcreator` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 50 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-50-001"
> ```
