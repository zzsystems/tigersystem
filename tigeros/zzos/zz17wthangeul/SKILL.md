---
name: zz17wthangeul
description: "ZZ-OS [17] 공식 CLI 한글 뭉침·자모분리 방지 엔진(/zz17wthangeul · /zzwthangeul · /zz반뭉한글). Antigravity IDE 터미널(GPU가속 off·커서깜빡임 off·D2Coding 2칸 고정폭·스크롤백 1000·Unicode 11)과 Windows Terminal(`wt`) 한글 폰트·ClearType을 자동 적용하고, Windows 이전 버전 Microsoft IME 호환성 점검 및 1클릭 설정창 열기를 제공한다. /zz01basecamp · /zz02start · /zz08diet에 기본 자동 내장."
---

# /zz17wthangeul (= /zzwthangeul · /zz반뭉한글) — CLI 한글 뭉침·자모분리 영구 방어 엔진 (`v1.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz17wthangeul`**
> - **영문형**: **`/zzwthangeul`**
> - **한글형**: **`/zz반뭉한글`**
> - **기본 자동 내장 모듈**: **`/zz01basecamp`** · **`/zz02start`** · **`/zz08diet`** (호출 시마다 자동 점검·적용!)
>
> **자립 실행 엔진**: `./scripts/zzwthangeul_engine.py` *(Python 표준 라이브러리 전용 · 관리자 권한 불필요 · `.bak_before_zz17` 100% 원복 지원)*

---

## 1. 4중 한글 뭉침 방어 체계
1. **Antigravity IDE 터미널 5종 자동 고정** (`%APPDATA%\Antigravity IDE\User\settings.json`):
   - `terminal.integrated.gpuAcceleration: "off"` *(WebGL ↔ IME 자모 조합 충돌 차단)*
   - `terminal.integrated.cursorBlinking: false` *(깜빡임 리페인트로 자모 조합 끊김 방지)*
   - `terminal.integrated.fontFamily: "'D2Coding', 'Malgun Gothic', Consolas, monospace"` *(한글 2칸 폭 정렬)*
   - `terminal.integrated.scrollback: 1000` *(스크롤백 과부하 입력 렉 방지)*
   - `terminal.integrated.unicodeVersion: "11"` *(유니코드 폭 계산 통일)*
2. **Windows Terminal (`wt`) 한글 정렬 보강**:
   - `profiles.defaults.font.face = "D2Coding"` + `antialiasingMode = "cleartype"` 자동 적용
   - 밝은 배경으로 가독성 충돌 해소 필요 시 `--wt-light` (`One Half Light`) 옵션 지원
3. **Windows 11 이전 버전 Microsoft IME 호환성 점검 & 1클릭 설정창 (`open-ime`)**:
   - `Win+I → 시간 및 언어 → 언어 및 지역 → 한국어 → 언어 옵션 → Microsoft 입력기 → 이전 버전의 Microsoft IME 사용 ON` 안내 및 바로 열기
4. **100% 안전 원상복구 (`revert`)**:
   - 최초 수정 시 자동 생성되는 `.bak_before_zz17` 백업으로 언제든 원복 가능

---

## 2. 호출 즉시 실행 프로토콜

```powershell
# 1) 기본 실행: Antigravity IDE + Windows Terminal 한글 뭉침 방어 1초 자동 적용
python "<본_스킬폴더>\scripts\zzwthangeul_engine.py" apply

# 2) Windows Terminal 배경까지 밝은 테마(One Half Light)로 함께 맞출 때
python "<본_스킬폴더>\scripts\zzwthangeul_engine.py" apply --wt-light

# 3) 현재 방어 적용 상태만 비변경 점검
python "<본_스킬폴더>\scripts\zzwthangeul_engine.py" status

# 4) Windows 이전 버전 Microsoft IME 설정창 1클릭 열기
python "<본_스킬폴더>\scripts\zzwthangeul_engine.py" open-ime

# 5) 적용 전 원본 설정으로 원상복구
python "<본_스킬폴더>\scripts\zzwthangeul_engine.py" revert
```
