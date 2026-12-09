---
name: zzopensource
description: "딥마인드·글로벌 최정상 연구진이 공유하는 최고급(SOTA) 딥러닝 AI 오픈소스와 로컬/무료 GPU 파이프라인을 최우선 적용하여 LLM 토큰 소모를 최소화하고 최종 산출물 품질을 극대화하는 ZZ-OS 핵심 실행 헌법 스킬(/zzopensource). 저품질 무료 우회(/zz무료도로주행 류)를 엄격히 배격하며, 단독 호출('/zzopensource', 'zzopensource', '/zz오픈우선', '/zz무료우선', '오픈소스우선', '토큰최소화') 및 '/zzstart' 부팅 시 기본 자동 장착되어 100% 가동한다."
---

# /zzopensource — SOTA 딥러닝 오픈소스 최우선 · 토큰 최소화 · 결과 극대화 엔진

> **공식 슬래시 명령**: `/zzopensource` *(별칭: `/zz오픈우선`, `/zz무료우선`)*  
> **기본 장착 연동**: **`/zzstart` (`타이거스타트`, `tigerstart`) 호출 시 100% 자동 기본 장착**  
> **핵심 정의**: 싸구려·저품질 우회가 아닌, **Google DeepMind · Hugging Face · PyTorch · Meta AI 등 세계 최정상급 SOTA 딥러닝 오픈소스 자체를 최우선 적용해 토큰 소모는 최소화하고 결과 품질은 상업용 Tier-1 이상으로 극대화**하는 전략 프로토콜.

---

## 1. 절대 철학 (Anti-Low-Quality & SOTA Open-Source First)
1. **저품질 타협 0% (No Cheap Shortcuts)**:
   - `/zz무료도로주행` 같은 "무료니까 대충·질 낮은 결과"는 **절대 불허**한다.
   - 반드시 **최고급(Tier-1 / SOTA) 결과물**을 목표로 하며, 그 수단으로 세계 최정상 오픈소스 모델·라이브러리·로컬/무료 GPU(Colab T4/L4 등)를 1순위로 채택한다.
2. **토큰 다이어트 & 결정론적 오프로드 (Token Minimization)**:
   - 반복 처리·대량 파싱·영상/음성/문서 변환·데이터 집계는 **LLM 토큰으로 돌리지 않고 Python/CLI/오픈소스 엔진 스크립트 1회 작성 후 로컬 실행**으로 오프로드한다.
   - LLM 프리미엄 토큰은 **오직 고차원 설계·아키텍처 판단·핵심 코드 작성·최종 품질 검수**에만 핀포인트 투입한다.
   - 거대 파일 전체 반복 로딩을 금지하고 필요한 라인 범위·SQLite/JSON 인덱스·요약 메타데이터만 조회한다.
3. **품질 미달 시 하이브리드 에스컬레이션 게이트**:
   - 1순위 오픈소스 실행 후 자체 정량·육안 검증(Harness)에서 최고급 기준에 미달하면, **저품질 결과물을 그대로 넘기지 않는다.**
   - ① 더 상위 SOTA 오픈소스로 즉시 교체하거나, ② 오픈소스로 대체 불가능한 핵심 10~15% 구간만 본부장님께 투명하게 사전 보고 후 하이브리드(예: Google AI Ultra Veo 3 / Gemini Pro 핀포인트) 결합한다.

---

## 2. 분야별 최상급(SOTA) 딥러닝 오픈소스 우선 채택 매트릭스

| 작업 분야 | 1순위 SOTA 오픈소스 / 로컬·무료 GPU 엔진 | 토큰·비용 절감 효과 |
| :--- | :--- | :--- |
| **음성 인식 (ASR · 자막)** | `faster-whisper` (`Whisper large-v3-turbo`), `WhisperX` (음소 정렬) | API 과금 $0 · 0.00ms 정밀 타임스탬프 |
| **음성 합성 (TTS · 다중성우)** | `edge-tts`, `F5-TTS`, `CosyVoice 2`, `Kokoro`, `XTTS-v2` | 감정/피치/속도 정밀 제어 · $0 무제한 |
| **립싱크 · 안면 모션 · 영상** | `MuseTalk 1.5`, `LivePortrait`, `Wan2.1`, `FFmpeg`, `OpenCV`, `Remotion` (+ 무료 Colab T4) | 85% 구간 $0 대량생산 · 초고화질 |
| **문서 파싱 · OCR · 복제** | `PyMuPDF(fitz)`, `Docling`, `Marker`, `PaddleOCR`, `python-docx`, `lxml(OOXML/HWPX)` | 레이아웃 Zero-Drift · LLM 토큰 95% 절감 |
| **비전 · 배경제거 · 객체인식** | `SAM 2`, `YOLO11`, `rembg`, `Pillow`, `InsightFace(ArcFace)` | 100% 로컬 정량 측정 · $0 |
| **로컬 LLM · 임베딩 · RAG** | `Gemma 3` (Google DeepMind), `Qwen 2.5/3`, `BGE-M3`, `FAISS`/`SQLite FTS5` (Ollama/vLLM) | 대량 분류·임베딩·검색 토큰 0 소모 |
| **데이터 분석 · ML · 시각화** | `DuckDB`, `Polars`, `PyTorch`, `LightGBM`, `scikit-learn`, `ECharts`/`Plotly` | 초대용량 고속 연산 · 0-토큰 분석 |
| **3D · CAD · 전자도면** | `CadQuery`, `OpenSCAD`, `Blender CLI`, `KiCad CLI`, `Trimesh`, `Rhino Python` | 정밀 공학 모델 자동 생성 |

---

## 3. 실행 절차 (SOP — 단독 호출 & `/zzstart` 기본 장착 공통)
1. **작업 분해 및 라우팅 선언 (착수 전 1줄)**:
   - 작업 요청을 **[A] 오픈소스/로컬 스크립트 처리 구간 (85~100%)**과 **[B] LLM 핵심 설계·판단 구간 (0~15%)**으로 분리한다.
2. **SOTA 오픈소스 엔진 선택 & 실행**:
   - 위 매트릭스 및 최신 Google DeepMind / Hugging Face SOTA 오픈소스 중 해당 과제 최고 품질 모델을 선택해 실행한다.
   - 로컬 실행 가능 시 로컬에서 즉시 실행하고, GPU 연산(립싱크·고급 TTS·확산 모델 등)은 무료 Colab T4/L4 노트북 또는 경량 양자화 모델로 $0 실행한다.
3. **토큰 최소화 컨텍스트 운용**:
   - 파일 수정은 전체 재작성 대신 `edit_file` 정밀 패치를 우선 사용하고, 대량 검증·집계는 Python 검증 스크립트 1회 실행으로 요약 결과만 수신한다.
4. **최고급 품질 게이트 (Tier-1 Verification)**:
   - 최종 결과물이 "오픈소스라서 어쩔 수 없는 품질"이 아니라 **상업용 최상급 품질**인지 정량·시각 검증 후 보고한다.
   - 결과 보고 말미에 **적용한 SOTA 오픈소스 스택 & 토큰/비용 절감 효과**를 1~2줄로 명시한다.
