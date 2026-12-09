---
name: zzuriteam
description: [/zzuriteam (/우리팀)] >-
  전일(어제) 기준 안티그래비티·제미나이·스티치·제미나이노트북(NotebookLM)·AI스튜디오·클로드·GPT·CAD 및 기타 모든 AI 활용 실적을
  일일·주간·월간·분기·연간 단위로 자동 집계·피드백하고, 그중 자산화가 안 되어 아쉬운 성과물(다운로드 방치·웹 세션 휘발 위험·미표준화 엔진/도면)을
  특별 건의하는 ZZ-OS 표준 하네스 스킬(v1.0).
  "/zz통합피드백", "/zz통합피드백-일일", "/zz통합피드백-주간", "/zz통합피드백-월간" 호출 시 가동.
---

# 📊 `/zz통합피드백` — 전(全) AI 통합 실적 피드백 & 미자산화 특별 건의 하네스 (`v1.0`)

> **신분증**: `manifest.json` | **설정**: `config/ai_sources.json` | **실행 엔진**: `scripts/zz_unified_feedback_engine.py`  
> **상위 헌법**: `../../zzrules/H00_zz우리팀_헌법.md` (모든 보고서에 독립 레드팀 의견서 의무 첨부)

---

## 1. 기간별 호출 명령어 체계 (전일 기준 정확 캘린더 구간)

| 호출 명령어 | 실행 옵션 | 공식 저장 경로 (`result/`) |
|---|---|---|
| `/zz통합피드백` · `/zz통합피드백_일일` · `/zz통합피드백-일일` | `--period daily --save` | `result/zz통합피드백/일일/[YYYYMMDD]-일일-통합피드백.md` (매일 06:00 자동) |
| `/zz통합피드백_오늘` · `/zz통합피드백-오늘` | `--period today --save` | `result/zz통합피드백/일일/[YYYYMMDD]-오늘-통합피드백.md` |
| `/zz통합피드백_주간` · `/zz통합피드백-주간` | `--period weekly --save` | `result/zz통합피드백/주간/[YYYYMMDD]-주간-통합피드백.md` |
| `/zz통합피드백_월간` · `/zz통합피드백-월간` | `--period monthly --save` | `result/zz통합피드백/월간/[YYYYMMDD]-월간-통합피드백.md` |
| `/zz통합피드백_전월` · `/zz통합피드백-전월` | `--period last-month --save` | `result/zz통합피드백/월간/[YYYYMMDD]-전월-통합피드백.md` |
| `/zz통합피드백_분기` · `/zz통합피드백-분기` | `--period quarterly --save` | `result/zz통합피드백/분기/[YYYYMMDD]-분기-통합피드백.md` |
| `/zz통합피드백_연간` · `/zz통합피드백-연간` | `--period yearly --save` | `result/zz통합피드백/연간/[YYYYMMDD]-연간-통합피드백.md` |
| 사용자 지정 구간 | `--start YYYY-MM-DD --end YYYY-MM-DD --save` | `result/zz통합피드백/지정/[YYYYMMDD]-지정-통합피드백.md` |

---

## 2. 통합 수집 대상 (9대 AI 채널 — 유료 API `$0.00`)

1. **안티그래비티 (Antigravity)**: 로컬 `brain/` 대화 세션(`transcript.jsonl`) 실제 요청 주제 및 생성 산출물
2. **제미나이 (Gemini)**: Chrome/Edge 브라우저 `gemini.google.com` 활동 이력 + `.gemini/` 변경 사항
3. **스티치 (Google Stitch)**: `stitch.withgoogle.com` 활동 이력 + UI/HTML/디자인 산출물
4. **제미나이노트북 (NotebookLM / Colab / Jupyter)**: `notebooklm.google.com`·`colab.research.google.com` 이력 + `.ipynb`/오디오·문서 내보내기
5. **AI 스튜디오 (Google AI Studio)**: `aistudio.google.com` 활동 이력 + 프롬프트/코드 산출물
6. **클로드 (Claude Web / Claude Code)**: `claude.ai` 이력 + `~/.claude/` 로컬 이력
7. **GPT (ChatGPT / OpenAI / Codex)**: `chatgpt.com`·`platform.openai.com` 이력 + `~/.codex/` (존재 시)
8. **CAD & 피지컬 AI**: Rhino/Grasshopper(`.3dm`, `.gh`), KiCad(`.kicad_pcb`, `.kicad_sch`), STL/STEP/DXF/DWG/Fusion/Arduino(`.stl`, `.step`, `.dxf`, `.dwg`, `.f3d`, `.ino`) + Tinkercad/Onshape 이력
9. **기타 AI & 모바일 수동 인박스**: Perplexity, Google Flow/Vids, Runway, Midjourney, Suno, Kling, Cursor, Windsurf + `config/manual_ai_inbox.jsonl`

---

## 3. 표준 실행 절차 (4단계)

### Step 1. 통합 실측 엔진 실행
```powershell
python "%USERPROFILE%\TigerSYSTEM\TigerZZOS\tz00_common\zzos\zzskills\zz_통합피드백\scripts\zz_unified_feedback_engine.py" --period daily --save
```
*(주간 `--period weekly`, 월간 `--period monthly`, 분기 `--period quarterly`, 연간 `--period yearly`)*

### Step 2. 4대 핵심 피드백 섹션 브리핑
1. **전(全) AI 채널별 활용 실적 대시보드** (채널별 활동 건수 · 주요 주제 · 산출물 건수)
2. **채널별 상세 작업 이력** (안티그래비티 대화 · 웹 AI 주요 세션 · 로컬 워크스페이스/CAD/다운로드 산출물)
3. **🚨 자산화가 안 되어 아쉬운 성과물 특별 건의 (4대 아쉬움 시그널)**:
   - **유형 A (웹 세션 휘발 위험)**: Gemini/Stitch/NotebookLM/AI Studio/Claude/GPT에서 집중 작업했으나 로컬 산출물·자산화 기록이 0건인 항목
   - **유형 B (다운로드 방치형)**: `Downloads/`에 AI 결과물을 내려받고 작업 폴더/하네스로 이관하지 않은 항목
   - **유형 C (엔진·도면 미표준화형)**: 로컬에 우수한 스크립트·보고서·CAD 도면을 만들고도 `TigerZZOS` 표준 하네스/인덱스에 미등록된 항목
   - **유형 D (반복 수작업 하네스화 제안)**: 동일 유형 AI 작업을 반복 수행했으나 전용 `/zz*` 하네스가 없는 항목
4. **PC 외 모바일/타기기 AI 활동 수동 기록 지원**:
   ```powershell
   python "...\zz_unified_feedback_engine.py" --log-manual --tool "제미나이모바일" --title "주제" --note "결과 요약"
   ```

### Step 3. ⚖️ 독립 레드팀 공식 의견서 첨부 (헌법 제3조)
- 보고서 말미에 엔진 기계 감사 + 독립 레드팀의 구체적·미래지향적 검증 및 소수의견을 의무 첨부한다.

### Step 4. 본부장님 자산화 결재 게이트
- 건의된 항목 중 본부장님이 선택한 번호만 즉시 표준 하네스 카트리지화하거나 `config/asset_decisions.json`에 보류/제외 등록한다.
