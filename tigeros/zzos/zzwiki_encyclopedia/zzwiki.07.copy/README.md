# 📖 `/zzwiki.07.copy` — ZZ-OS `[07]` `/zz07copy` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.06.cmd`](../zzwiki.06.cmd/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.08.diet`](../zzwiki.08.diet/README.md)  
> [원본 SKILL.md](../../zz07copy/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz07copy/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.07.copy`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [07] 공식 클립보드 화면 캡처 직결 분석 엔진(/zz07copy · /zzcopy · /zz복사). Win+Shift+S 캡처 후 Ctrl+V 없이 클립보드 이미지(또는 텍스트)를 zzcopy/[001]~[999]로 무덮어쓰기 추출·시각 판독하고 즉답 및 필요 시 result/[NNN] 보고서까지 생성한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz07copy`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzcopy`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz복사`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz복사_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzcopy <원하는 작업 내용>` 또는 `/zz복사 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzcopy + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy\scripts\zzcopy_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz07copy`**
> - **영문형**: **`/zzcopy`**
> - **한글형**: **`/zz복사`**
>
> **사용법**: `(Win + Shift + S 캡처 또는 복사)` ➔ **`/zz07copy` / `/zzcopy` / `/zz복사 [질문·요구사항]`** ➔ `Enter` (`Ctrl + V` 불필요 0%)  
> **자립 실행 엔진**: `./scripts/zzcopy_engine.py` *(PIL.ImageGrab 1순위 + Windows 내장 PowerShell Clipboard 자동 Fallback · 모든 Windows PC 100% 작동)*

---

## 1. 호출 즉시 실행 3단계 (0-Error 자동 완결)

1. **클립보드 메모리 자동 낚아채기 (`zzcopy/[001]~[999]` 덮어쓰기 0%)**:
   ```powershell
   python "<본_스킬폴더>\scripts\zzcopy_engine.py" grab --dir "<현재_작업폴더>"
   ```
   - 클립보드 이미지(및 Windows `ScreenClip` 파일 경로)를 `zzcopy/[NNN]_clipboard_capture.png`로 즉시 저장한다.
   - 이미지가 없고 텍스트가 복사되어 있으면 `zzcopy/[NNN]_clipboard_capture_text.txt`로 저장한다.
2. **직접 시각 판독 (`read_file`) & 즉시 답변/조치**:
   - 저장된 PNG(또는 TXT) 절대경로를 `read_file`로 직접 열어 화면의 텍스트·표·에러·UI 구조를 정밀 판독하고, 캡처 파일 클릭 링크와 함께 본부장님의 질문·지시에 즉답·조치한다.
3. **공식 문서 보존 (심층 분석·보고서 요청 시)**:
   - 분석 결과를 영구 보존해야 할 경우 `result/[NNN]_zzcopy_답변보고서.md`로 덮어쓰기 없이 추가 저장한다:
   ```powershell
   python "<본_스킬폴더>\scripts\zzcopy_engine.py" report --dir "<현재_작업폴더>" --title "zzcopy_답변보고서" --capture "<저장경로>" --body "<분석내용>"
   ```

---

## 2. 상태 점검 명령
```powershell
python "<본_스킬폴더>\scripts\zzcopy_engine.py" status --dir "<현재_작업폴더>"
```

---

## 3. 절대 준수 원칙
- 기존 `zzcopy/[001]~[999]` 및 `result/[001]~[999]` 번호를 **절대 덮어쓰지 않는다**.
- 클립보드가 비어 있으면 추측하지 않고 *"Win+Shift+S로 다시 캡처 후 호출해 주세요"*라고 즉시 안내한다.

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Pillow (PIL.ImageGrab)` | **HPND / MIT-CMU (Permissive)** | Windows 클립보드 메모리 이미지 무손실 추출 |
| `Python 3 표준 라이브러리 + Windows PowerShell` | **PSF / OS Built-in** | ImageGrab 미지원 환경 자동 Fallback 및 [001]~[999] 무덮어쓰기 저장 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz복사_적용기법` (APPLIED_TECH_SBOM.md)](../../zz07copy/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 07 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [07] `/zz07copy` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 07 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-07-001"
> ```
