---
name: zz09restore
description: "ZZ-OS [09] 공식 대화·화면 100% 복원 엔진(/zz09restore · /zzrestore · /zz복원). /zz08diet(/zzdiet·/zz다이어트)로 줄여놓은 화면이 불편할 때 원래 대화창(`/resume <원본ID>`) 100% 복귀, 검색형 전체 채팅 HTML 열기(--open), 또는 터미널 원문 전체·구간 출력(--print/--tail)을 즉시 실행한다. [4조1셋트: /zz09restore · /zzrestore · /zz복원 · /zz복원_적용기법]"
---

# /zz09restore (= /zzrestore · /zz복원) — `/zz08diet` 대화·화면 100% 복원 엔진 (`v2.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz09restore`**
> - **영문형**: **`/zzrestore`**
> - **한글형**: **`/zz복원`**
> - **짝꿍 경량화 명령**: **`/zz08diet`** (`= /zzdiet` · `/zz다이어트`)
>
> **단독 책임**: `/zz08diet`로 줄여둔 화면에서 작업하다가 이전 전체 맥락이 필요하거나 불편할 때, **원래 화면 그대로(`/resume <원본ID>`)** 또는 **검색형 채팅 뷰어(`--open`) / 터미널 원문(`--print`)**으로 100% 무손실 복원한다.  
> **자립 실행 엔진**: `./scripts/zzrestore_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜 (3중 복원 모드)

### ① 기본 호출 (`/zz09restore` · `/zzrestore` · `/zz복원`) — 원래 화면 복귀 경로 & 브라우저 뷰어 안내
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --dir "<현재_작업폴더>"
```
- 저장된 원본 대화 ID로 **원래 화면 그대로 돌아가는 `/resume <원본_대화_ID>` 명령**과 `conversation/[NNN]_diet_FULL_*.md` / `.html` 클릭 링크를 즉시 제공한다.

### ② 브라우저 채팅형 전체 모두보기 (`/zz09restore 열기` 또는 `--open`)
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --open
```
- 최상단 1번 턴부터 끝까지 키워드 검색이 가능한 다크 채팅 HTML 뷰어를 기본 브라우저로 즉시 연다.

### ③ 현재 터미널에 원문 직접 출력 (`/zz09restore 터미널` 또는 `--print` / `--tail 100`)
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --print
```

### ④ 저장된 과거 백업 목록 조회 (`/zz09restore 목록` 또는 `--list`)
```powershell
python "<본_스킬폴더>\scripts\zzrestore_engine.py" --list
```
*(특정 과거 시점 복원 시 `--index <번호>` 지정)*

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
     python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz09restore" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz09restore`** (번호형) · **`/zzrestore`** (영문형) · **`/zz복원`** (한글형) · **`/zz복원_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz복원_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
