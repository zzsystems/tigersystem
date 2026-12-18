---
name: zz30brainstorming
description: "ZZ-OS [30] 공식 AI 발산·수렴 브레인스토밍 스튜디오(/zz30brainstorming · /zzbrainstorming · /zz브레인스토밍). 5대 프레임워크(드래그·투표 포스트잇 클러스터 · SCAMPER 7대 혁신 · 드 보노 6 Thinking Hats · Crazy 8s · 2×2 임팩트×난이도 우선순위) + /grill-me + /zzcopy 캡처 보드 핀고정 + 레드팀 반론 + 회의록 Markdown(.md)/JSON result/ 자동 저장을 $0 오픈소스로 제공한다. (/zz25direct 화이트보드와도 완전 연동) [4조1셋트: /zz30brainstorming · /zzbrainstorming · /zz브레인스토밍 · /zz브레인스토밍_적용기법]"
---

# /zz30brainstorming (= /zzbrainstorming · /zz브레인스토밍) — AI 발산·수렴 브레인스토밍 스튜디오 (`v2.0`)

> **공식 3벌식 호출 표준 (영문 스펠링 `brainstorming` 확정)**: **`/zz30brainstorming`** · **`/zzbrainstorming`** · **`/zz브레인스토밍`**  
> **5대 브레인스토밍 프레임워크**: `💡 포스트잇 클러스터(드래그·편집·투표)` · `🔄 SCAMPER` · `🎩 6 Thinking Hats` · `⚡ Crazy 8s` · `📊 2×2 임팩트×난이도`  
> **연동 인프라**: `/zzcopy` 클립보드 캡처 즉시 핀 고정 · `/zz25direct` 화이트보드 서브모드 직결 · 모든 회의록(`.md`)·JSON `result/[NNN]_...` 직통 저장 (`$0`)

## 호출 즉시 실행 프로토콜
```powershell
# 1) 대상 폴더의 result/에 독립 브레인스토밍 스튜디오 HTML 즉시 생성 (Zero-Overwrite)
python "<본_스킬폴더>\scripts\zzbrainstorming_engine.py" generate --dir "<대상폴더>" --title "zz30brainstorming_스튜디오"

# 2) 봉인 템플릿 무결성(SHA-256) 조회
python "<본_스킬폴더>\scripts\zzbrainstorming_engine.py" info
```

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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz30brainstorming" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz30brainstorming`** (번호형) · **`/zzbrainstorming`** (영문형) · **`/zz브레인스토밍`** (한글형) · **`/zz브레인스토밍_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz브레인스토밍_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
