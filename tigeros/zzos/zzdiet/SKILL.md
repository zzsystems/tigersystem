---
name: zzdiet
description: "대화 전체를 conversation/[NNN]에 100% 원문 저장하고 맞춤 /compact 클립보드 자동복사로 컨텍스트까지 즉시 압축하는 이중 다이어트 엔진. (/zzdiet · /zz다이어트)"
---

# /zzdiet (= /zz다이어트 · 관리번호 #08 `/zz08diet`) — TigerOS v3.0 Double-Diet 표준 명령

> **표준 호출 (번호 없음)**: **`/zzdiet`** *(한글형: `/zz다이어트` · 관리·레퍼런스 원본: `zzos/zz08diet/`)*  
> **이중 다이어트(Double-Diet)**: ① `conversation/[NNN]` 100% 토씨 무손실 3종 백업 + ② 맞춤 **`/compact` 1줄 자동 생성·클립보드 복사** (`Ctrl+V → Enter`로 AI 컨텍스트 토큰 즉시 압축 · Gemini CLI는 `/compress`)  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz08diet\APPLIED_TECH_SBOM.md` (`/zz다이어트_적용기법`)

## 1. 호출 즉시 실행 프로토콜 (필수 3단계)
1. **엔진 실행** (100% 원문 3종 저장 + 맞춤 `/compact` 명령 클립보드 자동 복사):
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz08diet\scripts\zzdiet_engine.py" --dir "<현재_작업폴더>" --keep-steps 5
   ```
2. **`/compact` 즉시 마무리 안내**: 엔진이 생성·복사한 맞춤 `/compact ...` 1줄 명령어를 응답 코드블록으로 제시하여 사용자가 **`Ctrl+V → Enter`**만으로 AI 컨텍스트 창 토큰까지 즉시 압축하도록 안내한다.
3. **100% 복원 보장**: 압축 후에도 `/zz09restore` (`/zzrestore` · `/zz복원`) 또는 `/resume <원본_대화_ID>`로 원문 100% 복원 가능.

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz08diet\SKILL.md`
- 상세 가이드·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz08diet\references\DETAIL_GUIDE.md`
