---
name: zz01basecamp
description: "ZZ-OS [01] 공식 통합 베이스캠프·5대 황금 인프라 구축 엔진(/zz01basecamp · /zzbasecamp · /zz베이스캠프 · /zz베이스캠프_적용기법). 기존 zz01start를 완전 통합하여 패턴(BS00~99, mvp00~19, 단일)별 다중 서브폴더 + 5대 황금 인프라(conversation, prompt, zzcopy, result, upload) + [001]~[999] 무결성 채번 감사 + /zz19opensource 기본 장착 + /zz17wthangeul 한글 방어를 0.1초 만에 일괄 실행한다. [4조1셋트: /zz01basecamp · /zzbasecamp · /zz베이스캠프 · /zz베이스캠프_적용기법]"
---

# /zz01basecamp (= /zzbasecamp · /zz베이스캠프 · /zz베이스캠프_적용기법) — 5대 황금 인프라 일괄 구축 & `[001]~[999]` 통합 부팅 엔진 (`v2.0`)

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
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz01basecamp" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz01basecamp`** (번호형) · **`/zzbasecamp`** (영문형) · **`/zz베이스캠프`** (한글형) · **`/zz베이스캠프_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz베이스캠프_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
