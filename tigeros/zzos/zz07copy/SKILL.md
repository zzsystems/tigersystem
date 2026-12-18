---
name: zz07copy
description: "ZZ-OS [07] 공식 클립보드 화면 캡처 직결 분석 엔진(/zz07copy · /zzcopy · /zz복사). Win+Shift+S 캡처 후 Ctrl+V 없이 클립보드 이미지(또는 텍스트)를 zzcopy/[001]~[999]로 무덮어쓰기 추출·시각 판독하고 즉답 및 필요 시 result/[NNN] 보고서까지 생성한다. [4조1셋트: /zz07copy · /zzcopy · /zz복사 · /zz복사_적용기법]"
---

# /zz07copy (= /zzcopy · /zz복사) — 클립보드 화면 캡처 직결 분석 엔진 (`v2.0`)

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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz07copy" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz07copy`** (번호형) · **`/zzcopy`** (영문형) · **`/zz복사`** (한글형) · **`/zz복사_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz복사_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
