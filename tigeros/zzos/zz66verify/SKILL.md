---
name: zz66verify
description: "등록된 /zzos 전 모듈을 일일(Daily) 전수 검증해 무료정책 변경·외부API 단절·스크립트 부식(Bit-Rot)을 조기 탐지하고 대체안을 처방하는 엔진. (/zzverify · /zz부식검증)"
---

# /zz66verify (= /zzverify · /zz부식검증) — TigerOS v4.0 Daily Bit-Rot 부식 검증 엔진

> **공식 4조 1셋트**: `/zz66verify` · `/zzverify` *(활성 표준)* · `/zz부식검증` · `/zz부식검증_적용기법`  
> **단독 책임**: 등록된 `/zzos` 전 모듈의 Python 문법·실행 무결성과 외부 무료 정책 변경에 취약한 부식 위험 지점(`edge-tts`, `yt-dlp`, `HuggingFace 무료 API`, 외부 CDN, 무료 GPU 터널)을 매일 점검해 **이미 만든 자산과 앞으로 만들 자산의 무용지물화(Bit-Rot)를 사전 차단**한다.  
> **자립 실행 엔진**: [scripts/zzverify_engine.py](./scripts/zzverify_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 전체 /zzos 모듈 Daily Bit-Rot(부식) 전수 점검
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz66verify\scripts\zzverify_engine.py" daily

# 2) 특정 프로젝트 또는 단일 스킬 폴더의 부식 위험 정밀 점검 + 리포트 저장
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz66verify\scripts\zzverify_engine.py" scan --dir "<대상폴더>" --report "<보고서.md>"

# 3) 엔진 자가 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz66verify\scripts\zzverify_engine.py" verify
```

## 2. 4대 부식(Bit-Rot) 감시 항목
1. **스크립트 문법·로딩 무결성 (`py_compile`)**: 전 `.py` 엔진 문법 오류 `0건` 상시 확인
2. **외부 무료 정책 변동 위험 탐지**: `edge-tts` · `yt-dlp` · `HuggingFace Inference` · `Colab/Modal` · `외부 CDN` 사용 지점 자동 태깅 및 오프라인/Permissive 대체안 자동 처방
3. **모듈 규격 완결성**: `SKILL.md` · `APPLIED_TECH_SBOM.md` 누락 조기 경보
4. **일간 자동화 연동**: `/schedule` 또는 `/zz04uriteam` 아침일과에 연결해 매일 아침 자동 부식 리포트 발행

## 3. 상세 레퍼런스 (Progressive Disclosure)
- 상세 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · 평가 시험지: [evals/evals.json](./evals/evals.json) · SBOM: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
