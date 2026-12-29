# 🐯 TigerSYSTEM — Public ZZ-OS (`01 ~ 69` · 4조 1셋트 276명령) & 7대 AI `/zzfindskill`

> **초경량 · 원클릭 1줄 설치 · 7대 AI 통합 지원 (Antigravity · Claude Code · Codex · Gemini CLI + ChatGPT · Claude · Gemini · 모두아이) · Windows 로컬 퍼스트 AI 운영체제 (`ZZ-OS 01 ~ 69` 전 69모듈 · 4조 1셋트 276명령 · `/zzsmartresearch` vs `/zzsmartperple` 97×97 자동폐기 경쟁 엔진 · `/zztop` 6중 통합 방어막 완비 · 전권 백과사전 `/zzwiki` 수록)**  
> 공식 공개 저장소: `https://github.com/zzsystems/tigersystem`  
> **🔍 7대 AI 공용 `/zzfindskill` 유니버설 인덱스**: **[`ZZ_FINDSKILL_UNIVERSAL_INDEX.md` 열기](./docs/ZZ_FINDSKILL_UNIVERSAL_INDEX.md)**  
> **📚 ZZ-OS 살아있는 백과사전 바로가기**: **[`zzwiki.01.basecamp` ~ 전권 총목차 열기](./tigeros/zzos/zzwiki_encyclopedia/README.md)**  
> **공개/비공개 분리 정책**: 본 저장소는 누구나 자유롭게 접근·설치·열람할 수 있는 공개 **`tigeros/zzos` (`01~69` + 백과사전)** 전용 배포팩입니다. 개인 작업 결과물 금고(`zzskills`) 및 비공개 특수 영역은 완전히 분리되어 본 저장소에 포함되지 않습니다.

---

## ⚡ 10초 만에 설치하기 (Windows PowerShell)

### 방법 1 · 가장 빠른 1줄 원클릭 설치 (추천 · Git 불필요 · **4대 AI CLI 동시 지원**)
PowerShell을 열고 아래 **1줄을 복사·붙여넣기 → Enter** 하시면 **Claude Code(`claude`) · OpenAI Codex CLI(`codex`) · Gemini CLI(`gemini`) · Antigravity(`agy`)** 중 어떤 도구를 쓰시든 `/zzcopy`, `/zzstart`, `/zzsow`, `/zzdod` 등 모든 ZZ-OS 스킬·명령어가 자동 등록됩니다.

```powershell
irm https://raw.githubusercontent.com/zzsystems/tigersystem/main/install.ps1 | iex
```

#### 🤖 설치 후 AI CLI별 바로 쓰는 법 (1줄 설치 한 번으로 전부 자동 연동)
| 사용 중인 CLI | 실행 명령 | 스킬 / 명령어 호출 방법 | 자동 등록 경로 |
| :--- | :--- | :--- | :--- |
| **Claude Code CLI** | `claude` | `/zzstart` · `/zzcopy` · `/zzsow` · `/zzdod` · `/zz복사` | `~/.claude/skills/` + `~/.claude/commands/` |
| **OpenAI Codex CLI** | `codex` | `$zzstart` · `$zzcopy` · `$zzsow` · `$zzdod` *(또는 `/prompts:zzcopy` · `/skills`)* | `~/.codex/skills/` + `~/.agents/skills/` + `~/.codex/prompts/` |
| **Gemini CLI** | `gemini` | `/zzstart` · `/zzcopy` · `/zzsow` · `/zzdod` · `/zz복사` *(목록: `/skills list`)* | `~/.gemini/skills/` + `~/.gemini/commands/` |
| **Antigravity CLI** | `agy` | `/zzstart` · `/zzcopy` · `/zzsow` · `/zzdod` · `/zz복사` | `~/.gemini/config/skills.json` |

