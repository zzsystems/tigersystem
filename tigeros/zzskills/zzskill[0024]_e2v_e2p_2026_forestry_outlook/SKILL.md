---
name: zzskill_0024_e2v_e2p_2026_forestry_outlook
vault_id: "0024"
antigravity_native: true
managed_by: zzassetization
description: "[0024] e2v_e2p_2026산림임업전망 — 정부·기관 200분급 대형 이벤트 영상을 유료 API $0.00으로 40장 고품질 교육 PPT(E2P)와 20분 압축 브리핑 동영상(E2V)으로 10:1 압축 생산하는 영구 재활용 우렁각시 스킬 (공식 호출: /zzcallup[0024] = /zz우렁각시[0024], 구 /zzrecall[0024] 호환)"
---

# [0024] e2v_e2p_2026산림임업전망 (Antigravity 특화 우렁각시 스킬)

> **금고 번호**: `[0024]`  
> **공식 호출 출구**: **`/zzcallup[0024]`** (`= /zz우렁각시[0024]`, `/우렁각시[0024]`, 구 `/zzrecall[0024]` 호환)  
> **내부 금고**: `%USERPROFILE%\TigerSYSTEM\tigeros\zzskills\zzskill[0024]_e2v_e2p_2026_forestry_outlook`  
> **원본 작업**: 2026산림임업전망(3시간 16분 45초 / ~200분) 정부 이벤트 → 40장 상세 교육 PPT(E2P) + 20분 압축동영상(E2V)  
> **핵심 기법**: `yt-dlp` 자막추출·웹팩트체크 + `matplotlib` 10차트·`python-pptx` 9레이아웃(Safe Zone `y<=6.45"`) + PowerPoint COM 1080p PNG + 남·여 듀오 `edge-tts` `/loop` 20분 자동수렴·`-14 LUFS`·하단 자막 번인·6챕터 MP4 (`$0.00`)  
> **표준 준수**: Antigravity 특화 네이티브 규격 (외부 Claude/MCP 종속 0%)

---

## 1. 핵심 요약
정부(산림청·국립산림과학원 등)·공공기관·학회가 매년 주관하는 **2~4시간(200분급) 대형 이벤트·전망대회 영상**을 유료 API 지출 **$0.00**으로 10:1 고밀도 압축하여, **① E2P(40장 모던 벡터 교육 PPTX·PDF)**와 **② E2V(20분 1080p FHD 브리핑 동영상 MP4·SRT·대본타임라인)**를 원스톱으로 재현 생산하는 우렁각시 스킬입니다.

---

## 2. 재현 실행 절차 (Antigravity Native — `/graph` 5단계)

### Stage 1. 이벤트 자막 추출 & 팩트체크
1. `yt-dlp --skip-download --write-auto-subs --sub-langs ko`로 자막(`.vtt`)과 메타데이터(`.info.json`)를 `upload/`에 수집한다.
2. 중복 롤링 VTT를 30초 타임스탬프 블록으로 정제하고, **웹검색으로 연사 성명·소속·기관명·핵심 수치를 100% 팩트체크 교정**한다.
3. `/grill-me`로 집중 주제(75% 비중)와 대상 청중, PPT 분량(35~45장), 영상 방식(PPT 브리핑형)을 확정하고 `result/[001]_구조화요약_및_목차설계.md`를 발행한다.

### Stage 2. E2P (40장 모던 벡터 PPTX · PDF · 1920×1080 PNG)
1. `assets/e2p_ppt_engine.py`를 호출하여 16:9 와이드 PPTX를 빌드한다:
   - **9종 전용 레이아웃**: `cover`, `divider`, `kpi_grid`, `chart_split`, `two_col_vs`, `cards_4`, `cards_3`, `process_flow`, `table_insight`, `checklist_action`
   - **하단 자막 Safe Zone**: 본문 콘텐츠 `y <= 6.45"`, 푸터 `y = 7.04"` 엄격 분리
   - **차트 무결점 규칙**: `Malgun Gothic` 호환 화살표(`→`, `\u2192`)만 사용(`➔` 금지), `PIL.Image` 비율 계산으로 차트 카드 정중앙 피팅
   - **발표자 노트 내장**: 각 슬라이드 나레이션 대본과 원본 타임스탬프 자동 기입
2. Microsoft PowerPoint COM으로 배포용 PDF(`result/[003]`) 생성 후, PyMuPDF(`fitz`)로 정확히 `1920×1080` PNG 40장 추출.

### Stage 3. PPT `/loop` 시각·글리프 검수
- 대표 레이아웃·차트 PNG를 육안 검수하여 글리프 깨짐·테두리 이탈·텍스트 겹침 **0건(Early Exit)** 확정.

### Stage 4. E2V (남/여 듀오 AI 나레이션 & 20분 FHD MP4 합성)
1. `assets/e2v_video_engine.py` 실행:
   - 남(`ko-KR-InJoonNeural`)·여(`ko-KR-SunHiNeural`) 섹션 교차 합성
   - `/loop` 러닝타임 자동 수렴: `rate` 파라미터 자동 조정으로 `1,175~1,225초(20분 ±25초)` 내 무왜곡(`tempo=1.0000`) 달성
   - `loudnorm=I=-14:TP=-1.5:LRA=11` 방송·유튜브 표준 오디오 마스터링
   - `y = 970~1080px` 전용 다크 포레스트 바 + 골드 라인 + `.ass` 자막 번인(화자 라벨 0%, 본문 겹침 `0px`) + `.srt` 동시 출력
   - MP4 내장 챕터(`FFMETADATA1`) + `libx264 -tune stillimage -crf 20 -movflags +faststart` 고속 렌더링

### Stage 5. `/dod` 포렌식 감사 & 최종 보존
- `assets/verify_dod.py "<mp4_path>"` 실행 + 5개 구간 실제 프레임 육안 확인 후 `result/[001]~[006]` 순차 보존.

---

## 3. 절대 금지선 (Rule)
- 원본 파일 및 기존 `result/[001]~[999]` 덮어쓰기 절대 금지
- 자동자막 연사명·기관명 미검증 사용 금지 (반드시 팩트체크 교정)
- 차트 내 `Malgun Gothic` 미지원 특수 화살표(`➔`) 사용 금지 (`→` 강제)
- 영상 자막 내 화자 라벨 삽입 금지 및 본문 Safe Zone(`y <= 6.45"`) 침범 금지
- 외부 플랫폼(Claude 전용) 문법/종속성 잔존 금지 및 유료 종량제 API 지출 `$0.00` 엄수

---

## 4. 동봉 재활용 자산 (`assets/`)
- `assets/e2p_ppt_engine.py` — CLI 파라미터화 40장 PPTX·PDF·1080p PNG 빌더
- `assets/e2v_video_engine.py` — CLI 파라미터화 20분 남/여 듀오 FHD MP4·SRT·챕터 빌더
- `assets/verify_dod.py` — `/dod` 오디오·비디오·챕터·프레임 포렌식 자동 검증기
- `assets/ref_2026_slides_part1.py` / `ref_2026_slides_part2.py` — 2026산림임업전망 40장 마스터 레퍼런스 데이터
