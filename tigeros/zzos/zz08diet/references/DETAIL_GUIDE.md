# /zz08diet (=zzdiet · zz다이어트) — 상세 매뉴얼 & 원본 스펙 (Progressive Disclosure)

# /zz08diet (= /zzdiet · /zz다이어트) — 100% 토씨 무손실 원문 저장 · `/compact` 이중 다이어트 · 리듬 유지 (`v3.0`)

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

## 2. Double-Diet `/compact` 통합 경량화 & 복원 안내 (실행 직후 필수 브리핑)
1. **저장 완료 링크 3종**(`FULL.md`, `FULL.html`, `HANDOFF.md`)과 **최근 N단계 핵심 리듬 요약**을 간결하게 브리핑한다.
2. **맞춤 `/compact` 자동 생성 + 클립보드 자동 복사 (`v3.0` 핵심 고도화)**:
   - 엔진이 방금 저장된 `FULL.md` · `HANDOFF.md` · 원본 대화 ID(`/resume <ID>`) · 유지 포커스(`--compact-focus`)를 결합한 **1줄 `/compact ...` 명령어**를 자동 조립하고 Windows Unicode 클립보드(`CF_UNICODETEXT`)에 자동 복사한다 (`--no-copy`로 비활성화 가능).
   - `/compact`는 사용자 전용 CLI 슬래시 명령이므로, AI는 이 1줄을 응답 최상단에 강조 제시하고 사용자가 **`Ctrl+V → Enter`**만으로 **디스크 100% 원문 보존 + AI 컨텍스트 윈도우 토큰 즉시 압축(Double-Diet)**을 1초 만에 완결하도록 안내한다.
   - **4대 AI CLI 압축 명령 대응**:
     - **Antigravity (`agy`) · Claude Code (`claude`) · OpenAI Codex (`codex`)**: `/compact <자동생성 지시문>`
     - **Gemini CLI (`gemini`)**: `/compress <자동생성 지시문>`
   - **초경량 0줄 새 창 진입 (글씨 깨짐·버벅임 근본 해결)**: 출력된 `agy "핸드오프 파일 읽고 이어 진행..."` 1줄 실행(또는 외부 터미널에서 `zzdiet_engine.py --fresh`) → 스크롤 0줄 초경량 화면 + 최근 N단계 리듬 100% 승계
3. **원래 화면 복원 안내**: `/compact` 압축이나 새 창 전환 후에도 언제든 **`/zz09restore`** (`=/zzrestore` · `/zz복원`) 또는 **`/resume <원본_대화_ID>`**로 다이어트 전 원래 화면 그대로 100% 복원 가능함을 안내한다.
4. **한글 뭉침 자동 방어 (`/zz17wthangeul` 내장)**: 다이어트 실행 시 인접 `zz17wthangeul/scripts/zzwthangeul_engine.py apply --quiet`를 자동 호출하여 대화 경량화와 함께 CLI 한글 자모분리·뭉침 방지 설정을 항상 유지한다.

---

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource 동등·초월 품질 규격
- **적용 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`) — **단독·합동 실행 완전 호환**
- **동등·초월 품질 보증 (`G1 · SOTA ≥ Parity`)**: 저품질 타협 `0%` — 상용·기존 도구 대비 **동등 또는 동등 이상(`≥100%`)의 기술·모델·성능·출력 품질**을 기본 기준선으로 유지한다.
- **비용 `$0`·토큰 최소화 (`G2 · Open-Source First`)**: 유료 API 강제 락인 `0%` — 허용적(Permissive) SOTA 오픈소스와 로컬·결정론 스크립트 오프로드(`85~100%`)를 최우선 적용한다. *(유료 에셋은 기본 `$0` 버전을 훼손하지 않는 선택적 플러그인 슬롯으로만 분리)*
- **불법복제·도용 시비 `0%` (`G3 · Clean-Room 5중 방어`)**:
  1. 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋·비공개 프롬프트 복제 **`0건`**
  2. 공개 표준(`W3C`·`ISO`·`POSIX`·`SPDX`) 및 기능 명세로부터 **100% Clean-Room 독자 설계·구현**
  3. 상업·교육·재배포 허용 **Permissive 라이선스(`MIT`·`Apache-2.0`·`BSD`·`PSF`·`ISC`·`OFL`)** 전용 채택
  4. 강제 전파형 Copyleft(`GPL`/`AGPL`) 핵심 본체 미혼입 *(필요 시 외부 CLI 프로세스 호출로 완전 격리)*
  5. 본 모듈의 [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md) 및 아래 원커맨드 실측 감사로 언제든 법적 무결성 즉시 입증:
     ```powershell
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz08diet" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz08diet`** (번호형) · **`/zzdiet`** (영문형) · **`/zz다이어트`** (한글형) · **`/zz다이어트_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz다이어트_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