### 방법 2 · 통합 ZIP 다운로드 후 설치
1. 상단 초록색 **`<> Code` → `Download ZIP`** 클릭 후 압축 해제
2. 압축 푼 폴더에서 PowerShell을 열고 실행:
```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

> **제거 / 원복**: 언제든 `.\uninstall.ps1`을 실행하면 탐색기 연결과 등록 스킬이 깔끔하게 원복됩니다.  
> **개인 `zzskills` 보호**: 로컬 PC에 개인 `tigeros\zzskills` 폴더가 있더라도 `install.ps1`은 `zzos`만 갱신하고 `zzskills`는 절대 건드리지 않습니다.

---

## 🎓 수강생용 `/zz31nanobanana3` (`/zz나노바나나3`) 10초 시작 가이드 (무료 `$0`)

1. **1줄 설치**: 위 PowerShell 1줄 설치 명령 실행 (`install.ps1`)
2. **스튜디오 실행**: 아래 1줄 실행 (또는 `%USERPROFILE%\tigersystem\tigeros\zzos\zz31nanobanana3\app\run_zz_nanobanana3.bat` 더블클릭)
   ```powershell
   & "$env:USERPROFILE\tigersystem\tigeros\zzos\zz31nanobanana3\app\run_zz_nanobanana3.bat"
   ```
3. **무료 AI 생성 연결 (10초)**: **[⚡ 무료 GPU 브리지 설정]**에서 `Hugging Face 무료 FLUX.1-schnell` 선택 → 무료 토큰(`hf_...`) 입력 → **[🔍 연결 테스트]** → **[💾 설정 저장]** *(상세 교안: [LECTURE_GUIDE_FREE_TIER.md](./tigeros/zzos/zz31nanobanana3/LECTURE_GUIDE_FREE_TIER.md))*

---

## 📦 공개 배포 구성 (`tigeros/zzos` 01~61 · 4조 1셋트 244명령 + 백과사전)

```text
tigersystem/
├── install.ps1          # 1줄 원클릭 통합 설치기 (Python 자동점검 + Claude Code/Codex/Gemini/Antigravity 4대 CLI 스킬·명령 등록 + 한글뭉침방어 + 탐색기 .md 연결)
├── uninstall.ps1        # 깔끔한 원복/제거기
└── tigeros/
    ├── zzos/            # ★ 공개 ZZ-OS 01~61 (61모듈 · 4조 1셋트 244명령 · SBOM 완비 · 이중 방어막)
    │   └── zzwiki_encyclopedia/  # ★ 살아있는 백과사전 (전권 README + 진화DB)
    └── zzos.ps1         # 통합 CLI 진입점
    # (개인 비공개 작업 결과물 zzskills/는 .gitignore 및 배포 스크립트에서 영구 제외)
