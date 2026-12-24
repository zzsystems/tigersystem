---
name: zz32modal
description: "Modal 클라우드 GPU(T4/L4/A10G/A100) 서버리스 오프로드 및 HF 이중화($0 발열·제로토큰). (/zz32modal · /zz모달)"
---

# /zz32modal (= /zzmodal · /zz모달) — TigerOS v3.0 모듈 (`v3.0`)

> **공식 4조 1셋트**: `/zz32modal` · `/zzmodal` · `/zz모달` · `/zz모달_적용기법`  
> **자립 실행 엔진**: [scripts/zzmodal_engine.py](./scripts/zzmodal_engine.py) *(Python 3 stdlib · `$0`)*
> **Dual-Display 표준**: 상단 공통 입력 ➔ 하단 좌(`Direct`) / 우(`Craft`) + 각 패널 `[ ⛶ 전체화면 ]` · 3단계 출고(모두아이·AWS·유튜브)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" status
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" catalog
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" scaffold --template flux --dir "<현재_작업폴더>"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal" --with-opensource`)
