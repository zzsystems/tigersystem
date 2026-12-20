# 📖 `/zzwiki.01.basecamp` — ZZ-OS `[01]` `/zz01basecamp` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; ◀ 이전 없음 &nbsp;|&nbsp; [▶ 다음: `/zzwiki.02.start`](../zzwiki.02.start/README.md)  
> [원본 SKILL.md](../../zz01basecamp/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz01basecamp/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.01.basecamp`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [01] 공식 통합 베이스캠프·5대 황금 인프라 구축 엔진(/zz01basecamp · /zzbasecamp · /zz베이스캠프 · /zz베이스캠프_적용기법). 기존 zz01start를 완전 통합하여 패턴(BS00~99, mvp00~19, 단일)별 다중 서브폴더 + 5대 황금 인프라(conversation, prompt, zzcopy, result, upload) + [001]~[999] 무결성 채번 감사 + /zz19opensource 기본 장착 + /zz17wthangeul 한글 방어를 0.1초 만에 일괄 실행한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz01basecamp`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzbasecamp`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz베이스캠프`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz베이스캠프_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzbasecamp <원하는 작업 내용>` 또는 `/zz베이스캠프 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzbasecamp + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz01basecamp\scripts\zzbasecamp_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz01basecamp" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트 호출 표준 (완전 고정)**: **`/zz01basecamp`** (번호형) · **`/zzbasecamp`** (영문형) · **`/zz베이스캠프`** (한글형, 통용 `/zz베이스`) · **`/zz베이스캠프_적용기법`** (적용기법·법적근거형)  
> **통합 완료 (`v2.0`)**: 기존 구 `/zz01start`의 **5대 황금 인프라(`zzcopy/` 포함) · 특화모드 · `/zz19opensource` 기본 장착**을 본 `[01]` 모듈로 100% 통합하여 `01`~`28` 번호 1:1 체계를 완성했다.  
> **자립 실행 엔진**: `./scripts/zzbasecamp_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜 (폴더 형식 확인 → 0.1초 완결)
1. **폴더 형식이 아직 주어지지 않은 경우**:
   - 간결하게 폴더 형식을 요청한다:
     > *"현재 최상위 폴더 안에 생성할 서브폴더 형식을 알려주세요! (예: `BS00~99` 100개, `NAMWON00~19` 20개, 또는 현재 폴더 1곳만 세팅 시 `단일`)"*
2. **즉시 실행 (`init` — 5대 황금 인프라 일괄 구축 + `/zz19opensource` 장착 + `/zz17wthangeul` 자동 방어)**:
   ```powershell
   # 범위 패턴 일괄 구축 (각 서브폴더마다 5대 폴더 생성)
   python "<본_스킬폴더>\scripts\zzbasecamp_engine.py" init --dir "<대상폴더>" --pattern "BS00~99"

   # 단일 폴더 1곳 세팅 (+ 선택 특화모드: all|video|doc|web|ppt|data|sys|physical)
   python "<본_스킬폴더>\scripts\zzbasecamp_engine.py" init --dir "<대상폴더>" --mode all
   ```
3. **구축 직후 자동 감사 (`audit --recursive`)**로 0-Error 완료 보고:
   ```powershell
   python "<본_스킬폴더>\scripts\zzbasecamp_engine.py" audit --dir "<대상폴더>" --recursive
   ```

---

## 2. 5대 황금 베이스캠프 폴더 & `[001]~[999]` 절대 채번 원칙
| 폴더 | 역할 | 불변 채번 원칙 |
| :--- | :--- | :--- |
| **`conversation/`** | **100% 토씨 무손실 전체 대화·작업과정 원문 아카이브 (요약·생략 절대 금지)** | `[001]~[999]` 생성순 (`transcript_full.jsonl` 직결 · 누락·중첩·덮어쓰기 0%) |
| **`prompt/`** | 초기 아이디어(`[0]_IDEA`) · SOW 과업지시서 · 원본 프롬프트 | `[001]~[999]` 생성순 (누락·중첩·덮어쓰기 0%) |
| **`zzcopy/`** | `Win+Shift+S` 클립보드 화면 캡처 저장고 (`/zz07copy` 직결) | `[001]~[999]` 생성순 (누락·중첩·덮어쓰기 0%) |
| **`result/`** | 완성 산출물 · 보고서 · DoD 성적서 · 코드 · 시뮬레이터 | `[001]~[999]` 생성순 (누락·중첩·덮어쓰기 0%) |
| **`upload/`** | 외부 원본 소스 · 참고 파일 투입구 | 원본 무훼손 유지 |

- **기본 자동 장착 3대 헌법**: ① **`/zz19opensource`** (SOTA 오픈소스 최우선·토큰 최소화·Tier-1 품질) · ② **`/zz17wthangeul`** (IDE·Windows Terminal 한글 뭉침 자동 방어) · ③ **`conversation/` 100% 토씨 무손실 원문 기록 헌법** *(아래 2-1절 참조)*

### 2-1. [절대 헌법] `conversation/` 100% 토씨 무손실 원문 기록 원칙 (요약 절대 금지)
> **본부장님 확정 취지**: `conversation/` 폴더는 요약 메모장이 아니라 **"작업과정을 토씨 하나도 빠뜨리지 않고 100% 완벽하게 영구 저장"**하기 위한 블랙박스 원문 금고이다.
1. **임의 요약·축약·생략 절대 금지 (`0%`)**: 대화 저장 요청 시 AI가 임의로 줄거리 요약본을 작성해 넣는 행위를 엄금한다.
2. **`transcript_full.jsonl` 1순위 원문 직결**: 반드시 Antigravity 원본 로그 `transcript_full.jsonl`에서 **모든 사용자 발화(100%) · 모든 어시스턴트 응답(100%) · 모든 도구 호출(`tool_calls`) · 모든 명령/도구 실행 출력 · 시스템 알림**을 타임라인 순서대로 100% 토씨 무손실 원문으로 추출하여 `conversation/[NNN]_*.md`(및 필요 시 무손실 `.jsonl`/`.html`)로 저장한다 *(단, 시스템 보안 정책상 내부 비공개 `thinking` 블록은 제외)*.
3. **실행 표준**: `/zz08diet` (`= /zzdiet` · `/zz다이어트`) 엔진 또는 `transcript_full.jsonl` 무손실 추출 스크립트를 사용하여 저장 후 **사용자 발화·어시스턴트 응답 1:1 문자열 일치(100%)**를 자동 검증한다.
4. **덮어쓰기 `0%`**: 기존 `conversation/[001]~[999]` 파일을 절대 수정·삭제하지 않고 다음 순차 번호로만 누적 저장한다.

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (pathlib·re·json·argparse·subprocess)` | **PSF License (Permissive)** | 다중 서브폴더·5대 황금 인프라(`conversation·prompt·zzcopy·result·upload`)·`[001]~[999]` 무중첩 채번 감사·`/zz19opensource` & `/zz17wthangeul` 자동 연계 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz베이스캠프_적용기법` (APPLIED_TECH_SBOM.md)](../../zz01basecamp/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 01 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [01] `/zz01basecamp` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 01 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-01-001"
> ```
