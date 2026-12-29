---
name: zz60smartresearch
description: "$0 무제한 10축 150+직접URL·100+도메인·원문정독·A++교차검증·1클릭 MD/PDF 딥리서치 스튜디오. (/zzsmartresearch · /zz스마트리서치)"
---

# /zz60smartresearch (= /zzsmartresearch · /zz스마트리서치) — TigerOS v4.0 범용 스마트 딥리서치 엔진

> **공식 4조 1셋트**: `/zz60smartresearch` · `/zzsmartresearch` · `/zz스마트리서치` · `/zz스마트리서치_적용기법`  
> **순수 범용 14대 기법 결정체**: 비용 `$0.00` 무제한 · 외부 CDN `0건` · 유료 API 락인 `0%` · 110항목 실측 **D01~D04 `95.6%` / 문서 `107.5%` / 종합 `124.0%`** (vs Gemini 원본)  
> **자립 실행 엔진**: [scripts/zzsmartresearch_engine.py](./scripts/zzsmartresearch_engine.py) *(Python 3 stdlib + 선택적 BS4[MIT]/PyMuPDF · `$0`)*  
> **범용 웹앱 본체**: [scripts/zzsmartresearch_webapp.html](./scripts/zzsmartresearch_webapp.html) *(Zero-CDN 단일 파일 배포 가능)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 모듈 정보 및 무손실 탑재 14대 핵심 기법 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" info
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" techniques

# 2) 새 프로젝트 폴더에 일반 배포용 zzDeepResearch Studio v5.0 즉시 설치
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" scaffold --dir "<대상폴더>"

# 3) 로컬 무제한 서버 즉시 실행 (10축 150+ 직접URL · 100+ 고유도메인 · 원문정독 · 1클릭 MD/PDF)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" serve --port 8787 --open

# 4) 터미널 배치 심층 리서치 (.md + .pdf + .json 자동 생성) 및 자가 무결성 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" run --topic "<주제>" --out "<출력접두사>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch\scripts\zzsmartresearch_engine.py" verify
```

## 2. 절대 불변 5대 철칙
1. **직접 원문 URL & 도메인 다양성 상한제**: 리다이렉트 래퍼 `0건` · 일반 도메인 최대 2건 / 애그리게이터 최대 1건 제한으로 **100+ 고유 직접 퍼블리셔 도메인** 확보.
2. **4-Round 재귀 탐색 & 병렬 원문 정독**: 10축 단문 병렬 뉴스(한·영) + 학술(OpenAlex·CrossRef·arXiv·EPMC) + GitHub + 위키(규정 UA) + 엔티티 재귀 추적 + **상위 85페이지 Full-Text 병렬 정독**.
3. **6대 정량 팩트 교차·상충 검증 & `A++` 인장**: 투자·비율·출하·공학·경제성·표준 6대 정량 지표 채굴, 다중 도메인 교차검증/상충 양면검증 자동 판별, 깨진 각주 `0건` 자동 감사.
4. **무보일러플레이트 한국어 소화 & `/zz58humanprompt` 5대 코드**: 10개 장 고유 전개(반복 문장 `0건`), `KILLCRITIC`·`X10THINK`·`/HUMAN`·`ALT3`·`ELI10` 및 AI 클리셰 `0점` 자동 순화.
5. **Dual-Mode 0-에러 & 5종 즉시 출판**: 로컬 서버(12초 완주 · 무헤더 A4 PDF) + 정적 `file://` 단독 실행 모두 콘솔 에러 `0건`, 1클릭 `[⬇ MD]` / `[⬇ PDF]` / HTML / 16:9 슬라이드 / JSON 출판.

## 3. 상세 레퍼런스 (Progressive Disclosure)
- **14대 기법 완전 명세 & 110항목 실측 근거**: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- **평가·트리거 시험지**: [evals/evals.json](./evals/evals.json)
- **오픈소스 SBOM & Clean-Room 5중 방어**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` + `/zz58humanprompt` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz60smartresearch" --with-opensource`)

## [97×97 자동검증·자동폐기 & /zzsmartperple 경쟁 모드]
- 5~20회 100항목 97%×97% 수렴·자동폐기 게이트 실행: `python "%USERPROFILE%\tigersystem\tigeros\zzos\zz69smartperple\scripts\zz97gate_engine.py" gate --engine smartresearch --topic "<주제>" --out "<출력접두사>"`
- `/zzsmartresearch` vs `/zzsmartperple` 경쟁 배틀: `python "%USERPROFILE%\tigersystem\tigeros\zzos\zz69smartperple\scripts\zz97gate_engine.py" compete --topic "<주제>" --out-dir "<경쟁출력폴더>"`
