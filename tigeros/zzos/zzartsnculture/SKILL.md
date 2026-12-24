---
name: zzartsnculture
description: "THE LAB 모티브 독자 예술·문화유산 5대 실험실(AI 파사드·4면 홀로그램·기가픽셀·사운드·XR) Dual-Display 스튜디오. (/zzartsnculture · /zz아트앤컬쳐)"
---

# /zzartsnculture (= /zz아트앤컬쳐 · 관리번호 #51 `/zz51artsnculture`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzartsnculture`** *(한글형: `/zz아트앤컬쳐` · 관리·레퍼런스 원본: `zzos/zz51artsnculture/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\APPLIED_TECH_SBOM.md` (`/zz아트앤컬쳐_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 5대 실험실 Dual-Display 웹앱(좌 Direct / 우 Craft + 각 ⛶ 전체화면 + 4면 홀로그램 + AI 파사드 + Web Audio 신스) 빌드
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\scripts\zzartsnculture_engine.py" build --out-dir "<출력폴더>" --title "<실험실 제목>" --artwork "<작품명>"

# 2) 2027 4단계 온라인 출고 키트(모두아이·AWS·유튜브 3~5분 대본·쇼츠 훅·업로드 메타) 동시 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\scripts\zzartsnculture_engine.py" launch-kit --out-dir "<출력폴더>" --artwork "<작품명>"

# 3) 외부 CDN 0건 · 독립 전체화면 · 5대 실험실 모듈 정량 하네스 실측 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\scripts\zzartsnculture_engine.py" harness --dir "<출력폴더>"
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\references\`
