---
name: zz61smartnotebook
description: "$0 Clean-Room 멀티소스 지식 노트북·6대 KPI 인포그래픽·12장 편집가능 PPTX·오디오 대담 통합 변환 엔진. (/zzsmartnotebook · /zz스마트노트북)"
---

# /zz61smartnotebook (= /zzsmartnotebook · /zz스마트노트북) — TigerOS v4.0 범용 스마트노트북 엔진

> **공식 4조 1셋트**: `/zz61smartnotebook` · `/zzsmartnotebook` · `/zz스마트노트북` · `/zz스마트노트북_적용기법`  
> **브랜드 통일 표준**: 외부 노트북 서비스 명칭을 쓰지 않고 **100% Clean-Room 독자 브랜드 `SmartNotebook`**으로 통일 · `/zz60smartresearch`(`/zzsmartresearch`)와 네이티브 직결  
> **자립 실행 엔진**: [scripts/zzsmartnotebook_engine.py](./scripts/zzsmartnotebook_engine.py) *(Python 3 stdlib + MIT `python-pptx` · 외부 CDN 0건 · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 모듈 정보 및 무손실 탑재 10대 시각·슬라이드 변환 기법 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook\scripts\zzsmartnotebook_engine.py" info
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook\scripts\zzsmartnotebook_engine.py" techniques

# 2) 임의의 보고서(.md/.pdf/.txt) -> SmartNotebook 소스팩(.md) + 인포그래픽 보드(.html) + 12장 편집가능 PPTX(.pptx) 즉시 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook\scripts\zzsmartnotebook_engine.py" convert --input "<원본파일>" --topic "<주제>" --out "<출력접두사>"

# 3) 모듈 자가 무결성 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook\scripts\zzsmartnotebook_engine.py" verify
```

## 2. 절대 불변 5대 철칙
1. **수집 단계부터 시각 재료 사전 구조화 (Visual-First)**: 6대 Hero KPI 빅넘버 · 연도별 시계열 타임라인 · 좌우 대립 구도(기대 vs 현실 · 한국 vs 글로벌) · 12장 결론형 슬라이드 스토리보드를 최상단에 고정 배치.
2. **1클릭 3종 동시 출고**: ① SmartNotebook 최적화 통합 소스팩(`.md`) + ② Zero-CDN 인터랙티브 인포그래픽 보드(`.html`) + ③ 100% 수정가능 16:9 네이티브 PowerPoint(`.pptx`).
3. **3종 맞춤 프롬프트 기본 탑재**: 슬라이드 덱용 · 1페이지 인포그래픽용 · 2인 애널리스트 오디오 대담용 한국어 프롬프트를 자동 생성해 어떤 AI 노트북 도구에서도 1클릭 복붙 활용.
4. **환각 0% & `/zz58humanprompt` 준수**: 입력 원문에 실측된 숫자와 `[출처]` 번호만 인용하고 12대 AI 클리셰(`혁신적인·패러다임·획기적인` 등) `0건` 유지.
5. **Clean-Room `$0` 주권**: 타사 상표·코드·UI 복제 `0%`, 유료 API 강제 락인 `0건`, `/zz60smartresearch` 웹앱 및 AWS `zzarchive.kr` `#021`과 완전 연동.

## 3. 상세 레퍼런스 (Progressive Disclosure)
- **10대 변환 기법 완전 명세**: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- **평가·트리거 시험지**: [evals/evals.json](./evals/evals.json)
- **오픈소스 SBOM & Clean-Room 근거**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` + `/zz58humanprompt` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz61smartnotebook" --with-opensource`)
