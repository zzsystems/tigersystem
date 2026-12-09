# 🐯 TigerSYSTEM — ZZ-OS & ZZ-Skills 통합 배포팩

> **초경량 (~1 MB) · 원클릭 1줄 설치 · Windows 로컬 퍼스트 AI 운영체제 & 40대 마스터 스킬팩**  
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

## 📦 포함 구성 (총 40대 공식 모듈 · 0.76 MB)

```text
tigersystem/
├── install.ps1          # 1줄 원클릭 자동 설치기 (스킬 등록 + 탐색기 .md 연결)
├── uninstall.ps1        # 깔끔한 원복/제거기
└── tigeros/
    ├── zzos.ps1         # /zzos 통합 CLI 진입점
    ├── zzos/            # 15대 핵심 OS 모듈
    └── zzskills/        # 25대 실전 검증 스킬 자산 (zzskill[0001]~[0025])
```

### 1) `tigeros/zzos` — 15대 핵심 모듈
| 명령어 | 핵심 기능 |
| :--- | :--- |
| **`/zzmdreader`** | **로컬 StackEdit + Marp 마크다운 리더/편집기** (탐색기 `.md` 더블클릭 · 파일째 드래그앤드롭 · 폴더째 열기 · 3패널 분할편집 · 16:9 Marp 슬라이드) |
| **`/zzstart`** | ZZ-OS 유니버설 & 7대 사업부 고속 부팅 엔진 |
| **`/zzcmd`** | WBS DAG 공정 시각화 및 5대 오케스트레이션 완주 |
| **`/zzcopy` (`/zz복사`)** | 화면 캡처(`Win+Shift+S`) 클립보드 직결 분석 (영문 `/zzcopy` · 한글 `/zz복사` · `/zzos[0006]` 동시 지원) |
| **`/zzassetization`** | 검증 완료 기법·스킬 영구 자산화 등록 |
| **`/zzcallup` / `/zzrecall`** | 등록된 우렁금고 스킬 즉시 호출 |
| **`/zzskills`** | 우렁금고 스킬 카탈로그 조회 및 관리 |
| **`/zzuriteam`** | 우리팀 4계층 상호 견제 지휘 헌법 |
| **`/zzfeedback`** | 일일·주간 통합 피드백 감사 엔진 |
| **`/zzopensource`** | 무료 SOTA 오픈소스 최우선 라우팅 |
| **`/zzdiet`** | 토큰·컨텍스트 다이어트 최적화 |
| **`/zznightmode`** | 야간 자율 배치 완주 모드 |
| **`/zzrestore`** | 중단 대화·작업 무손실 복구 |
| **`/zzxray`** | PC/C드라이브 정밀 X-Ray 진단 |

### 2) `tigeros/zzskills` — 25대 공식 실전 스킬 (`zzskill[0001]` ~ `zzskill[0025]`)
- **영상·미디어**: `arch_shorts`, `arch_longform`, `lipsync_motion`, `remotion_video`, `multi_voice`, `fullscene_movie`, `nextstory_sequel`, `e2v_e2p_2026_forestry_outlook`
- **문서·웹 클로닝**: `pdf_to_hwpx`, `gonggong_hwpx`, `docx_cloner`, `web_cloner`
- **AI·피지컬·CAD·로봇**: `ai_data_pipeline`, `mother_rea`, `arch_cad`, `rhino_3d_review`, `thu_402_physical`, `jensen_microduck`
- **운영·자동화**: `tue_wed_402`, `motherskill_vaults`, `c_drive_xray`, `free_first_sota`, `heavy_batch_mode`, `terminal_diet`, `conversation_restore`

---

## 📖 `ZZ MD Reader` 빠른 사용법 (설치 즉시 활성화)
1. **탐색기 더블클릭**: 윈도우 탐색기에서 아무 `.md` 파일이나 더블클릭 → 전용 앱 창 즉시 실행
2. **우클릭 메뉴**: `.md` 파일 또는 폴더 우클릭 → `📖 ZZ MD Reader로 열기`
3. **드래그앤드롭**: 다른 `.md` 파일을 창 안으로 끌어다 놓으면 즉시 열리고, `Ctrl+S`로 원본 저장
4. **Marp 프레젠테이션**: 상단 중앙 `🎞️ Marp 슬라이드` 버튼 클릭 시 `---` 구분선 기준 16:9 발표 모드 전환

---

## ⚙️ 요구 환경 (초보자 PC 완전 자동 대응)
- Windows 10 / 11 (PowerShell 기본 내장 · Git 설치 불필요)
- **Python 3 자동 설치**: 수강생 PC에 Python이 없어도 위 1줄 설치기가 관리자 권한 없이(`--scope user`) Python 3.12를 자동 설치합니다.
- **자동 업데이트 동기화**: 추후 스킬이 추가·수정·삭제되면 **같은 1줄을 한 번 더 실행**하기만 하면 삭제된 구 스킬까지 깔끔하게 자동 동기화됩니다(수강생이 따로 만든 개인 스킬은 100% 보존).
- Edge 또는 Chrome 브라우저 (기본 내장)
