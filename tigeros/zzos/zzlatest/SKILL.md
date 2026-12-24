---
name: zzlatest
description: "유튜브·GitHub·HuggingFace·arXiv 실시간 최신 SOTA 기법·오픈소스 탐색·자산원장 업그레이드 레이더. (/zzlatest · /zz최신콘텐츠)"
---

# /zzlatest (= /zz최신콘텐츠 · 관리번호 #54 `/zz54latest`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzlatest`** *(한글형: `/zz최신콘텐츠` · 관리·레퍼런스 원본: `zzos/zz54latest/`)*  
> **5대 공진화 방패**: `/zzsota` + `/zzopensource` + `/zztigerbot` + **`/zzlatest`** + `/zzgamechanger` ➔ `/zzllm` · `/zzagy`  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz54latest\APPLIED_TECH_SBOM.md` (`/zz최신콘텐츠_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) [RADAR] GitHub + HuggingFace + arXiv + YouTube 공식 RSS 최신 SOTA 스캔
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz54latest\scripts\zzlatest_engine.py" radar --topic "<키워드>" --days 90 --out-dir "<출력폴더>"

# 2) [YT-SCAN] 유튜브 AI/SOTA 채널 최신 영상 즉시 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz54latest\scripts\zzlatest_engine.py" yt-scan --limit 3

# 3) [REGISTER] 검증된 최신 기법 영구등대(LATEST_SOTA_RADAR.json) 봉인
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz54latest\scripts\zzlatest_engine.py" register --title "<기법명>" --source "youtube" --domain "<분야>" --license "Apache-2.0" --url "<URL>" --summary "<요약>"

# 4) [DIFF-LEDGER] 현재 /zzllm·/zzagy 자산과 최신 후보 대조
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz54latest\scripts\zzlatest_engine.py" diff-ledger
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz54latest\SKILL.md`
- 유튜브 워치리스트·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz54latest\references\`
