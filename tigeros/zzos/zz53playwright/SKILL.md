---
name: zz53playwright
description: "/zzllm·/zzagy 브라우저 로봇팔·웹앱 0-에러 QA·A3/A4 PDF·Direct 실시간 캔버스 녹화·웹 수집 엔진. (/zzplaywright · /zz타이거봇)"
---

# /zz53playwright (= /zzplaywright · /zz타이거봇) — TigerOS v3.0 범용 브라우저 로봇팔·QA·실시간 녹화 엔진 (`v1.0`)

> **공식 4조 1셋트**: `/zz53playwright` · `/zzplaywright` *(활성 표준)* · `/zz타이거봇` · `/zz타이거봇_적용기법`  
> **이중 무대 핵심 역할**: **`/zzcraft`**(0-에러·0-CDN QA · A3/A4 정밀 인쇄 · 3채널 배포 검증) + **`/zzdirect`**(실시간 캔버스 타임랩스 MP4 녹화 · 동적 웹 데이터 수집 · 다회차 음성/Z-Order 회귀 검증) + **`/zzllm·/zzagy`**(JSON 액션스크립트 브라우저 로봇팔)  
> **자립 실행 엔진**: [scripts/zzplaywright_engine.py](./scripts/zzplaywright_engine.py) *(Playwright Apache-2.0 · 로컬 Edge 헤드리스 · `$0`)*

## 1. 호출 즉시 실행 프로토콜 (5대 모드)
```powershell
# 1) [QA] 콘솔에러·페이지에러·외부CDN·HTTP오류 0건 실측 감사 + 스크린샷 증거
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\scripts\zzplaywright_engine.py" qa "http://127.0.0.1:8737" --out-dir "<출력폴더>"

# 2) [PDF/PNG] HTML·SVG·URL → 초고화질 PNG + 정확한 A3/A4 PDF 인쇄
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\scripts\zzplaywright_engine.py" pdf "<대상.html|URL>" --out-dir "<출력폴더>" --format A3 --landscape

# 3) [SCRAPE] JS 렌더링 완료 DOM(제목·표·링크·본문) 구조화 JSON 추출 (/zzdirect 인포그래픽·/zzllm 리서치)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\scripts\zzplaywright_engine.py" scrape "<URL>" --out "<결과.json>"

# 4) [RUN] /zzllm·/zzagy JSON 액션스크립트(goto/click/fill/select/press/wait/extract/screenshot) 자율 실행
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\scripts\zzplaywright_engine.py" run "<actions.json>" --out-dir "<출력폴더>"

# 5) [RECORD] /zzdirect(d) 실시간 드로잉·웹 애니메이션 WebM/MP4 자동 녹화 (/zzdirect(v) 직결)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\scripts\zzplaywright_engine.py" record "http://127.0.0.1:8737" --out-dir "<출력폴더>" --sec 8 --mp4
```

## 2. 레퍼런스 & 검증 자산 (Progressive Disclosure)
- Direct/Craft 이중 활용 아키텍처·JSON 액션 스키마·StateGraph: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright" --with-opensource`)
