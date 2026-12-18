---
name: zz21panorama
description: "ZZ-OS [21] 공식 360° 외곽 서라운드 모니터 파노라마 3D/VR 시뮬레이션 공간 엔진(/zz21panorama · /zzpanorama · /zz파노라마). /zz20diorama 둥근원반 외곽 담에 THREE.BackSide 단방향 투시 입체형 360° 서라운드 파노라마 모니터 벽(작전실경·384관제실·야간도심·우주성운 4대 실시간 360° 테마 + MP4/WebM/JPG 360° 영상 드래그&드롭 투영)을 장착한 초몰입형 3D/VR 공간을 1초 만에 생성한다. [4조1셋트: /zz21panorama · /zzpanorama · /zz파노라마 · /zz파노라마_적용기법]"
---

# /zz21panorama (= /zzpanorama · /zz파노라마) — 360° 외곽 서라운드 모니터 파노라마 3D/VR 엔진 (`v1.0`)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz21panorama`**
> - **영문형**: **`/zzpanorama`**
> - **한글형**: **`/zz파노라마`**
> - **역할 분담**:
>   - **`/zz20diorama` (`/zzdiorama` · `/zz디오라마`)**: 외곽 담 없는 **순수 오픈형 공중부양 둥근 원반 디오라마**
>   - **`/zz21panorama` (`/zzpanorama` · `/zz파노라마`)**: 둥근 원반 외곽 담에 **입체형 360° 곡면 서라운드 모니터 벽**이 장착되어 360° 파노라마 영상·실경·관제월이 사방으로 펼쳐지는 **초몰입형 파노라마 VR 공간**
> - **자립 실행 엔진**: `./scripts/zzpanorama_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*
> - **봉인 마스터 템플릿**: `./templates/panorama_surround_vr_master.html` *(Chrome WebGL `0-Error` · 개발항목 `18/18 PASS` 실측 검증본)*

---

## 1. 외곽 360° 서라운드 모니터 벽 핵심 스펙 (`$0` 오픈소스)
1. **단방향 투시 입체형 곡면 LED 서라운드 벽 (`THREE.BackSide` 매직 글래스)**:
   - 외부 오빗 시점(`🛸 3D원반`)에서는 카메라 뒤쪽(원반 너머) 180° 곡면 파노라마 화면만 선명하게 펼쳐지고, 카메라 앞쪽 벽은 자동 투과되어 **어느 각도에서도 시야 가림 `0%`**를 보장한다.
   - 내부 진입 시점(`🐕 1인칭FPV` · `🥽 VR입체시(SBS)` · `🕶️ WebXR VR`)에서는 **360° 사방 전체가 입체 곡면 서라운드 모니터**로 완전 둘러싸인다.
2. **4대 내장 360° 실시간 파노라마 테마 (`🎬 360°테마` 1클릭 전환)**:
   - **`terrain` (`🏔️ 작전실경`)**: 선택 작전지역(DMZ·백령도·태백산악·서울·전주대) 연동 360° 산맥·구름·바다·정찰드론·360° 방위각 눈금·5대 악조건(비/눈/재밍) 실시간 연동
   - **`command` (`🖥️ 384관제실`)**: 48면 곡면 군사 관제 모니터 월(실시간 레이더·ANN 손실 파형·텔레메트리 바차트)
   - **`city` (`🌆 야간도심`)**: 360° 야간 메가시티 조명 스카이라인
   - **`space` (`🌌 우주성운`)**: 라스베이거스 스피어(Sphere) 스타일 우주 성운·고리 행성 360° 돔
3. **360° 파노라마 영상/사진 드래그&드롭 투영 (`[✨ Ultra/실사투영]`)**:
   - **투영 대상 선택**: `🖥️ 360° 외곽 파노라마 서라운드 벽` 또는 `🛸 3D 바닥 원반 표면` 선택 가능 — Project Genie 녹화 MP4/WebM 또는 무료 360° 파노라마 사진을 드래그&드롭하여 즉시 재생.
4. **원반 내부 완전체 계승**: A·B·C 포장코스 + 12대 실물 장애물 + 실제 3D 축구장·골프장·빌딩·관제타워·헬기장·소나무숲 + 실물 100대 스턴트독 + `전체화면(F)`/`작게하기(ESC)` + 804W ANN & 18항목 체크리스트.

---

## 2. 호출 즉시 실행 프로토콜

```powershell
# 1) 지정 폴더에 360° 외곽 서라운드 파노라마 VR 시뮬레이터 HTML 즉시 생성 (무덮어쓰기 자동 채번)
python "<본_스킬폴더>\scripts\zzpanorama_engine.py" generate --dir "<대상폴더>" --title "<시뮬레이션_제목>" --theme terrain

# 2) 테마 지정 생성 (terrain | command | city | space)
python "<본_스킬폴더>\scripts\zzpanorama_engine.py" generate --dir "<대상폴더>" --title "384관제실_360파노라마_VR" --theme command

# 3) 봉인 마스터 템플릿 무결성(SHA-256 · 용량) 확인
python "<본_스킬폴더>\scripts\zzpanorama_engine.py" info

# 4) 360° 서라운드 파노라마 표준 규격 조회
python "<본_스킬폴더>\scripts\zzpanorama_engine.py" spec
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
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz21panorama`** (번호형) · **`/zzpanorama`** (영문형) · **`/zz파노라마`** (한글형) · **`/zz파노라마_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz파노라마_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