```

---

## 📋 공식 `ZZ-OS 01 ~ 61` 전체 모듈 일람 (4조 1셋트 표준)

모든 모듈은 **`① 번호형(본체) · ② 영문형 · ③ 한글형 · ④ 적용기법(SBOM·Clean-Room 법적근거)`** 4조 1셋트로 통일되어 있으며, 단순조회 3종(`33~35`)을 제외한 **58개 전 모듈에 `/zz36sota` + `/zz19opensource` 이중 방어막**이 기본 탑재되어 있습니다. 각 모듈의 상세 내용·활용법·누적 사례·고도화 진화 이력은 **[📚 ZZ-OS 백과사전 총목차](./tigeros/zzos/zzwiki_encyclopedia/README.md)**에서 바로 열람할 수 있습니다.

### 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
| # | 번호형 (본체) | 영문형 | 한글형 | 핵심 기능 |
| :-: | :--- | :--- | :--- | :--- |
| `01` | `/zz01basecamp` | `/zzbasecamp` | `/zz베이스캠프` | 통합 베이스캠프·5대 황금 인프라 구축 엔진 |
| `02` | `/zz02start` | `/zzstart` | `/zz시작` | CLI 순차 시동 엔진 (Agent 패널 접힘 유지·순차 실행) |
| `03` | `/zz03twinteam` | `/zztwinteam` | `/zz트윈팀` | AX-TWIN(디지털트윈) 팀 — CLI 문답 방향 이탈 보완 |
| `04` | `/zz04uriteam` | `/zzuriteam` | `/zz우리팀` | 독립 고정업무 수행 '우리팀' (5대 상시 고정업무) |
| `05` | `/zz05swarm` | `/zzswarm` | `/zz병렬작업` | 선택적 병렬작업 가속 엔진 |
| `06` | `/zz06cmd` | `/zzcmd` | `/zz커맨드` | 6대 기법(`/graph·/grill-me·/plan·/goal·/loop·/dod`) 적응형 오케스트레이터 |
| `07` | `/zz07copy` | `/zzcopy` | `/zz복사` | 클립보드 화면 캡처 직결 분석 엔진 |
| `08` | `/zz08diet` | `/zzdiet` | `/zz다이어트` | 터미널 대화 100% 원문 저장 + 맞춤 `/compact` 클립보드 자동복사 이중 다이어트 엔진 (`v3.0`) |
| `09` | `/zz09restore` | `/zzrestore` | `/zz복원` | 대화·화면 100% 복원 엔진 |
| `10` | `/zz10nightmode` | `/zznightmode` | `/zz야간작업` | 야간·대용량 무중단 연속작업 통합 사령부 |
| `11` | `/zz11sow` | `/zzsow` | `/zz과업지시서` | 과업지시서(SOW) 발행·기준선 고정 엔진 |
| `12` | `/zz12dod` | `/zzdod` | `/zz완료체크` | 완료 기준(DoD) 1:1 실측 체크 & 성적서 발행 엔진 |
| `13` | `/zz13xray` | `/zzxray` | `/zz엑스레이` | 저장용량 X-레이 관제 & 고갈 방지 경보 엔진 |
| `14` | `/zz14assetization` | `/zzassetization` | `/zz자산등록` | 영구 기법·스킬 자산등록 입구 |
| `15` | `/zz15skills` | `/zzskills` | `/zz스킬` | 영구 스킬 금고 관제 엔진 |
| `16` | `/zz16callup` | `/zzcallup` | `/zz불러오기` | 영구 스킬 불러오기(소환) 출구 엔진 |
| `17` | `/zz17wthangeul` | `/zzwthangeul` | `/zz반뭉한글` | CLI 한글 뭉침·자모분리 방지 엔진 |
| `18` | `/zz18mdreader` | `/zzmdreader` | `/zz엠디열기` | 로컬 전용 StackEdit + Marp 마크다운 리더·에디터 |
| `19` | `/zz19opensource` | `/zzopensource` | `/zz오픈소스` | **$0 SOTA 오픈소스 최우선**·토큰 최소화·결과 극대화 엔진 |
| `20` | `/zz20diorama` | `/zzdiorama` | `/zz디오라마` | 둥근원반 디오라마 3D/VR 시뮬레이션 공간 엔진 |
| `21` | `/zz21panorama` | `/zzpanorama` | `/zz파노라마` | 360° 외곽 서라운드 모니터 파노라마 3D/VR 공간 엔진 |

### 2) 스카이다이브 실시간 Direct 창작 스튜디오 · 특화 스튜디오 · 감사 (`22 ~ 36`)
| # | 번호형 (본체) | 영문형 | 한글형 | 핵심 기능 |
| :-: | :--- | :--- | :--- | :--- |
| `22` | `/zz22hada` | `/zzhada` | `/zz하다` | 올인원 실시간 창작·제어 최상위 마스터 엔진 (`22~29` 통합) |
| `23` | `/zz23direct(d)` | `/zzdirect(d)` | `/zz다이렉트(d)` | 실시간 Direct — 그리기 (이미지·벡터·일러스트) |
| `24` | `/zz24direct(v)` | `/zzdirect(v)` | `/zz다이렉트(v)` | 실시간 Direct — 비디오 (동영상·타임라인·시네마·장편 샤딩 복제) |
| `25` | `/zz25direct(m)` | `/zzdirect(m)` | `/zz다이렉트(m)` | 실시간 Direct — 음악 (작곡·편곡·보컬분리) |
| `26` | `/zz26direct(webapp)` | `/zzdirect(webapp)` | `/zz다이렉트(webapp)` | 실시간 Direct — 웹앱 (UI/UX·풀스택·배포) |
| `27` | `/zz27direct(t)` | `/zzdirect(t)` | `/zz다이렉트(t)` | 실시간 Direct — 문서 (보고서·HWPX·DOCX·PDF) |
| `28` | `/zz28direct(ps)` | `/zzdirect(ps)` | `/zz다이렉트(ps)` | 실시간 Direct — PPT 슬라이드 (덱·차트·교재) |
| `29` | `/zz29direct(mds)` | `/zzdirect(mds)` | `/zz다이렉트(mds)` | 실시간 Direct — 종합 마스터 스튜디오 (6대 분야 통합) |
| `30` | `/zz30brainstorming` | `/zzbrainstorming` | `/zz브레인스토밍` | AI 발산·수렴 브레인스토밍 스튜디오 |
| `31` | `/zz31nanobanana3` | `/zznanobanana3` | `/zz나노바나나3` | `$0` SOTA 오픈소스 나노바나나3 이미지/레이어/SVG 스튜디오 v2.0 |
| `32` | **`/zz32modal`** | **`/zzmodal`** | **`/zz모달`** | Modal + Hugging Face 필수 병행 · 제로토큰·제로발열 서버리스 GPU 오프로드 |
| `33` | `/zz33osli` | `/zzosli` | `/zzos목록` | ZZ-OS 등록 모듈 일람 조회·4조 1셋트 감사 엔진 *(단순조회)* |
| `34` | `/zz34skillsli` | `/zzskillsli` | `/zz스킬목록` | 로컬 ZZ-SKILLS 금고 일람 조회 엔진 *(단순조회)* |
| `35` | `/zz35opensourceli` | `/zzopensourceli` | `/zz오픈소스목록` | ZZ-OPENSOURCE 오픈소스 기술 일람 조회 엔진 *(단순조회)* |
| `36` | **`/zz36sota`** | **`/zzsota`** | **`/zz오픈탑`** | **최고급 SOTA 오픈소스·Clean-Room 나만의 스킬 기법 & 전수 방어막 엔진** |

### 3) 전통 장인 방식 결정론 마스터 시리즈 (`37 ~ 45` · `/zzsota` & `/zzopensource` 기본 내장)
| # | 번호형 (본체) | 영문형 | 한글형 | 핵심 기능 |
| :-: | :--- | :--- | :--- | :--- |
| `37` | `/zz37craft(d)` | `/zzcraft(d)` | `/zz장인정신(d)` | 전통 장인 — 디자인·드로잉·이미지·벡터·레이어 마스터 |
| `38` | `/zz38craft(v)` | `/zzcraft(v)` | `/zz장인정신(v)` | 전통 장인 — 비디오·쇼츠·시네마·모션그래픽 마스터 |
| `39` | `/zz39craft(m)` | `/zzcraft(m)` | `/zz장인정신(m)` | 전통 장인 — 음악·6-Stem·MIDI·방송마스터링 마스터 |
| `40` | `/zz40craft(webapp)` | `/zzcraft(webapp)` | `/zz장인정신(webapp)` | 전통 장인 — 웹·앱·HTML슬라이드·동적HTML 마스터 |
| `41` | `/zz41craft(t)` | `/zzcraft(t)` | `/zz장인정신(t)` | 전통 장인 — 텍스트·문서·보고서·HWPX·DOCX·ISO PDF/A 마스터 |
| `42` | `/zz42craft(ps)` | `/zzcraft(ps)` | `/zz장인정신(ps)` | 전통 장인 — PPT 슬라이드·DOCX 교안·PDF/HTML 슬라이드 마스터 |
| `43` | `/zz43craft(mds)` | `/zzcraft(mds)` | `/zz장인정신(mds)` | 전통 장인 — 마크다운 슬라이드(Marp·StackEdit MD Slide) 마스터 |
| `44` | `/zz44craft(d.pdf)` | `/zzcraft(d.pdf)` | `/zz장인정신(d.pdf)` | 전통 장인 — 동적 PDF(버튼 클릭 이동·AcroForm 위젯) 마스터 |
| `45` | `/zz45craft(d.html)` | `/zzcraft(d.html)` | `/zz장인정신(d.html)` | 전통 장인 — 동적 HTML(버튼 클릭·선택적 Supabase DB 고급화) 마스터 |
| `46` | **`/zz46wiki`** | **`/zzwiki`** | **`/zz위키`** | **살아있는 백과사전 (전 모듈 README · 사례누적 · 스킬 고도화 진화)** |
| `47` | **`/zz47storybook`** | **`/zzstorybook`** | **`/zz스토리북`** | **Clean-Room Permissive SOTA 인터랙티브 그림동화책·지식스토리북 생성·웹스튜디오·다중출판 (`Modal ≡ HF` 병행)** |
| `48` | **`/zz48awsupload`** | **`/zzawsupload`** | **`/zz아마존업로드`** | 신규 웹앱·콘텐츠 자동 채번·1280×720 3D 썸네일·AWS S3/CloudFront(`zzarchive.kr`) 원클릭 배포 |
| `49` | **`/zz493dmetaverse`** | **`/zz3dmetaverse`** | **`/zz3d메타버스`** | 7단계 단체미션·20캐릭터·10공간 실시간 3D 숲 메타버스 구축·Playwright 검증·AWS 배포 엔진 |
| `50` | **`/zz50skillcreator`** | **`/zzskillcreator`** | **`/zz스킬생성기`** | TigerOS v3.0 스킬 생성·REA 추출·재정비·예산 다이어트·Eval/트리거 검증·Dual-Display 공장 |
| `51` | **`/zz51artsnculture`** | **`/zzartsnculture`** | **`/zz아트앤컬쳐`** | THE LAB 모티브 독자 예술·문화유산 5대 실험실(AI 파사드·4면 홀로그램·기가픽셀·사운드·XR) 스튜디오 |
| `52` | **`/zz52pertcpm`** | **`/zzpertcpm`** | **`/zz공정도`** | KS A 0005·ISO 5457/7200 A3 공학 도면 양식 PERT-CPM 임계경로 계산·현재단계 표시 엔진 |
| `53` | **`/zz53tigerbot`** | **`/zztigerbot`** | **`/zz타이거봇`** | 브라우저 로봇팔·웹앱 0-에러 QA·A3/A4 PDF·Direct 실시간 캔버스 MP4 녹화·웹 수집 엔진 |
| `54` | **`/zz54latest`** | **`/zzlatest`** | **`/zz최신콘텐츠`** | 유튜브·GitHub·HuggingFace·arXiv 실시간 최신 SOTA 기법·오픈소스 탐색·자산원장 업그레이드 레이더 |
| `55` | **`/zz55gamechanger`** | **`/zzgamechanger`** | **`/zz게임체인저`** | REA·CADCraft·SOLIDCraft·ARTCraft 등 게임체인저 저력을 `$0` SOTA로 내재화하는 엔진 |
| `56` | **`/zz56asd-ste100`** | **`/zzasd-ste100`** | **`/zz정비매뉴얼`** | 안드레 카파시 ASD-STE100(80% 규칙) 무군더더기 AI 설명·정량 감사/정제·4단계 사다리·신기술 5단계 표준 엔진 |
| `57` | **`/zz57research-visuals`** | **`/zzresearch-visuals`** | **`/zz리서치시각화`** | Google Gemini `research-visuals` `$0` Clean-Room 3-Track(2x HTML/SVG 정밀차트·Cutaway·최소텍스트 지도) 시각화 엔진 |
| `58` | **`/zz58humanprompt`** | **`/zzhumanprompt`** | **`/zz휴먼프롬프트`** | 상위 10% 5대 프롬프트 코드(`KILLCRITIC`·`ALT3`·`X10THINK`·`ELI10`·`/HUMAN`) 컴파일·코드사전·AI티 감사 엔진 |
| `59` | **`/zz59smartbook`** | **`/zzsmartbook`** | **`/zz스마트북`** | 실사 0중복·사전승인·33배 초고속 WebCodecs H.264/AAC MP4·한영실음성·낮은첼로 BGM 범용 스마트북 엔진 |
| `60` | **`/zz60smartresearch`** | **`/zzsmartresearch`** | **`/zz스마트리서치`** | `$0` 무제한 10축 150+직접URL·100+도메인·원문정독·A++교차검증·1클릭 MD/PDF 딥리서치 스튜디오 |
| `61` | **`/zz61smartnotebook`** | **`/zzsmartnotebook`** | **`/zz스마트노트북`** | `$0` Clean-Room 멀티소스 지식 노트북·6대 KPI 인포그래픽·12장 편집가능 PPTX·오디오 대담 통합 변환 엔진 |
| `62` | **`/zz62foldername`** | **`/zzfoldername`** | **`/zz폴더명`** | 10일차×10서브폴더(`01~10`) 번호를 보존하며 폴더명 자동 변환·일괄 정렬하는 실습노트 자동화 엔진 |
| `63` | **`/zz63fitview`** | **`/zzfitview`** | **`/zz시인성`** | 화면넘침(세로스크롤) 0% 여백맞춤 우선 + 글자체·글씨크기·명도대비(WCAG AAA) 시인성 극대화 감사·적용 엔진 |
| `64` | **`/zz64findskill`** | **`/zzfindskill`** | **`/zz스킬검색`** | 전체 보유 스킬을 자연어 의도·키워드로 0.2초 통합 검색 + 7대 AI 공용 유니버설 인덱스 출력 엔진 |
| `65` | **`/zz65agyred`** | **`/zzagyred`** | **`/zz안티레드`** | Antigravity Ultra 5대 레드팀 사각지대(Labs종속·2-Tier쿼터·SPOF·Bit-Rot·보안) 상시 감사·처방 엔진 |
| `66` | **`/zz66verify`** | **`/zzverify`** | **`/zz부식검증`** | 등록된 `/zzos` 전 모듈 Daily Bit-Rot(무료정책 변동·구문오류·외부API 부식) 전수 감시·대체 처방 엔진 |
| `67` | **`/zz67forbiz`** | **`/zzforbiz`** | **`/zz포비즈`** | 상업용·공공조달 납품용 SLA·약관(ToS)·Enterprise DPA·Workspace 보안통제 최고등급 감사·인증 엔진 |
| `68` | **`/zz68top`** | **`/zztop`** | **`/zz탑레벨`** | `/zzsota`+`/zzopensource`+`/zzhumanprompt`+`/zzagyred`+`/zzverify`+`/zzforbiz` 6중 통합 지구최강 마스터 엔진 |
| `69` | **`/zz69smartperple`** | **`/zzsmartperple`** | **`/zz스마트퍼플`** | `$0` Clean-Room Perplexity 대항마(스팬 BM25+TF-IDF RRF·직접URL·5~20단계 꼬리물기 Q&A·5~20회 100항목 97%×97% 자동폐기·HTML/PDF 자동출판·`/zzsmartresearch` 경쟁 엔진) |

---

## 🌐 웹 LLM 4종 (ChatGPT · Claude · Gemini · 모두아이) 1줄 `/zzfindskill` 바로쓰기
Antigravity가 없는 웹 AI 창에서도 아래 **1줄**만 붙여넣으면 최적의 ZZ-OS 스킬을 바로 찾아 실행할 수 있습니다:

```text
https://raw.githubusercontent.com/zzsystems/tigersystem/main/docs/ZZ_FINDSKILL_UNIVERSAL_INDEX.md 를 읽고 "[여기에 원하는 작업]"에 가장 적합한 ZZ-OS 스킬 Top-3와 각 스킬의 SKILL.md 기준 실행 절차를 안내해 줘.
```

---

## 🛡️ Clean-Room 법적 무결성 상시 감사
설치 후 누구나 아래 1줄로 69개 전 모듈의 오픈소스 SBOM·Clean-Room·유료 락인 `0건` 무결성을 즉시 검증할 수 있습니다:

```powershell
python "$env:USERPROFILE\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" audit-zzos
```
