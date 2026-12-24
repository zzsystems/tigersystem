# 📖 `/zzwiki.51.artsnculture` — ZZ-OS `[51]` `/zz51artsnculture` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.50.skillcreator`](../zzwiki.50.skillcreator/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.52.pertcpm`](../zzwiki.52.pertcpm/README.md)  
> [원본 SKILL.md](../../zz51artsnculture/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz51artsnculture/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.51.artsnculture`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: THE LAB 모티브 독자 예술·문화유산 5대 실험실(AI 파사드·4면 홀로그램·기가픽셀·사운드·XR) Dual-Display 스튜디오. (/zz51artsnculture · /zz아트앤컬쳐)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz51artsnculture`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzartsnculture`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz아트앤컬쳐`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz아트앤컬쳐_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzartsnculture <원하는 작업 내용>` 또는 `/zz아트앤컬쳐 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzartsnculture + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\scripts\zzartsnculture_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz51artsnculture` · `/zzartsnculture` · `/zz아트앤컬쳐` · `/zz아트앤컬쳐_적용기법`  
> **콘셉트**: THE LAB 실험실 패러다임을 100% Clean-Room `$0` 오픈소스로 독자 재탄생시킨 **5대 미래 예술·문화유산 실험실**  
> **연동 게임기**: `/zz20diorama` · `/zz21panorama` · `/zz37craft(d)` · `/zz38craft(v)` · `/zz48awsupload` · `/zz493dmetaverse`  
> **개별 작품 저장**: 작품별 사례(`전주전동성당`, `경복궁`, `콜로세움` 등)는 `tigeros/zzskills` 금고에 카트리지로 무한 축적  
> **자립 실행 엔진**: [scripts/zzartsnculture_engine.py](./scripts/zzartsnculture_engine.py) *(Python 3 stdlib · 외부 CDN 0건 · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 5대 실험실 Dual-Display 웹앱(좌 Direct / 우 Craft + 각 ⛶ 전체화면 + 4면 홀로그램 + AI 파사드 + Web Audio 신스) 빌드
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\scripts\zzartsnculture_engine.py" build --out-dir "<출력폴더>" --title "<실험실 제목>" --artwork "<작품명>"

# 2) 2027 4단계 온라인 출고 키트(모두아이·AWS·유튜브 3~5분 대본·쇼츠 훅·업로드 메타) 동시 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\scripts\zzartsnculture_engine.py" launch-kit --out-dir "<출력폴더>" --artwork "<작품명>"

# 3) 외부 CDN 0건 · 독립 전체화면 · 5대 실험실 모듈 정량 하네스 실측 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\scripts\zzartsnculture_engine.py" harness --dir "<출력폴더>"
```

## 2. 5대 독자 실험실 & 레퍼런스 (Progressive Disclosure)
- **Lab 01 기가픽셀·색채 DNA** · **Lab 02 AI 미디어 파사드** · **Lab 03 4면 피라미드 홀로그램** · **Lab 04 그림→음악 Web Audio 신스** · **Lab 05 3D/XR 포켓 갤러리**
- 상세 설계·CC0 무료 박물관 API 목록: [references/LAB_ARCHITECTURE.md](./references/LAB_ARCHITECTURE.md)
- Executable StateGraph 명세: [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가 시험지 & Clean-Room SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 구성 요소 | 규격 / 라이선스 | Clean-Room 독자 구현 용도 |
| :--- | :--- | :--- |
| **Python 3 Standard Library** | **PSF** | `zzartsnculture_engine.py` 5대 실험실 웹앱 빌더·4단계 출고 키트·하네스 검증기 (외부 패키지 0개) |
| **W3C HTML5 Canvas 2D / WebGL2 / Fullscreen API** | **W3C Open Standard** | 외부 CDN 0건 자립형 Dual-Display(좌 Direct / 우 Craft + 독립 전체화면), AI 미디어 파사드 프로젝션, 4면 피라미드 홀로그램, 3D 투시 회전 |
| **W3C Web Audio API** | **W3C Open Standard** | 외부 음원 파일 0건 실시간 5음계(국악)·클래식·앰비언트 신스 — 작품/건축 색채 클릭 연주 실험 |
| **CC0 Public Domain Open Museum APIs** | **CC0 / 공공누리 제1유형** | The Met Open Access · Smithsonian Open Access · 국립중앙박물관 e뮤지엄 합법 무료 데이터 연계 슬롯 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz아트앤컬쳐_적용기법` (APPLIED_TECH_SBOM.md)](../../zz51artsnculture/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 51 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-23 | ZZ-OS [51] `/zz51artsnculture` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 51 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-51-001"
> ```
