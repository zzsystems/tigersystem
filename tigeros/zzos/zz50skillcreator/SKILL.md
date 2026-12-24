---
name: zz50skillcreator
description: "TigerOS v3.0 스킬 생성·REA 추출·재정비·예산 다이어트·Eval/트리거 검증·Dual-Display 공장. (/zz50skillcreator · /zz스킬생성기)"
---

# /zz50skillcreator (= /zzskillcreator · /zz스킬생성기) — TigerOS v3.0 메타 스킬 제조·검증 공장 (`v3.0`)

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

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- **적용 엔진**: `/zz36sota` (`/zzsota` · `/zz오픈탑`) + `/zz19opensource` (`/zzopensource` · `/zz오픈소스`)
- **동등·초월 품질 (`G1`) · 비용 `$0` (`G2`) · Clean-Room 5중 방어 (`G3`)**: Python 3 stdlib(PSF) · W3C HTML5/CSS3/ES2024 · Open Standards 전용. Copyleft 혼입 `0건`, 타사 복제 `0건`.
  ```powershell
  python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator" --with-opensource
  ```
