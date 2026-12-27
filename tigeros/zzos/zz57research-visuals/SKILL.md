---
name: zz57research-visuals
description: "Google Gemini research-visuals $0 Clean-Room 3-Track(2x HTML/SVG 정밀차트·Cutaway 투명단면+HTML리더선·최소텍스트 지도) 리서치 시각화 OS 엔진. (/zzresearch-visuals · /zz리서치시각화)"
---

# /zz57research-visuals (= /zzresearch-visuals · /zz리서치시각화) — TigerOS v3.0 3-Track 리서치 시각화 엔진 (`v1.0`)

> **공식 4조 1셋트**: `/zz57research-visuals` · `/zzresearch-visuals` · `/zz리서치시각화` · `/zz리서치시각화_적용기법`  
> **원본 기원**: `google-gemini/demolab` (`research-visuals`, Apache-2.0 · 8,579★ · 블라인드 승률 `90.4%` · Mermaid 대비 `78승 2패 97.5%`)  
> **자립 실행 엔진**: [scripts/zzresearch_visuals_engine.py](./scripts/zzresearch_visuals_engine.py) *(Python 3 stdlib · `$0` · `GEMINI_API_KEY` 불필요)*

## 1. 3-Track 자동 분리 규칙 (한글·숫자 뭉개짐 0%)
1. **Track 1 (`precision_svg`)**: 정밀 차트·통계·흐름도는 이미지 생성기를 배제하고 2배 해상도 순수 HTML/SVG 코드로 생성.
2. **Track 2 (`cutaway_html`)**: 기계·해부 단면도(Cutaway)는 글자 없는 투명 배경 위에 HTML 라벨·리더선을 분리 오버레이.
3. **Track 3 (`minimal_map`)**: 지도·자연과학 다이어그램은 최소 텍스트 벡터 레이어로 구성.

## 2. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz57research-visuals\scripts\zzresearch_visuals_engine.py" route --brief "<시각화 주제>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz57research-visuals\scripts\zzresearch_visuals_engine.py" chart --title "<제목>" --data "항목A:90.4,항목B:35.3" --out chart.svg
```

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 ([APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md))
