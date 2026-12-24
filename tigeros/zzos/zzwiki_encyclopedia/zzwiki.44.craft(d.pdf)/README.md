# 📖 `/zzwiki.44.craft(d.pdf)` — ZZ-OS `[44]` `/zz44craft(d.pdf)` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.43.craft(mds)`](../zzwiki.43.craft%28mds%29/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.45.craft(d.html)`](../zzwiki.45.craft%28d.html%29/README.md)  
> [원본 SKILL.md](../../zz44craft%28d.pdf%29/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz44craft%28d.pdf%29/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.44.craft(d.pdf)`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 4) 전통 장인 방식 결정론 마스터 시리즈 (`37 ~ 45`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: 클릭 버튼·AcroForm·다중 북마크 양방향 이동 동적 인터랙티브 PDF 7단계 장인 제작 엔진. (/zz44craft(d.pdf) · /zz장인정신(d.pdf))

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz44craft(d.pdf)`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzcraft(d.pdf)`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz장인정신(d.pdf)`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz장인정신(d.pdf)_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzcraft(d.pdf) <원하는 작업 내용>` 또는 `/zz장인정신(d.pdf) <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzcraft(d.pdf) + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz44craft(d.pdf)\scripts\zzcraft_dpdf_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz44craft(d.pdf)" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz44craft(d.pdf)` · `/zzcraft(d.pdf)` · `/zz장인정신(d.pdf)` · `/zz장인정신(d.pdf)_적용기법`  
> **자립 실행 엔진**: [scripts/zzcraft_dpdf_engine.py](./scripts/zzcraft_dpdf_engine.py) *(Python 3 stdlib · `$0`)*
> **Dual-Display 표준**: 상단 공통 입력 ➔ 하단 좌(`Direct`) / 우(`Craft`) + 각 패널 `[ ⛶ 전체화면 ]` · 3단계 출고(모두아이·AWS·유튜브)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz44craft(d.pdf)\scripts\zzcraft_dpdf_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz22hada\scripts\zz_dual_hub_builder.py" build --domain d.pdf --out-dir "<출력폴더>"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz44craft(d.pdf)" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·pathlib·re)` | **PSF License (Permissive)** | 동적 PDF 설계·`NAV_GRAPH.json` 생성 · PDF `/Link`/`/GoTo`/`/URI`/`/AcroForm`/`/Widget`/`/Outlines` 정량 QA 실측 |
| `ReportLab` | **BSD-3** | 초고밀도 클릭 버튼(`linkRect`/`linkURL`), 다중 계층 북마크(`bookmarkPage`), AcroForm 체크박스·입력란·서명 위젯 생성 |
| `Typst` | **Apache-2.0** | `ISO PDF/A-2a + PDF/UA-1` 전자태그 호환 내부 `<label>` 점프 동적 마스터북 컴파일 |
| `pypdf · pikepdf · qpdf (CLI 격리)` | **BSD-3 / MPL-2.0 / Apache-2.0** | PDF 어노테이션·링크·북마크 후가공 및 무손실 구조 최적화 |
| `Matplotlib · Pillow · CairoSVG · Noto Sans KR / Pretendard` | **PSF / MIT / SIL OFL 1.1** | 300-DPI 도면·UI 버튼 그래픽 및 한글 `0-Tofu` 오픈 폰트 임베딩 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz장인정신(d.pdf)_적용기법` (APPLIED_TECH_SBOM.md)](../../zz44craft%28d.pdf%29/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 44 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [44] `/zz44craft(d.pdf)` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 44 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-44-001"
> ```
