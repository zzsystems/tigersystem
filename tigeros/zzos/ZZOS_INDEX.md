# ZZ-OS 표준 모듈 공식 아카이브 (`tigeros/zzos`)

- **저장 경로**: `C:\Users\note\tigersystem\tigeros\zzos\`
- **갱신일**: `2026-12-12`
- **명명 원칙**: 전 모듈 **3벌식 영구 고정 (`번호형` · `영문형` · `한글형`)**
- **실행 원칙**: 전 엔진 Python 3 표준 라이브러리 전용 (외부 패키지 0개 · 유료 API `$0.00` · 100% 자립 실행)

---

## 공식 등록 모듈 (`01 ~ 21`)

| 번호 | 번호형 (본체) | 영문형 | 한글형 | 자립 실행 엔진 | 단독 책임 |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **`01`** | `zz01basecamp/` | `zzbasecamp/` | `zz베이스/` *(통용 `zz베이스캠프/`)* | `zz01basecamp/scripts/zzbasecamp_engine.py` | 패턴별 4대 폴더 일괄 구축 & `[001]~[999]` 채번 무결성 감사 |
| **`02`** | `zz02start/` | `zzstart/` | `zz시작/` | `zz02start/scripts/zzstart_cli.py` | 오른쪽 Agent 패널 접힘 영구 유지 → `/usage` → `/model` → `/resume` 순차 시동 |
| **`03`** | `zz03twinteam/` | `zztwinteam/` | `zz트윈팀/` | `zz03twinteam/scripts/zztwinteam_engine.py` | **디지털 트윈 팀**: 현재 CLI 문답 중 방향 이탈·이해 난해·시각확인 미비 보완 (정규 4단계 + 독립 레드팀 2단계) |
| **`04`** | `zz04uriteam/` | `zzuriteam/` | `zz우리팀/` | `zz04uriteam/scripts/zzuriteam_desk.py` | **우리팀**: CLI 작업과 무관한 '미리 정한 복수 고정업무' 5대 영역 상시 수행 (`data/uriteam_desk.json` 스냅샷 포함) |
| **`05`** | `zz05swarm/` | `zzswarm/` | `zz병렬작업/` | `zz05swarm/scripts/zzswarm_engine.py` | **선택적 병렬작업 가속 엔진**: 꼭 필요한 독립 공정만 선별해 병렬 병행 → 작업 속도 + 결과 품질 동시 향상 |
| **`06`** | `zz06cmd/` | `zzcmd/` | `zz커맨드/` | `zz06cmd/scripts/zzcmd_orchestrator.py` | **6대 기법 적응형 오케스트레이터**: 작업 규모·위험도에 맞춰 `/graph · /grill-me · /plan · /goal · /loop · /dod`를 적절하게 안배·실행 |
| **`07`** | `zz07copy/` | `zzcopy/` | `zz복사/` | `zz07copy/scripts/zzcopy_engine.py` | **클립보드 직결 캡처 분석 엔진**: `Win+Shift+S` 캡처 후 `Ctrl+V` 없이 `zzcopy/[001]~[999]` 무덮어쓰기 추출·판독·보고 |
| **`08`** | `zz08diet/` | `zzdiet/` | `zz다이어트/` | `zz08diet/scripts/zzdiet_engine.py` | **대화 상세 저장·화면 경량화 엔진**: 전체 대화를 `conversation/[001]~[999]` 3종 저장 + 최근 N단계 리듬 유지 + 화면 축소 |
| **`09`** | `zz09restore/` | `zzrestore/` | `zz복원/` | `zz09restore/scripts/zzrestore_engine.py` | **대화·화면 100% 복원 엔진**: `/zz08diet` 백업 원본 세션(`/resume <ID>`) 100% 복귀 · 검색형 HTML 열기 · 원문 출력 |
| **`10`** | `zz10nightmode/` | `zznightmode/` | `zz야간작업/` | `zz10nightmode/scripts/zznightmode_engine.py` | **야간 대용량 무중단 연속완주 사령부**: `/zzdag`(무순환 한 방향 순서도) + `/zzswarm`(선택 병렬) + `/zzgoal`(끝까지 연속진행) + PC 무중단 전원·디스크 세팅 |
| **`11`** | `zz11sow/` | `zzsow/` | `zz과업지시서/` | `zz11sow/scripts/zzsow_engine.py` | **과업지시서(Statement of Work) 발행 엔진**: 목표·범위·산출물(`D01..DK`)·합격기준(`C01..CM`)을 `prompt/[NNN]_sow_*.md`로 고정 |
| **`12`** | `zz12dod/` | `zzdod/` | `zz완료체크/` | `zz12dod/scripts/zzdod_engine.py` | **완료 기준(Definition of Done) 1:1 체크 엔진**: SOW 기준 자동 로드 · 가짜 완료 0% 차단 · `result/[NNN]_dod_*_완료성적서.md` 발행 |
| **`13`** | `zz13xray/` | `zzxray/` | `zz엑스레이/` | `zz13xray/scripts/zzxray_engine.py` | **저장용량 X-레이 관제·경보 엔진**: `<=300GB` 시작 경고창 · `<=100GB` 반복 위험경보 · `/zz10nightmode` 사전확보 후 무중단 비차단 연동 |
| **`14`** | `zz14assetization/` | `zzassetization/` | `zz자산등록/` | `zz14assetization/scripts/zzassetization_bridge.py` | **영구 기법·스킬 등록 입구**: Antigravity 특화 리메이크 → `[15]` `/zz15skills` 금고(`[0001]~[9999]`)에 SHA-256 봉인 저장 |
| **`15`** | `zz15skills/` | `zzskills/` | `zz스킬/` | `zz15skills/scripts/zzskills_bridge.py` | **영구 스킬 금고 관제**: `[14]`로 저장된 스킬 목록·검색·SHA-256 감사 (번호 지정 시 `[16]` `/zz16callup` 자동 전환) |
| **`16`** | `zz16callup/` | `zzcallup/` | `zz불러오기/` | `zz16callup/scripts/zzcallup_bridge.py` | **영구 스킬 불러오기 출구**: `[15]` 금고의 스킬 `[NNNN]`을 SHA-256 검증 후 즉시 불러와 작업 재현 (구 `/zz우렁각시` · `/zzrecall` 호환) |
| **`17`** | `zz17wthangeul/` | `zzwthangeul/` | `zz반뭉한글/` | `zz17wthangeul/scripts/zzwthangeul_engine.py` | **CLI 한글 뭉침·자모분리 방지 엔진**: IDE 5종(GPU=off·Blink=off·D2Coding·Scrollback=1000·Unicode=11) + WT 폰트·IME 점검 (`/zz01·/zz02·/zz08` 자동 내장) |
| **`18`** | `zz18mdreader/` | `zzmdreader/` | `zz엠디열기/` | `zz18mdreader/zzmdreader.py` (`zzmdreader_launch.vbs`) | **로컬 전용 StackEdit + Marp 마크다운 리더·에디터**: `.md` 더블클릭·폴더째 열기·분할편집·슬라이드 쇼·로컬 `Ctrl+S` 즉시 저장 |
| **`19`** | `zz19opensource/` | `zzopensource/` | `zz오픈소스/` | `zz19opensource/scripts/zzopensource_engine.py` | **SOTA 오픈소스 최우선·토큰 최소화 엔진**: 10대 분야(3D/VR·월드모델·ASR·TTS·영상·문서·비전·RAG·데이터·CAD) Tier-1 오픈소스 라우팅 및 `$0` 자립 감사 |
| **`20`** | `zz20diorama/` | `zzdiorama/` | `zz디오라마/` | `zz20diorama/scripts/zzdiorama_engine.py` | **둥근원반 디오라마 3D/VR 시뮬레이션 공간 엔진**: `$0` 오픈소스(Three.js·WebXR·SBS VR·Web Audio) 공중부양 원반 + A·B·C코스·12대 장애물·실제 3D 건축물·전체화면/작게하기·Ultra 투영 마스터 템플릿 즉시 생성 |
| **`21`** | `zz21panorama/` | `zzpanorama/` | `zz파노라마/` | `zz21panorama/scripts/zzpanorama_engine.py` | **360° 외곽 서라운드 모니터 파노라마 3D/VR 엔진**: 원반 외곽 담에 단방향 투시(`THREE.BackSide`) 360° 곡면 서라운드 모니터 벽(4대 실시간 360° 테마 + MP4/JPG 360° 투영) 장착 공간 즉시 생성 |

---

## 실시간 배포 동기화 위치
- Antigravity CLI 활성 스킬 경로: `C:\Users\note\.gemini\config\skills\`
- `zz04uriteam` 실시간 독립 장부: `C:\Users\note\.gemini\zzos\uriteam_desk.json` *(등록 1호: `[A001]` 완주로컬푸드 매일 06:00 전일 판매실적 → 최근 1년 누적 PPT·HTML 갱신)*
