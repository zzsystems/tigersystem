---
name: zz47storybook
description: "Permissive $0 SOTA 3단계 스토리북 웹앱(모두아이·GPT·Claude·Gemini·/zzhumanprompt) 및 4종 출력(HTML·동적PDF·슬라이드) 출판 엔진. (/zz47storybook · /zz스토리북)"
---

# /zz47storybook (= /zzstorybook · /zz스토리북) — TigerOS v4.0 모듈 (`v4.0`)

> **공식 4조 1셋트**: `/zz47storybook` · `/zzstorybook` · `/zz스토리북` · `/zz스토리북_적용기법`  
> **자립 실행 엔진**: [scripts/zzstorybook_engine.py](./scripts/zzstorybook_engine.py) *(Python 3 stdlib · `$0`)*  
> **3단계 Zero-CDN 오프라인 웹앱**: [scripts/zzstorybook_3step_webapp.html](./scripts/zzstorybook_3step_webapp.html) *(수강생 즉석 다운로드·오프라인 실행)*  
> **라이브 포털**: AWS `#020` (`https://www.zzarchive.kr/apps/020-zzstorybook-studio/`) · Vercel (`https://zzstorybook-studio.vercel.app`)  
> **Dual-Display 표준**: 좌(`Direct` 3단계: 제목+AI선택 → 스토리북 생성 → HTML·동적PDF·HTML슬라이드·Markdown슬라이드 4종 출력) / 우(`Craft` 3D 책넘김 리더·낭독·원자적 편집) + 각 패널 `[ ⛶ 전체화면 ]`

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" list-styles
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" create --dir "<대상폴더>" --topic "<주제>"
# Zero-CDN 3단계 웹앱 즉시 실행 (브라우저 더블클릭)
Start-Process "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_3step_webapp.html"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [절대 철칙 · 2대 불변 법칙] 중복 이미지 0건 & 시나리오·썸네일 사전 승인 게이트
1. **중복 금지 철칙 (1페이지 = 1고유 실사·원화)**: 표지 및 본문 20~50쪽 전 페이지에서 **단 한 장의 이미지도 2번 이상 반복 사용을 절대 금지**한다 (`SHA-256 + dHash` 자동 검증, 도형 삽화 금지).
2. **시나리오·썸네일 사전 승인 기본 공정 (본문-장면 1:1 일치)**: 최종 스마트북을 바로 생성하지 않고, **작성 전 반드시 전 페이지 시나리오(제목·본문·장면 지시문)와 썸네일을 먼저 화면에 보여주고 본문과 무관한 장면이 0건임을 확인·승인**받은 뒤 최종 스마트북을 생성한다.
3. **실음성 MP4 & 낮은 첼로 BGM 기본 원칙**: 모든 동영상은 피아노 대신 **따뜻한 낮은 첼로(`C2~G3`) BGM + `-12 dB` 오토덕킹**을 기본 적용하며, 실제 신경망 한·영 나레이션 음성을 MP4 오디오 트랙에 직접 내장하고 완독 후 최소 `2.0초` 여유를 확보한다.

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` + `/zz58humanprompt` + `/zz56asd-ste100` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook" --with-opensource`)
