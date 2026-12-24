# TigerOS v3.0 Eval Rubric · Trigger Tuning · Compounding Loop Guide

> 본 문서는 **Plane A (Build-Time 공장)** 전용 상세 지침으로, 평상시 현장 실행(Run-Time)에는 로드되지 않는다.

## 1. 스킬 품질 100점 정량 채점표 (`zzskillcreator_engine.py audit`)
| 항목 | 배점 | 만점 기준 |
| :--- | :---: | :--- |
| **1. Frontmatter & `description` 슬림화** | 20점 | `name`/`description` 존재 + `<= 120자` + 언제 켜야 하는지 명확 |
| **2. 3계층 점진적 공개 (`SKILL.md` 간결성 + `references/`)** | 20점 | `SKILL.md <= 100줄` + 상세 문서 `references/` 분리 |
| **3. 실행형 코드 (`scripts/` 내장 & 0-Error 문법)** | 25점 | `scripts/*.py` (또는 `.js`/`.ps1`) 실재 + 구문 오류 0건 |
| **4. Eval & 검증 자산 (`evals/evals.json` 또는 `verify/`)** | 15점 | Positive/Negative 트리거 세트 + 정량 Assertion >= 3개 |
| **5. SOTA & Clean-Room (`APPLIED_TECH_SBOM.md`)** | 10점 | `>= 200 bytes` + Permissive 라이선스 명시 + 이중 방어막 |
| **6. v3.0 DB 스키마 & 출고 준비 (`meta.json` v3.0)** | 10점 | `schema_version == "3.0"` + 도메인·호환 OS·채널 메타 완비 |

## 2. 4단계 폐쇄 루프 (Closed-Loop Skill Engineering)
1. **Extract / Draft (REA + Scaffold)**: 성공 사례 폴더에서 코드·증거·셋팅을 역공학 추출하거나 3계층 골격 생성.
2. **Eval (With-Skill vs Without-Skill)**: 실전 테스트 프롬프트 3~5개로 스킬 적용(A) vs 미적용(B) 병렬 실행 → Assertion 자동 채점 + 블라인드 비교.
3. **Human Review (`eval_viewer.html`)**: 브라우저 뷰어로 산출물·점수·토큰·시간을 본부장님이 직접 육안 검수 후 피드백 반영.
4. **Trigger Optimization (`Train / Test` 분할)**:
   - Positive(켜져야 할 프롬프트 6~10개) + Negative(유사하지만 안 켜져야 할 프롬프트 6~10개)를 Train/Test로 분할.
   - 과적합(Overfitting)을 막으며 Test 정확도 최대화 + 120자 이내로 압축.

## 3. Compounding Loop (복리 진화 규격)
- 실전(모두아이·AWS·유튜브)에서 오류가 1건 발생하면:
  1. 실패 입력과 기대 결과를 `evals/evals.json`에 **영구 회귀 테스트(Regression Case)**로 추가
  2. `meta.json`의 `compounding_lessons`에 1줄 기록
  3. `scripts/` 또는 `SKILL.md` 수정 후 `verify` + `eval` 재통과 확인 → 동일 오류 영구 재발 0%
