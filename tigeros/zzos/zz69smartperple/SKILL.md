---
name: zz69smartperple
description: "$0 Clean-Room Perplexity 대항마(스팬 BM25+TF-IDF RRF·직접URL·사후 verify-md) + 5~20회 100항목 97%x97% 자동검증·자동폐기 및 /zzsmartresearch 경쟁 엔진. (/zzsmartperple · /zz스마트퍼플)"
---

# /zz69smartperple (= /zzsmartperple · /zz스마트퍼플) — TigerOS v3.0 스마트 퍼플렉서티 & 97×97 자동폐기 게이트 (`v2.1`)

> **공식 4조 1셋트**: `/zz69smartperple` · `/zzsmartperple` *(활성 표준)* · `/zz스마트퍼플` · `/zz스마트퍼플_적용기법`  
> **경쟁 대항마 구도**: Google Deep Research 대항마 **`/zzsmartresearch` (#60)** ⚔️ Perplexity 대항마 **`/zzsmartperple` (#69)**  
> **자립 실행 엔진**: [scripts/zzsmartperple_engine.py](./scripts/zzsmartperple_engine.py) · [scripts/zz97gate_engine.py](./scripts/zz97gate_engine.py) · [scripts/zz_doc_publisher.py](./scripts/zz_doc_publisher.py) *(Python 3 stdlib + 선택적 BS4[MIT] · `$0`)*

## 1. 절대 불변 품질 헌법 (5~20단계 꼬리물기 Q&A · 97% × 97% 수렴 · 자동폐기 · HTML/PDF 자동출판)
1. **꼬리물기 연속 심화 Q&A 체인 (최소 5단계 ~ 최대 20단계 · `P13`)**: Perplexity 핵심 특성에 맞게 1단계 답변에서 핵심 엔티티·수치를 추출해 다음 꼬리 질문(`Q01 → Q02 → ... → Q20`)을 연쇄 도출하고, **모든 Q&A 단계마다 직접 URL·Tier·RRF 근거(`[N]`)를 100% 유지**한 채 최종 보고서에 통합 반영한다.
2. **100개 독립 실측 검증 항목 (`V001`~`V100`)**: 직접 URL(래퍼 0건), 출처 권위(Tier 1~4), 스팬·원문 정독, 5~20단계 Q&A 맥락 연결성, 인용 정합성, 숫자 무결성, 상충 검증, 무보일러플레이트, `/zzhumanprompt` AI 티 0점, SHA-256 감사 추적성 10대 영역 전수 계측.
3. **최소 5회 ~ 최대 20회 자동 반복**: `iter < 5` 조기 종료 금지. `iter >= 5`라도 **100개 항목 중 단 1개라도 격차 >= 3.0% (`< 97.0%`)**이면 **20회차까지 끝까지 표적 보강·Q&A 심화·재검증 완주**.
4. **최종 자동폐기(Auto-Discard) & HTML/PDF 동시 출판**: 20회차 완주 후 **97개 이상 항목에서 97.0% 이상** 달성 시 `.md` + Zero-CDN `.html` + 무헤더 A4 `.pdf` + SHA-256 인증서 동시 출고. 미달 시 임시 `.md/.json/.html/.pdf`를 **`os.remove()`로 즉시 물리 삭제**하고 `AUTO_DISCARDED_AUDIT.json`만 보존.

## 2. 호출 즉시 실행 프로토콜
```powershell
# 1) 모듈 정보 · 12대 기법 · 자가 무결성 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz69smartperple\scripts\zzsmartperple_engine.py" info
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz69smartperple\scripts\zzsmartperple_engine.py" techniques
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz69smartperple\scripts\zzsmartperple_engine.py" verify

# 2) /zzsmartperple 5~20회 100항목 97%x97% 수렴·자동폐기 실행 (권위 보고서 공식 출고)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz69smartperple\scripts\zz97gate_engine.py" gate --engine smartperple --topic "<주제>" --out "<출력접두사>"

# 3) /zzsmartresearch vs /zzsmartperple 동시 경쟁 배틀 (둘 다 5~20회 97%x97% 게이트 적용)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz69smartperple\scripts\zz97gate_engine.py" compete --topic "<주제>" --out-dir "<경쟁출력폴더>"

# 4) 생성된 마크다운 보고서 사후 기계 검증 (verify-md)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz69smartperple\scripts\zzsmartperple_engine.py" verify-md --md "<보고서.md>" --json "<근거.json>"
```

## 3. 상세 레퍼런스 (Progressive Disclosure)
- 12대 기법·100개 검증 센서(`V001~V100`) 명세: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` + `/zz58humanprompt` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz69smartperple" --with-opensource`)
