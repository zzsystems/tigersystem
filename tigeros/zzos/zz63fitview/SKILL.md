---
name: zz63fitview
description: "화면넘침(세로스크롤) 0% 여백맞춤 우선 + 글자체·글씨크기·명도대비(WCAG AAA) 시인성 극대화 감사·자동적용 엔진. (/zzfitview · /zz시인성)"
---

# /zz63fitview (= /zzfitview · /zz시인성) — TigerOS v4.0 화면맞춤·시인성 최적화 엔진

> **공식 4조 1셋트**: `/zz63fitview` · `/zzfitview` *(활성 표준)* · `/zz시인성` · `/zz시인성_적용기법`  
> **2대 절대 법칙 (우선순위 불변)**:  
> 1. **제1법칙 — 화면넘침 0% · 여백 있는 1-Screen 화면맞춤**: 시작화면·대시보드가 표준 노트북/데스크톱 뷰포트(`1280×720`~`1920×1080`)에서 아래로 스크롤 없이 쾌적한 여백(12~18%)을 유지하며 한 화면에 정확히 수납된다.  
> 2. **제2법칙 — 시인성 최우선 (글자체·글씨크기·고대비)**: 화면맞춤 확보 후 한글 최적 산세리프(`Pretendard`/`SUIT`/`Noto Sans KR`/`Malgun Gothic`), 최소 글씨 하한선(`본문 ≥15px` · `라벨 ≥13px`), 고명도 대비(`#111827`/`#374151` on `#FFFFFF` WCAG AAA) 및 실시간 글씨크기·글꼴 전환을 적용한다.  
> **자립 실행 엔진**: [scripts/zzfitview_engine.py](./scripts/zzfitview_engine.py) *(Python 3 stdlib · 외부 패키지 0개 · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) HTML 웹앱의 1-Screen 화면맞춤·시인성 100점 정량 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz63fitview\scripts\zzfitview_engine.py" audit --file "<대상.html>"

# 2) FitView 시인성 CSS + 글씨크기(보통/크게/특대)·글꼴(고딕/명조/고대비) 즉시 전환 위젯 자동 주입
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz63fitview\scripts\zzfitview_engine.py" inject --file "<대상.html>"

# 3) 엔진 자가 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz63fitview\scripts\zzfitview_engine.py" verify
```

## 2. 상세 레퍼런스 (Progressive Disclosure)
- 상세 규격·타이포그래피·대비 기준표: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz63fitview" --with-opensource`)
