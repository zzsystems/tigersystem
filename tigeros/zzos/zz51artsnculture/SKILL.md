---
name: zz51artsnculture
description: "THE LAB 모티브 독자 예술·문화유산 5대 실험실(AI 파사드·4면 홀로그램·기가픽셀·사운드·XR) Dual-Display 스튜디오. (/zz51artsnculture · /zz아트앤컬쳐)"
---

# /zz51artsnculture (= /zzartsnculture · /zz아트앤컬쳐) — Tiger Arts & Culture THE LAB 스튜디오 (`v3.0`)

> **공식 4조 1셋트**: `/zz51artsnculture` · `/zzartsnculture` · `/zz아트앤컬쳐` · `/zz아트앤컬쳐_적용기법`  
> **콘셉트**: THE LAB 실험실 패러다임을 100% Clean-Room `$0` 오픈소스로 독자 재탄생시킨 **5대 미래 예술·문화유산 실험실**  
> **연동 게임기**: `/zz20diorama` · `/zz21panorama` · `/zz37craft(d)` · `/zz38craft(v)` · `/zz48awsupload` · `/zz493dmetaverse`  
> **개별 작품 저장**: 작품별 사례(`전주전동성당`, `경복궁`, `콜로세움` 등)는 `tigeros/zzskills` 금고에 카트리지로 무한 축적  
> **자립 실행 엔진**: [scripts/zzartsnculture_engine.py](./scripts/zzartsnculture_engine.py) *(Python 3 stdlib · 외부 CDN 0건 · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 5대 실험실 Dual-Display 웹앱(좌 Direct / 우 Craft + 각 ⛶ 전체화면 + 4면 홀로그램 + AI 파사드 + Web Audio 신스) 빌드
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\scripts\zzartsnculture_engine.py" build --out-dir "<출력폴더>" --title "<실험실 제목>" --artwork "<작품명>"

# 2) 2027 4단계 온라인 출고 키트(모두아이·AWS·유튜브 3~5분 대본·쇼츠 훅·업로드 메타) 동시 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\scripts\zzartsnculture_engine.py" launch-kit --out-dir "<출력폴더>" --artwork "<작품명>"

# 3) 외부 CDN 0건 · 독립 전체화면 · 5대 실험실 모듈 정량 하네스 실측 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture\scripts\zzartsnculture_engine.py" harness --dir "<출력폴더>"
```

## 2. 5대 독자 실험실 & 레퍼런스 (Progressive Disclosure)
- **Lab 01 기가픽셀·색채 DNA** · **Lab 02 AI 미디어 파사드** · **Lab 03 4면 피라미드 홀로그램** · **Lab 04 그림→음악 Web Audio 신스** · **Lab 05 3D/XR 포켓 갤러리**
- 상세 설계·CC0 무료 박물관 API 목록: [references/LAB_ARCHITECTURE.md](./references/LAB_ARCHITECTURE.md)
- Executable StateGraph 명세: [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가 시험지 & Clean-Room SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz51artsnculture" --with-opensource`)
