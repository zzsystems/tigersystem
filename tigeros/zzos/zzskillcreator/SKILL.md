---
name: zzskillcreator
description: "TigerOS v3.0 스킬 생성·REA 추출·재정비·예산 다이어트·Eval/트리거 검증·Dual-Display 공장. (/zzskillcreator · /zz스킬생성기)"
---

# /zzskillcreator (= /zz스킬생성기 · 관리번호 #50 `/zz50skillcreator`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzskillcreator`** *(한글형: `/zz스킬생성기` · 관리·레퍼런스 원본: `zzos/zz50skillcreator/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\APPLIED_TECH_SBOM.md` (`/zz스킬생성기_적용기법`)

## 1. 호출 즉시 실행 프로토콜
```powershell
# [진단] 보유 zzos/zzskills 전수 예산·품질 100점 성적표 발행
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" audit --out "<보고서.md>"

# [문지기] 신규 스킬 zzos vs zzskills 3문항 리트머스 자동 판정 (경계 수호)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" classify --name "<스킬명>" --desc "<설명>" --target zzos

# [제조] Mode A(REA 사례추출) / Mode B(신규) / Mode C(재정비) 3계층 표준 골격 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" scaffold --tier zzskills --domain zz_video --slug "<slug>" --title "<제목>" --dual-display --out "<대상폴더>"

# [그래프] Executable StateGraph 실행 명세 생성·검증·Mermaid 자동 시각화
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" graph --spec "<graph_spec.json>" --mermaid

# [평가] With-Skill vs Without-Skill 정량 벤치마크 + 브라우저 육안 리뷰어(eval_viewer.html) 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" eval --skill-dir "<스킬폴더>" --out-dir "<평가출력폴더>"

# [트리거] description 길이(<=120자)·Positive/Negative 경계·충돌 진단
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" tune-desc --skill-dir "<스킬폴더>"

# [다이어트] 컨텍스트 예산 탈락 0건용 슬림 skills.json 패키지 + 백업/적용 스크립트 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" diet --out-dir "<패키지폴더>"

# [검증] 3계층 규격·description·스크립트 문법·Dual-Display·Clean-Room 일괄 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" verify --skill-dir "<스킬폴더>"

# [유니버설 출고] 1-Source -> 4대 플랫폼(Antigravity CLI 수강생·ChatGPT·Claude·Gemini/Colab) 자동 배포팩
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\scripts\zzskillcreator_engine.py" export-universal --skill-dir "<스킬폴더>" --out-dir "<배포출력폴더>"
```

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz50skillcreator\references\`
