---
name: zzplaywright
description: "/zzllm·/zzagy 브라우저 로봇팔·웹앱 0-에러 QA·A3/A4 PDF·Direct 실시간 캔버스 녹화·웹 수집 엔진. (/zzplaywright · /zz타이거봇)"
---

# /zzplaywright (= /zz타이거봇 · 관리번호 #53 `/zz53playwright`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzplaywright`** *(한글형: `/zz타이거봇` · 관리·레퍼런스 원본: `zzos/zz53playwright/`)*  
> **이중 무대**: **`/zzcraft`**(0-에러·0-CDN QA · A3/A4 PDF 인쇄) + **`/zzdirect`**(실시간 캔버스 MP4 녹화 · 동적 웹 수집 · Z-Order/음성 회귀) + **`/zzllm·/zzagy`**(JSON 액션 로봇팔)  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\APPLIED_TECH_SBOM.md` (`/zz타이거봇_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) [QA] 웹앱 콘솔에러·외부CDN 0건 실측 감사 + 스크린샷 증거
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\scripts\zzplaywright_engine.py" qa "http://127.0.0.1:8737" --out-dir "<출력폴더>"

# 2) [PDF/PNG] HTML·SVG·URL → 고해상도 PNG + 정확한 A3/A4 PDF 인쇄
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\scripts\zzplaywright_engine.py" pdf "<대상.html|URL>" --out-dir "<출력폴더>" --format A3 --landscape

# 3) [SCRAPE] JS 렌더링 완료 DOM 구조화 JSON 추출
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\scripts\zzplaywright_engine.py" scrape "<URL>" --out "<결과.json>"

# 4) [RUN] /zzllm·/zzagy JSON 액션스크립트 자율 실행
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\scripts\zzplaywright_engine.py" run "<actions.json>" --out-dir "<출력폴더>"

# 5) [RECORD] /zzdirect(d) 실시간 캔버스 드로잉 WebM/MP4 녹화
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\scripts\zzplaywright_engine.py" record "http://127.0.0.1:8737" --out-dir "<출력폴더>" --sec 8 --mp4
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\SKILL.md`
- Direct/Craft 이중 활용·JSON 스키마·StateGraph: `%USERPROFILE%\tigersystem\tigeros\zzos\zz53playwright\references\`
