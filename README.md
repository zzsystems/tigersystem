# 🐯 TigerSYSTEM — ZZ-OS (`01 ~ 18` 3벌식) & ZZ-Skills 통합 배포팩

> **초경량 · 원클릭 1줄 설치 · Windows 로컬 퍼스트 AI 운영체제(`01 ~ 18` 3벌식 54개) & 25대 실전 스킬팩**  
> 공식 저장소: `https://github.com/zzsystems/tigersystem`

---

## ⚡ 10초 만에 설치하기 (Windows PowerShell)

### 방법 1 · 가장 빠른 1줄 원클릭 설치 (추천 · Git 불필요)
PowerShell을 열고 아래 **1줄을 복사·붙여넣기 → Enter** 하시면 자동 설치됩니다.

```powershell
irm https://raw.githubusercontent.com/zzsystems/tigersystem/main/install.ps1 | iex
```

### 방법 2 · 통합 ZIP 다운로드 후 설치
1. 상단 초록색 **`<> Code` → `Download ZIP`** 클릭 후 압축 해제
2. 압축 푼 폴더에서 PowerShell을 열고 실행:
```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

> **제거 / 원복**: 언제든 `.\uninstall.ps1`을 실행하면 탐색기 연결과 등록 스킬이 깔끔하게 원복됩니다.

---

## 📦 포함 구성 (`tigeros/zzoss` 18대 3벌식 54개 + `tigeros/zzskills` 25대)

```text
tigersystem/
├── install.ps1          # 1줄 원클릭 자동 설치기 (Python 자동점검 + 54개 3벌식 + 25스킬 + 한글뭉침방어 + 탐색기 .md 연결)
├── uninstall.ps1        # 깔끔한 원복/제거기
└── tigeros/
    ├── zzoss/           # ★ 공식 ZZ-OS 01~18 (번호형 · 영문형 · 한글형 3벌식 54개 + 자립 Python 엔진)
    ├── zzskills/        # 25대 실전 검증 스킬 자산 (zzskill[0001]~[0025])
    └── zzos.ps1         # 통합 CLI 진입점
