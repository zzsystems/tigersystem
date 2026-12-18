# 📖 `/zzwiki.26.direct(webapp)` — ZZ-OS `[26]` `/zz26direct(webapp)` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.25.direct(m)`](../zzwiki.25.direct%28m%29/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.27.direct(t)`](../zzwiki.27.direct%28t%29/README.md)  
> [원본 SKILL.md](../../zz26direct%28webapp%29/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz26direct%28webapp%29/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.26.direct(webapp)`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 2) 스카이다이브 실시간 Direct 창작 스튜디오 (`22 ~ 29`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [26] 공식 Clean-Room $0 SOTA 웹앱 (WebApp·UI/UX·풀스택·배포) 실시간 Direct 스튜디오 엔진(/zz26direct(webapp) · /zzdirect(webapp) · /zz다이렉트(webapp) · /zz다이렉트(webapp)_적용기법). 스카이다이브 실시간 제어 패러다임을 '웹앱(실시간 UI/UX 조립·인터랙티브 대시보드·로컬DB·1클릭 무료배포)'에 전문 집중한 Clean-Room $0 SOTA 스튜디오.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz26direct(webapp)`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzdirect(webapp)`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz다이렉트(webapp)`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz다이렉트(webapp)_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzdirect(webapp) <원하는 작업 내용>` 또는 `/zz다이렉트(webapp) <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzdirect(webapp) + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\scripts\zzdirect_webapp_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz26direct(webapp)`**
> - **영문형**: **`/zzdirect(webapp)`**
> - **한글형**: **`/zz다이렉트(webapp)`** *(구 호환: `zz즉석웹앱`)*
> - **적용기법·법적근거형**: **`/zz다이렉트(webapp)_적용기법`**
> - **기반 모태**: `/zz22hada` (`https://www.youtube.com/shorts/m5GuiCd_dhU` — 실시간 제어 · 음성/텍스트 중간 개입 · 마우스 즉시 제어 회수 · 민감 작업 전 확인)
> - **Clean-Room IP 방어**: 타사 상표·독점 코드 차용 `0%` · Permissive 오픈소스(`Apache-2.0`/`MIT`/`BSD-3`/`W3C`) 전용 · 자동 `audit` & `SBOM` 동봉
> - **자립 실행 엔진**: `./scripts/zzdirect_webapp_engine.py` *(Python 3 표준 라이브러리 전용 · 유료 API `$0.00`)*

---

## 1. 호출 즉시 실행 프로토콜

```powershell
# 1) 대상 폴더에 Clean-Room 웹앱 (WebApp·UI/UX·풀스택·배포) 스튜디오 + 오픈소스 SBOM 고지서 생성 (Zero-Overwrite)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\scripts\zzdirect_webapp_engine.py" generate --dir "<대상폴더>" --title "zz26direct_webapp"

# 2) 웹앱 (WebApp·UI/UX·풀스택·배포) 최고급 $0 SOTA 오픈소스 풀스택 & 라이선스 표 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\scripts\zzdirect_webapp_engine.py" stack

# 3) Clean-Room IP & 상표권 무결성 자동 감사 (타사 상표·복제 시비 패턴 0건 검증)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\scripts\zzdirect_webapp_engine.py" audit

# 4) 봉인 템플릿 무결성(SHA-256) / 오픈소스 SBOM 고지서 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\scripts\zzdirect_webapp_engine.py" info
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz26direct(webapp)\scripts\zzdirect_webapp_engine.py" sbom
```

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

_SBOM 표 추출 생략 (원본 APPLIED_TECH_SBOM.md 참조)_

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz다이렉트(webapp)_적용기법` (APPLIED_TECH_SBOM.md)](../../zz26direct%28webapp%29/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 26 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [26] `/zz26direct(webapp)` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 26 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-26-001"
> ```
