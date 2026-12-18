---
name: zz12dod
description: "ZZ-OS [12] 공식 완료 기준 실측 체크 & 성적서 발행 엔진(/zz12dod · /zzdod · /zz완료체크 · Definition of Done). 짝꿍 /zz11sow(/zzsow·/zz과업지시서)에 고정된 완료 기준(C01..CM)을 1:1 자동 로드하여 실측 증거와 물리 산출물을 대조 채점하고, 증거 없는 가짜 완료를 0% 차단한 뒤 result/[001]~[999]_dod_*_완료성적서.md를 발행한다. [4조1셋트: /zz12dod · /zzdod · /zz완료체크 · /zz완료체크_적용기법]"
---

# /zz12dod (= /zzdod · /zz완료체크) — Definition of Done 1:1 완료체크 엔진 (`v1.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz12dod`**
> - **영문형**: **`/zzdod`** *(Definition of Done)*
> - **한글형**: **`/zz완료체크`**
> - **짝꿍 과업지시서**: **`/zz11sow`** (`= /zzsow` · `/zz과업지시서`)
>
> **단독 책임**: `/zz11sow`에서 설정한 과업지시서의 모든 완료 기준(`C01..CM`)과 산출물을 **1:1로 자동 대조·실측 검증**하여, 증거 없는 거짓 완료를 원천 차단하고 **`result/[NNN]_dod_<과업명>_완료성적서.md`**를 발행한다.  
> **자립 실행 엔진**: `./scripts/zzdod_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 호출 즉시 실행 프로토콜

```powershell
# 1) 현재 폴더의 활성 SOW(prompt/*_sow_*.md)에서 1:1 완료체크 기준 자동 로드
python "<본_스킬폴더>\scripts\zzdod_engine.py" template --dir "<현재_작업폴더>"

# 2) 실측 증거 + 물리 파일 검증으로 1:1 채점 및 result/[NNN]_dod_*_완료성적서.md 발행
python "<본_스킬폴더>\scripts\zzdod_engine.py" check `
  --dir "<현재_작업폴더>" `
  --verify-paths "result/[001]_산출물.md" `
  --results "C01=PASS:파일 2,410 bytes 확인|C02=PASS:pytest 12/12 통과|C03=PASS:audit 0-Duplicate" `
  --save
```

---

## 2. Zero Fake Pass Guard (가짜 완료 0% 차단 원칙)
1. **기본값 미검증(`PENDING`)**: 실측 결과에 포함되지 않은 SOW 항목은 자동으로 불합격 처리한다.
2. **빈 증거 자동 반려**: `PASS:`처럼 실측 증거가 비어 있으면 엔진이 자동으로 **`FAIL (증거 미제출 — 가짜 완료 차단)`**으로 강등한다.
3. **물리 파일 실측**: `--verify-paths`에 지정된 파일이 없거나 `0 bytes`이면 즉시 `FAIL` 판정한다.
4. **최종 선포권 보존**: DoD 100% `PASS` 성적서 발행 후에도 최종 **"개발완료" 선포는 오직 본부장님**께 상신한다.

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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz12dod" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz12dod`** (번호형) · **`/zzdod`** (영문형) · **`/zz완료체크`** (한글형) · **`/zz완료체크_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz완료체크_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