```

### 1) `tigeros/zzoss` — 공식 18대 핵심 모듈 (`01 ~ 18` · 전 모듈 3벌식 고정)

| 번호 | 번호형 (본체) | 영문형 | 한글형 | 핵심 기능 |
| :---: | :--- | :--- | :--- | :--- |
| **`01`** | `/zz01basecamp` | `/zzbasecamp` | `/zz베이스캠프` | 패턴(`mvp00~19` 등)별 4대 폴더 일괄 구축 & `[001]~[999]` 채번 감사 |
| **`02`** | `/zz02start` | `/zzstart` | `/zz시작` | 오른쪽 Agent 패널 접힘 고정 → `/usage` → `/model` → `/resume` 순차 시동 |
| **`03`** | `/zz03twinteam` | `/zztwinteam` | `/zz트윈팀` | **디지털 트윈 팀**: 현재 CLI 문답 중 방향 이탈·난해함·시각확인 미비 보완 |
| **`04`** | `/zz04uriteam` | `/zzuriteam` | `/zz우리팀` | **우리팀**: CLI 문답과 무관한 5대 상시 고정업무(아침·저녁·API·돌발·이벤트) |
| **`05`** | `/zz05swarm` | `/zzswarm` | `/zz병렬작업` | **선택적 병렬작업 가속**: 꼭 필요한 독립 공정만 선별 병렬 병행(속도+품질) |
| **`06`** | `/zz06cmd` | `/zzcmd` | `/zz커맨드` | `/graph · /grill-me · /plan · /goal · /loop · /dod` 6대 기법 적응형 안배 |
| **`07`** | `/zz07copy` | `/zzcopy` | `/zz복사` | `Win+Shift+S` 캡처 후 `Ctrl+V` 없이 클립보드 추출·시각 판독·보고 |
| **`08`** | `/zz08diet` | `/zzdiet` | `/zz다이어트` | 전체 대화 `conversation/[NNN]` 상세 저장 + 최근 5단계 리듬 유지 경량화 |
| **`09`** | `/zz09restore` | `/zzrestore` | `/zz복원` | `/zz08diet` 축소 대화 원래 화면(`/resume`) 100% 복귀 · 검색형 HTML 열기 |
| **`10`** | `/zz10nightmode` | `/zznightmode` | `/zz야간작업` | `/zzdag`(무순환) + `/zzswarm` + `/zzgoal` + PC 무중단 야간 완주 사령부 |
| **`11`** | `/zz11sow` | `/zzsow` | `/zz과업지시서` | 과업지시서(Statement of Work) `prompt/[NNN]_sow_*.md` 기준선 고정 |
| **`12`** | `/zz12dod` | `/zzdod` | `/zz완료체크` | SOW 완료기준 1:1 실측 체크 · 가짜 완료 0% 차단 · `result/[NNN]` 성적서 |
| **`13`** | `/zz13xray` | `/zzxray` | `/zz엑스레이` | `<=300GB` 시작 경고창 · `<=100GB` 반복 위험경보 · `/zz10nightmode` 비차단 연동 |
| **`14`** | `/zz14assetization` | `/zzassetization` | `/zz자산등록` | 작업/기법 Antigravity 특화 리메이크 → `[15]` 영구 스킬 금고 SHA-256 등록 |
| **`15`** | `/zz15skills` | `/zzskills` | `/zz스킬` | 영구 스킬 금고(`[0001]~[9999]`) 조회 · 검색 · SHA-256 무결성 감사 |
| **`16`** | `/zz16callup` | `/zzcallup` | `/zz불러오기` | 금고 스킬 `[NNNN]` SHA-256 검증 소환·실전 재현 *(구 `/zz우렁각시`·`/zzrecall` 호환)* |
| **`17`** | `/zz17wthangeul` | `/zzwthangeul` | `/zz반뭉한글` | CLI 한글 뭉침·자모분리 방지(IDE 5종 + WT 폰트 · `/zz01·/zz02·/zz08` 자동 내장) |
| **`18`** | `/zz18mdreader` | `/zzmdreader` | `/zz엠디열기` | 로컬 전용 StackEdit + Marp 마크다운 리더·에디터 (`.md` 더블클릭·슬라이드) |

### 2) `tigeros/zzskills` — 25대 공식 실전 스킬 (`zzskill[0001]` ~ `zzskill[0025]`)
- **영상·미디어**: `arch_shorts`, `arch_longform`, `lipsync_motion`, `remotion_video`, `multi_voice`, `fullscene_movie`, `nextstory_sequel`, `e2v_e2p_2026_forestry_outlook`
- **문서·웹 클로닝**: `pdf_to_hwpx`, `gonggong_hwpx`, `docx_cloner`, `web_cloner`
- **AI·피지컬·CAD·로봇**: `ai_data_pipeline`, `mother_rea`, `arch_cad`, `rhino_3d_review`, `thu_402_physical`, `jensen_microduck`
- **운영·자동화**: `tue_wed_402`, `motherskill_vaults`, `c_drive_xray`, `free_first_sota`, `heavy_batch_mode`, `terminal_diet`, `conversation_restore`

---

## ⚙️ 요구 환경 (초보자·수강생 PC 완전 자동 대응)
- Windows 10 / 11 (PowerShell 기본 내장 · Git 설치 불필요)
- **Python 3 자동 설치**: 수강생 PC에 Python이 없어도 위 1줄 설치기가 관리자 권한 없이(`--scope user`) Python 3.12를 자동 설치합니다.
- **한글 뭉침 자동 방어**: 설치 시 `/zz17wthangeul`이 Antigravity IDE 및 Windows Terminal 한글 방어 설정을 자동 적용합니다.
- **자동 업데이트 동기화**: 추후 모듈이 추가·수정·삭제되면 **같은 1줄을 한 번 더 실행**하기만 하면 깔끔하게 자동 동기화됩니다(개인 스킬 100% 보존).
