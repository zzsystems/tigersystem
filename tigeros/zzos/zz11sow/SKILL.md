---
name: zz11sow
description: "ZZ-OS [11] 공식 과업지시서(Statement of Work) 발행·기준선 고정 엔진(/zz11sow · /zzsow · /zz과업지시서 · 통용 /zz과업지시). 작업 착수 전 목표·범위·제외사항·필수 산출물(D01..DK)·정량 완료기준(C01..CM)을 prompt/[001]~[999]_sow_*.md로 구조화 저장하고, 짝꿍 /zz12dod(/zzdod·/zz완료체크)와 1:1 자동 연동한다. [4조1셋트: /zz11sow · /zzsow · /zz과업지시서 · /zz과업지시서_적용기법]"
---

# /zz11sow (= /zzsow · /zz과업지시서) — Statement of Work 과업지시서 발행 엔진 (`v1.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz11sow`**
> - **영문형**: **`/zzsow`** *(Statement of Work)*
> - **한글형**: **`/zz과업지시서`** *(통용 키워드: `/zz과업지시`)*
> - **짝꿍 완료검증**: **`/zz12dod`** (`= /zzdod` · `/zz완료체크`)
>
> **단독 책임**: 작업 시작 전 본부장님의 과업을 **목표 · 포함/제외 범위 · 필수 산출물(`D01..DK`) · 정량 완료 기준(`C01..CM`) · 제약 조건**으로 명확히 문서화하여 `prompt/[NNN]_sow_<제목>.md`에 고정하고, 완료 시 `/zz12dod`가 1:1로 자동 채점할 수 있는 기준선을 수립한다.  
> **자립 실행 엔진**: `./scripts/zzsow_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜

```powershell
# 1) 신규 과업지시서(SOW) 발행 -> prompt/[NNN]_sow_<제목>.md (덮어쓰기 0%)
python "<본_스킬폴더>\scripts\zzsow_engine.py" create `
  --dir "<현재_작업폴더>" `
  --title "<과업 제목>" `
  --goal "<핵심 목표>" `
  --deliverables "산출물1|산출물2" `
  --criteria "합격기준1|합격기준2|합격기준3" `
  --stage 3

# 2) 현재 활성 과업지시서(SOW) 기준선 확인
python "<본_스킬폴더>\scripts\zzsow_engine.py" show --dir "<현재_작업폴더>"

# 3) 과업지시서 발행 이력 목록 조회
python "<본_스킬폴더>\scripts\zzsow_engine.py" list --dir "<현재_작업폴더>"
```

---

## 2. `/zz11sow` ↔ `/zz12dod` 1:1 계약-검증 사이클
1. **착수 (`/zz11sow`)**: 과업 목표·산출물(`D01..DK`)·완료 기준(`C01..CM`)을 `prompt/[NNN]_sow_*.md`에 확정 *(내부 `SOW_JSON` 내장 → 외부 DB 의존 0건)*
2. **수행**: 확정된 SOW 범위를 벗어나지 않고 작업 수행 (필요 시 `/zz03twinteam` · `/zz05swarm` · `/zz06cmd` 활용)
3. **검증 (`/zz12dod`)**: 본 SOW의 `C01..CM`을 1:1 자동 로드하여 실측 증거 대조 후 `result/[NNN]_dod_*_완료성적서.md` 발행 → 본부장님 최종 재가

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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz11sow" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz11sow`** (번호형) · **`/zzsow`** (영문형) · **`/zz과업지시서`** (한글형) · **`/zz과업지시서_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz과업지시서_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
