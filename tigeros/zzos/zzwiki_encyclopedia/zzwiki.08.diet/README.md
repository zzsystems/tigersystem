# 📖 `/zzwiki.08.diet` — ZZ-OS `[08]` `/zz08diet` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.07.copy`](../zzwiki.07.copy/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.09.restore`](../zzwiki.09.restore/README.md)  
> [원본 SKILL.md](../../zz08diet/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz08diet/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.08.diet`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [08] 공식 터미널 대화 경량화·상세저장 엔진(/zz08diet · /zzdiet · /zz다이어트). 터미널 대화가 길어져 글씨가 깨지거나 버벅일 때 현재 대화 전체를 conversation/[001]~[999]에 100% 상세 저장하고, 작업 리듬이 끊이지 않도록 최근 N단계(기본 5단계=10턴) 맥락을 남겨 화면을 경량화한다. 불편 시 짝꿍 /zz09restore(/zzrestore·/zz복원)로 원래 화면 100% 복원.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz08diet`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzdiet`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz다이어트`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz다이어트_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzdiet <원하는 작업 내용>` 또는 `/zz다이어트 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzdiet + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz08diet\scripts\zzdiet_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz08diet" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz08diet`**
> - **영문형**: **`/zzdiet`**
> - **한글형**: **`/zz다이어트`**
> - **짝꿍 복원 명령**: **`/zz09restore`** (`= /zzrestore` · `/zz복원`)
>
> **단독 책임**: 터미널 대화가 길어져 글씨가 엉망이 되거나 입력이 버벅일 때, 또는 전체 작업과정을 영구 보존할 때 **`transcript_full.jsonl` 기반으로 사용자 발화·어시스턴트 응답·도구 호출·실행 출력까지 토씨 하나 빠뜨리지 않고 100% 원문 무손실로 `conversation/[001]~[999]`에 저장**하고, 작업 리듬 유지용 최근 `N`단계(기본 5단계 = 10턴)를 승계한다.  
> **자립 실행 엔진**: `./scripts/zzdiet_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 0. [절대 헌법] `conversation/` 100% 토씨 무손실 원문 기록 원칙 (요약 절대 금지)
1. **요약본 대체 절대 금지 (`0%`)**: `conversation/` 폴더에 대화·작업과정을 저장할 때 임의로 요약·축약·생략하는 행위를 절대 금지한다.
2. **`transcript_full.jsonl` 1순위 직결**: 축약본(`transcript.jsonl`)보다 완전 원문(`transcript_full.jsonl`)을 1순위로 파싱하여 **① 모든 사용자 발화(100%) ② 모든 어시스턴트 최종 응답(100%) ③ 모든 도구 호출(`tool_calls` + 인자) ④ 모든 명령·도구 실행 출력(`GENERIC`) ⑤ 시스템 알림(`SYSTEM_MESSAGE`)**을 타임라인 순서대로 100% 원문 보존한다 *(내부 `thinking` 블록 제외)*.
3. **1:1 원문 일치 실측 보장**: 저장된 `FULL.md`에 원본의 모든 사용자 발화와 어시스턴트 응답이 토씨 하나 누락 없이 포함됨을 엔진이 자동 검증(`verbatim_lossless: true`)하며, 기존 `[001]~[999]` 파일을 절대 덮어쓰지 않는다.

---

## 1. 호출 즉시 실행 프로토콜 (100% 비파괴 · 덮어쓰기 0%)

```powershell
# 기본 실행: 최근 5단계(10턴) 리듬 유지 + 현재 폴더 conversation/[NNN] 3종 상세 저장
python "<본_스킬폴더>\scripts\zzdiet_engine.py" --dir "<현재_작업폴더>" --keep-steps 5
```

### 자동 생성되는 3종 파일 (`conversation/` 연속 순차 채번 — `/zz01basecamp` 100% 호환)
1. **`conversation/[NNN]_diet_FULL_<시각>.md`**: 1번 턴~현재까지 전체 대화·도구호출·실행결과 **100% 토씨 무손실 원문** (`transcript_full.jsonl` 1순위)
2. **`conversation/[NNN+1]_diet_FULL_<시각>.html`**: 키워드 실시간 검색·도구 로그 펼침 가능한 다크 채팅 뷰어 (100% 원문 수록)
3. **`conversation/[NNN+2]_diet_HANDOFF_<시각>.md`**: 작업 리듬 유지용 **최근 N단계 원문 + 원본 대화 ID** 승계 문서

*(원본 `transcript.jsonl` 및 복원 포인터는 `%USERPROFILE%\.gemini\zzos\diet_vault\latest_diet_state.json`에도 이중 보존되며, Antigravity 시스템 원본 로그는 1바이트도 훼손하지 않는다.)*

---

## 2. 실제 화면 길이 축소 & 복원 안내 (실행 직후 필수 브리핑)
1. **저장 완료 링크 3종**(`FULL.md`, `FULL.html`, `HANDOFF.md`)과 **최근 N단계 핵심 리듬 요약**을 간결하게 브리핑한다.
2. **화면 길이 축소 2가지 방법**을 즉시 제공한다:
   - **① 현재 창 유지 경량화**: 입력창에 **`/compact`** 실행으로 AI 문맥 즉시 압축
   - **② 완전 0줄 새 창 진입 (글씨 깨짐·버벅임 근본 해결)**: 출력된 `agy "핸드오프 파일 읽고 이어 진행..."` 1줄 실행(또는 외부 터미널에서 `zzdiet_engine.py --fresh`) → 스크롤 0줄 초경량 화면 + 최근 N단계 리듬 100% 승계
3. **원래 화면 복원 안내**: 줄어든 화면이 불편하면 언제든 **`/zz09restore`** (`=/zzrestore` · `/zz복원`) 또는 **`/resume <원본_대화_ID>`**로 다이어트 전 원래 화면 그대로 100% 복원 가능함을 안내한다.
4. **한글 뭉침 자동 방어 (`/zz17wthangeul` 내장)**: 다이어트 실행 시 인접 `zz17wthangeul/scripts/zzwthangeul_engine.py apply --quiet`를 자동 호출하여 대화 경량화와 함께 CLI 한글 자모분리·뭉침 방지 설정을 항상 유지한다.

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (json·html·pathlib·shutil)` | **PSF License (Permissive)** | 대화 JSONL·Markdown·검색형 HTML 100% 무손실 백업 및 경량화 |
| `W3C HTML5 / CSS3 / Vanilla JS` | **W3C Standard** | 외부 CDN 없는 오프라인 검색형 대화 아카이브 뷰어 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz다이어트_적용기법` (APPLIED_TECH_SBOM.md)](../../zz08diet/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 08 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [08] `/zz08diet` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 08 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-08-001"
> ```
