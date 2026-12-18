---
name: zz20diorama
description: "ZZ-OS [20] 공식 둥근원반 디오라마 3D/VR 시뮬레이션 공간 생성·자산화 엔진(/zz20diorama · /zzdiorama · /zz디오라마). $0 오픈소스(Three.js·WebXR·SBS 입체시·Web Audio 3D) 기반으로 공중부양 둥근 원반 + A·B·C 포장코스 + 12대 실물 장애물 + 실제 3D 축구장·골프장·빌딩·관제타워·헬기장·소나무숲 + 전체화면(F)/작게하기(ESC) + Ultra Project Genie 투영 슬롯이 완비된 3D/VR 시뮬레이터를 1초 만에 복제·생성한다. [4조1셋트: /zz20diorama · /zzdiorama · /zz디오라마 · /zz디오라마_적용기법]"
---

# /zz20diorama (= /zzdiorama · /zz디오라마) — 둥근원반 디오라마 3D/VR 시뮬레이션 공간 엔진 (`v1.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz20diorama`**
> - **영문형**: **`/zzdiorama`**
> - **한글형**: **`/zz디오라마`**
> - **자립 실행 엔진**: `./scripts/zzdiorama_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*
> - **봉인 마스터 템플릿**: `./templates/circular_disc_vr_master.html` *(Chrome WebGL `0-Error` · 개발항목 `18/18 PASS` 실측 검증본)*

---

## 1. 핵심 내장 아키텍처 (무료/프로 수강생 100% 재현 + Ultra 강사 투영 옵션)

1. **공중 부양 둥근 원반(Circular Floating Turntable Disc)**:
   - 발광 메탈릭 베젤 · 외곽 나침반 링(`000°~360°`) · 정지 안정 기본 시점(`원반회전 기본 OFF` — 어지러움 `0%`) · 드래그/휠/`WASD` 자유 오빗.
2. **A · B · C 3대 전용 포장코스 + 12대 실물 3D 장애물**:
   - **`🟢 A코스(외곽 우회)`**: 공사 라바콘 · 도로 바리케이드 · 낙석 바위 · 모래주머니 진지 ➔ **S커브 측면 우회(`DETOUR`)**
   - **`🔵 B코스(중간 험지)`**: 폭우 침수 웅덩이(**점프**) · 저상 포복 터널 게이트(**저상 포복**) · 이중 허들(**점프**) · 공사 콘(**우회**)
   - **`🟠 C코스(내부 복합)`**: 3D 아치형 경사 다리(**경사 등반**) · 타이어 험지(**점프**) · 레이더 보안 아치(**은신 포복**) · 중앙 암석(**우회**)
3. **실제 3D 건축물·구장 공원 배치 (트랙 사이 전용 구역 · 침범 0%)**:
   - 중앙 **전술 관제타워(회전 레이더)** · **전술 축구장(잔디·골대·조명탑·관중석)** · **골프장 코스(페어웨이·벙커·연못·빨간깃발·클럽하우스)** · **지휘본부/AI 관제빌딩** · **헬기장·격납고** · **로봇 연구동·막사** · **3D 소나무 숲**.
4. **멀티 VR & 공간 제어 + Ultra Project Genie 투영 슬롯**:
   - `🛸 3D원반(디오라마)` · `🐕 1인칭FPV(파노라마)` · `🥽 VR입체시(SBS 64mm)` · `🛰️ 위성수직` · `🕶️ WebXR VR(Quest 3/Vision Pro)`
   - **`⛶ 전체화면(F)`** (상단 전용 퀵바 포함) · **`🗕 작게하기(ESC)`** · **`🐕 24대 정돈 / 100대 전군`** 전환
   - **Ultra 강사용 Project Genie 영상(MP4/WebM) & 무료 위성사진(PNG/JPG) 드래그&드롭 원반 투영 슬롯** + 5대 작전지역 시드 프롬프트 원클릭 복사.
   - **5대 악조건(재밍·폭우·-30°C·레이더·뉴런15%) 3D 파티클 + `$0` Web Audio 공간음향** + **804W ANN · 5R 교대진화 · 18항목 체크리스트**.

---

## 2. 호출 즉시 실행 프로토콜

```powershell
# 1) 현재 프로젝트(또는 지정 폴더)에 신규 둥근원반 3D/VR 시뮬레이터 HTML 즉시 생성 (무덮어쓰기 자동 채번)
python "<본_스킬폴더>\scripts\zzdiorama_engine.py" generate --dir "<대상폴더>" --title "<시뮬레이션_제목>"

# 2) 특정 기본 지형(dmz|coast|mountain|urban|campus) 지정 생성
python "<본_스킬폴더>\scripts\zzdiorama_engine.py" generate --dir "<대상폴더>" --title "백령도 해안 원반 VR" --preset coast

# 3) 봉인된 마스터 템플릿 무결성(SHA-256 · 용량) 확인
python "<본_스킬폴더>\scripts\zzdiorama_engine.py" info

# 4) 둥근원반 디오라마 3D/VR 공간 표준 규격서 출력
python "<본_스킬폴더>\scripts\zzdiorama_engine.py" spec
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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz20diorama" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz20diorama`** (번호형) · **`/zzdiorama`** (영문형) · **`/zz디오라마`** (한글형) · **`/zz디오라마_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz디오라마_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
