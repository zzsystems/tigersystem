---
name: zz52pertcpm
description: "KS A 0005·ISO 5457/7200 A3 공학 도면 양식 PERT-CPM 임계경로 계산·현재단계 표시 엔진. (/zzpertcpm · /zz공정도)"
---

# /zz52pertcpm (= /zzpertcpm · /zz공정도) — TigerOS v3.0 범용 KS/ISO A3 PERT-CPM 공정도 엔진 (`v1.0`)

> **공식 4조 1셋트**: `/zz52pertcpm` · `/zzpertcpm` *(활성 표준)* · `/zz공정도` · `/zz공정도_적용기법`  
> **도면 규격 고정**: **KS A 0005**(좌측 25mm 철심여백) · **ISO 5457**(A3 `420×297mm` · 구역좌표 `1~8 × A~F` · 4면 중심마크) · **ISO 7200**(우하단 표준 표제란) · 6칸 AON 노드 · **`★ 현재 진행 단계`** 지시선  
> **자립 실행 엔진**: [scripts/zzpertcpm_engine.py](./scripts/zzpertcpm_engine.py) *(Python 3 stdlib · W3C SVG 2 · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 어느 프로젝트 폴더에서나 PERT_CPM.json 초기화
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" init --dir "<프로젝트폴더>" --title "<프로젝트명>" --days 30

# 2) KS/ISO A3 공정도 출고 (SVG + 4200x2970 PNG + A3 가로 PDF + 정량 요약 MD)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" render --spec "<PERT_CPM.json>" --out-dir "<출력폴더>"

# 3) 현재 단계·진척률 갱신 및 A3 도면 즉시 재작도
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" update --spec "<PERT_CPM.json>" --id N02 --status ACTIVE --pct 50

# 4) 터미널 즉시 공정·임계경로 상태 조회 (미지정 시 현재 폴더 또는 영구등대 마스터 공정 자동 탐지)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm\scripts\zzpertcpm_engine.py" status
```

## 2. 레퍼런스 & 검증 자산 (Progressive Disclosure)
- KS/ISO A3 제도 규격·JSON 스키마·StateGraph: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지 & SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz52pertcpm" --with-opensource`)
