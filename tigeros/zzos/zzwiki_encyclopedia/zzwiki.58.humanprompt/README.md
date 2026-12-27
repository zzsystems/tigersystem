# 📖 `/zzwiki.58.humanprompt` — ZZ-OS `[58]` `/zz58humanprompt` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.57.research-visuals`](../zzwiki.57.research-visuals/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.59.smartbook`](../zzwiki.59.smartbook/README.md)  
> [원본 SKILL.md](../../zz58humanprompt/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz58humanprompt/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.58.humanprompt`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: 상위 10% 5대 프롬프트 코드(KILLCRITIC·ALT3·X10THINK·ELI10·/HUMAN) 컴파일·코드사전·AI티 감사 엔진. (/zzhumanprompt · /zz휴먼프롬프트)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz58humanprompt`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzhumanprompt`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz휴먼프롬프트`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz휴먼프롬프트_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzhumanprompt <원하는 작업 내용>` 또는 `/zz휴먼프롬프트 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzhumanprompt + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz58humanprompt` · `/zzhumanprompt` *(활성 표준)* · `/zz휴먼프롬프트` · `/zz휴먼프롬프트_적용기법`  
> **원전 레퍼런스**: YouTube Shorts `R87a8A6uTxA` (*ChatGPT 상위 10% 되는 비밀 코드 5가지*) 기반 100% Clean-Room 내재화  
> **자립 실행 엔진**: [scripts/zzhumanprompt_engine.py](./scripts/zzhumanprompt_engine.py) *(Python 3 stdlib · 외부 패키지 0개 · `$0`)*

## 1. 5대 핵심 프롬프트 코드 규격 (위치·슬래시 규칙 고정)
| 코드 | 위치 | 슬래시 | 핵심 역할 |
|---|---|---|---|
| **`KILLCRITIC`** | 맨 앞 | 없음 | 아첨·맞장구 금지 — 아닌 건 아닌 이유, 맞는 건 맞는 근거까지 냉철 비판 검토 |
| **`ALT3`** | 맨 뒤 | 없음 | 단일 답변 대신 관점·전략·톤이 서로 다른 **3가지 대안 버전** 동시 제시 |
| **`X10THINK`** | 맨 앞 | 없음 | 즉답 금지 — 숨은 전제·가정·제약·반례부터 따지고 10배 깊게 구조 분석 |
| **`ELI10`** | 맨 뒤 | 없음 | *Explain Like I'm 10* — 10살 초등생·어르신도 단번에 이해하는 쉬운 비유 풀이 |
| **`/HUMAN`** | 맨 앞 | **유일하게 `/` 부착** | 기계적 AI 티·번역투·과장 제거 — 자연스럽고 담백한 사람 말투로 리라이팅 |

## 2. 호출 즉시 실행 프로토콜 (4대 모드)
```powershell
# 1) [COMPILE] 질문에 5대 코드(단독·조합)를 정밀 구조화 프롬프트로 즉시 컴파일
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" compile --codes "KILLCRITIC,/HUMAN,ALT3" --prompt "신규 앱 출시 홍보 전략 짜줘"

# 2) [DICTIONARY] ChatGPT 사용자 지정 지침·Claude·Gemini·CLI용 '5대 코드 사전' 출력
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" dictionary

# 3) [AUDIT] 작성된 글의 AI 티(과장·번역투·맞장구·난해어) 정량 진단 및 /HUMAN·ELI10 처방
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" audit --text "혁신적인 패러다임 전환을 통해 시너지를 극대화할 수 있습니다!"

# 4) [PRESETS] 실무·교육·교회·기획·카피용 5대 코드 조합 레시피 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt\scripts\zzhumanprompt_engine.py" presets
```

## 3. 레퍼런스 & 검증 자산 (Progressive Disclosure)
- 5대 코드 상세 규칙·주의사항·조합 공식·코드 사전: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- StateGraph 실행 명세 & 평가 시험지: [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json) · [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz58humanprompt" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

_SBOM 표 추출 생략 (원본 APPLIED_TECH_SBOM.md 참조)_

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz휴먼프롬프트_적용기법` (APPLIED_TECH_SBOM.md)](../../zz58humanprompt/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 58 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-27 | ZZ-OS [58] `/zz58humanprompt` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 58 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-58-001"
> ```
