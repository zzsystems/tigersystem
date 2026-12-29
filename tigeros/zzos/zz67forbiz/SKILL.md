---
name: zz67forbiz
description: "상업용·공공조달 납품용 SLA·약관(ToS)·Enterprise DPA(데이터 학습제외)·Workspace 보안통제·라이선스 최고등급 감사 엔진. (/zzforbiz · /zz포비즈)"
---

# /zz67forbiz (= /zzforbiz · /zz포비즈) — TigerOS v4.0 공공조달·기업납품 최고보안 감사 엔진

> **공식 4조 1셋트**: `/zz67forbiz` · `/zzforbiz` *(활성 표준)* · `/zz포비즈` · `/zz포비즈_적용기법`  
> **단독 책임**: `/zzsota` · `/zzopensource` · `/zzhumanprompt` 산출물을 **기업 상업화·정부 공공조달에 그대로 납품할 수 있는 최고 보안·법무 등급**으로 끌어올리기 위해 **SLA·약관(ToS)·Enterprise DPA(데이터 학습 제외 계약)·Workspace 보안통제·PII/비밀키·라이선스**를 6대 게이트(100점)로 엄격 검증한다.  
> **자립 실행 엔진**: [scripts/zzforbiz_engine.py](./scripts/zzforbiz_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 대상 프로젝트 공공조달·상업납품 최고보안 등급 6대 게이트 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz67forbiz\scripts\zzforbiz_engine.py" audit --dir "<대상폴더>"

# 2) 공공조달·기업 제출용 SLA·ToS·DPA·보안통제 감사 인증서(.md) 발행
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz67forbiz\scripts\zzforbiz_engine.py" cert --dir "<대상폴더>" --out "<인증서.md>"

# 3) 엔진 자가 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz67forbiz\scripts\zzforbiz_engine.py" verify
```

## 2. 6대 비즈니스·공공조달 보안 게이트 (`BIZ-01 ~ BIZ-06`)
1. **`BIZ-01` 상업용 라이선스 무결성**: Permissive(`MIT`/`Apache-2.0`/`BSD`/`PSF`) 전용 · `GPL`/`AGPL`/`CC-BY-NC` 본체 혼입 `0건`
2. **`BIZ-02` 공공조달 SLA·약관(ToS) 준수**: 비공식 무료 엔드포인트(`edge-tts`, 무단 스크래핑, 임시 무료 터널)의 Production 혼입 차단 및 공식 대체안 명시
3. **`BIZ-03` Enterprise DPA & 기밀·PII 보호**: 데이터 학습 제외 계약 체크리스트 + 하드코딩 API키·주민번호 등 민감정보 노출 `0건`
4. **`BIZ-04` Workspace 보안통제 & 폐쇄망 대응**: Zero-CDN 자립 동작 + 로컬 추론(`/zzllm`) 또는 Enterprise Workspace 통제 대응
5. **`BIZ-05` 감사 추적성(Auditability)**: `SOW` · `DoD` · `SBOM` 증적 파일 구비
6. **`BIZ-06` 비용·정책 투명성**: 정부시책(‘모두의 AI’) 범위 및 부득이한 유료 API 단가·대체안 투명 고지

## 3. 상세 레퍼런스 (Progressive Disclosure)
- 상세 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · 평가 시험지: [evals/evals.json](./evals/evals.json) · SBOM: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
