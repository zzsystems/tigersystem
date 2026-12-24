# 📖 `/zzwiki.46.wiki` — ZZ-OS `[46]` `/zz46wiki` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.45.craft(d.html)`](../zzwiki.45.craft%28d.html%29/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.47.storybook`](../zzwiki.47.storybook/README.md)  
> [원본 SKILL.md](../../zz46wiki/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz46wiki/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.46.wiki`** · **현재 진화 버전**: **`v1.1`** · **누적 실전 사례**: **`1건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: 전 ZZ-OS 모듈 백과사전 자동 동기화·실전 사례 누적·스킬 진화 이력 영구 축적 위키 엔진. (/zz46wiki · /zz위키)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz46wiki`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzwiki`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz위키`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz위키_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzwiki <원하는 작업 내용>` 또는 `/zz위키 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzwiki + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz46wiki` · `/zzwiki` · `/zz위키` · `/zz위키_적용기법`  
> **자립 실행 엔진**: [scripts/zzwiki_engine.py](./scripts/zzwiki_engine.py) *(Python 3 stdlib · `$0`)*
> **Dual-Display 표준**: 상단 공통 입력 ➔ 하단 좌(`Direct`) / 우(`Craft`) + 각 패널 `[ ⛶ 전체화면 ]` · 3단계 출고(모두아이·AWS·유튜브)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (argparse·json·pathlib·re·datetime·urllib.parse)` | **PSF License (Permissive)** | 전 모듈 `SKILL.md`/`SBOM` 파싱 · 백과사전 `README.md` 자동 빌드 · 사례/고도화 JSON 영구 축적 · 검색·무결성 감사 |
| `CommonMark · GitHub Flavored Markdown (GFM)` | **Open Spec / Permissive** | GitHub 웹 및 로컬 `/zz18mdreader` 어디서나 즉시 렌더링되는 표준 백과사전 문서 포맷 |
| `ZZ-OS 레지스트리 (zzos_4set_registry.json)` | **TigerSYSTEM Clean-Room Spec** | `01~NN` 전 모듈 번호·4조1셋트·방어막 정책 단일 원천 자동 동기화 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz위키_적용기법` (APPLIED_TECH_SBOM.md)](../../zz46wiki/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
### `CASE-46-001` — ZZ-OS 01~46 살아있는 백과사전 최초 전권 편찬 및 공개 배포 (2026-12-18)
- **적용 상황·방법**: zzos_4set_registry.json 단일 원천에서 zzwiki.01.basecamp ~ zzwiki.46.wiki 전권 README 자동 생성 및 WIKI_EVOLUTION_LOG.json 무손실 축적 체계 가동
- **실측 결과**: 46/46권 README 완비 · 개인경로 0건 · 재빌드 후 누적사례/진화이력 100% 보존 확인
- **핵심 교훈(고도화 포인트)**: 정적 매뉴얼과 동적 사례DB(WIKI_EVOLUTION_LOG.json)를 분리해야 새 모듈 추가·재빌드 시에도 누적 지식이 1바이트도 유실되지 않는다
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [46] `/zz46wiki` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
| **`v1.1`** | 2026-12-18 | show --open 및 open 명령(/zz18mdreader 전용 뷰어 직결) + Windows CP949 PowerShell 기호 무손실 자동 치환 출력(safe_print) 탑재 | `CASE-46-001` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 46 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-46-001"
> ```
