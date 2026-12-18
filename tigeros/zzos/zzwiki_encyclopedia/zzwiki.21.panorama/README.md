# 📖 `/zzwiki.21.panorama` — ZZ-OS `[21]` `/zz21panorama` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.20.diorama`](../zzwiki.20.diorama/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.22.hada`](../zzwiki.22.hada/README.md)  
> [원본 SKILL.md](../../zz21panorama/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz21panorama/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.21.panorama`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [21] 공식 360° 외곽 서라운드 모니터 파노라마 3D/VR 시뮬레이션 공간 엔진(/zz21panorama · /zzpanorama · /zz파노라마). /zz20diorama 둥근원반 외곽 담에 THREE.BackSide 단방향 투시 입체형 360° 서라운드 파노라마 모니터 벽(작전실경·384관제실·야간도심·우주성운 4대 실시간 360° 테마 + MP4/WebM/JPG 360° 영상 드래그&드롭 투영)을 장착한 초몰입형 3D/VR 공간을 1초 만에 생성한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz21panorama`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzpanorama`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz파노라마`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz파노라마_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzpanorama <원하는 작업 내용>` 또는 `/zz파노라마 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzpanorama + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama\scripts\zzpanorama_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz21panorama" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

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

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Three.js (THREE.BackSide 단방향 투시 360° 돔/실린더)` | **MIT License** | 360° 외곽 서라운드 파노라마 모니터 벽 및 4대 실시간 테마 렌더링 |
| `W3C WebXR + HTML5 VideoTexture` | **W3C Standard** | 로컬 MP4/WebM/JPG 360° 영상 드래그&드롭 실시간 투영 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz파노라마_적용기법` (APPLIED_TECH_SBOM.md)](../../zz21panorama/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 21 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [21] `/zz21panorama` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 21 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-21-001"
> ```
