---
name: zz08diet
description: "대화 전체를 conversation/[NNN]에 100% 원문 저장하고 맞춤 /compact 클립보드 자동복사로 컨텍스트까지 즉시 압축하는 이중 다이어트 엔진. (/zz08diet · /zz다이어트)"
---

# /zz08diet (= /zzdiet · /zz다이어트) — TigerOS v3.0 Double-Diet 엔진 (`v3.0`)

> **공식 4조 1셋트**: `/zz08diet` · `/zzdiet` · `/zz다이어트` · `/zz다이어트_적용기법`  
> **이중 다이어트(Double-Diet)**: ① `conversation/[NNN]` **100% 토씨 무손실 원문 3종 저장** + ② 맞춤 **`/compact` 1줄 명령 자동 생성·클립보드 복사** (`Ctrl+V → Enter`로 AI 컨텍스트 토큰 즉시 압축)  
> **자립 실행 엔진**: [scripts/zzdiet_engine.py](./scripts/zzdiet_engine.py) *(Python 3 stdlib · `$0`)*

## 1. 호출 즉시 실행 프로토콜 (필수 3단계)
1. **1단계 · 무손실 백업 & `/compact` 생성 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz08diet\scripts\zzdiet_engine.py" --dir "<현재_작업폴더>" --keep-steps 5
   ```
   *(필요 시 `--compact-focus "<유지할 핵심 목표>"` 지정, 클립보드 복사 생략은 `--no-copy`)*
2. **2단계 · `/compact` 컨텍스트 압축 즉시 연계 (AI 필수 응답 규격)**:
   - 저장 완료 파일 3종(`FULL.md` · `FULL.html` · `HANDOFF.md`)과 무손실 검증 결과, 최근 N단계 리듬 요약을 간결히 보고한다.
   - `/compact`는 사용자 전용 CLI 슬래시 명령이므로, 엔진이 **클립보드에 자동 복사한 맞춤 `/compact ...` 1줄 명령어**를 응답 최상단 코드블록으로 제시하고 **`Ctrl+V → Enter` 한 번으로 컨텍스트 압축 완료**를 안내한다. *(Gemini CLI는 `/compress` 동시 안내)*
3. **3단계 · 복원 & 한글 방어**:
   - 압축·경량화 이후에도 언제든 `/zz09restore` (`/zzrestore` · `/zz복원`) 또는 `/resume <원본_대화_ID>`로 100% 원문 복원 가능함을 안내한다. (`/zz17wthangeul` 한글 뭉침 방어 자동 적용)

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz08diet" --with-opensource`)
