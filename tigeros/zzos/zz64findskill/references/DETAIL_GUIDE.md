# ZZ-OS [64] `/zz64findskill` (`/zzfindskill` · `/zz스킬검색` · `/zz스킬찾기`) 상세 매뉴얼

## 1. 검색 대상 3대 표준 저장소 (중복 제거 정본 스캔 · 비공개 영역 완전 격리)
1. **`zzos`**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz[0-9][0-9]*` (4조1셋트 중복 제외, 정본 `#01~#64+`만 스캔)
2. **`zzskills`**: `%USERPROFILE%\tigersystem\tigeros\zzskills\zzskill[NNNN]*` (영구 금고 카트리지 전수)
3. **`builtin`**: `%USERPROFILE%\.gemini\antigravity-cli\builtin\skills\*` + `config\skills\*`
- **보안 격리 철칙**: 비공개 저장소(`zzos-special`)는 인덱싱·검색·통계에서 **원천 차단(0건 노출)**하며 `verify` 명령에서 누출 0건을 자동 검증한다.

## 2. 한국어 자연어 의도 매칭 구조
- 조사(`은/는/이/가/을/를/에/로/고/서/게`) 자동 제거 + 도메인 유의어 테이블 확장
- 예: `"공문서"` ➔ `공공`, `hwpx`, `gonggong`, `한글`, `보고서`, `craft(t)` 자동 확장
- 예: `"화면 안 넘치고 글씨 크게"` ➔ `fitview`, `시인성`, `화면맞춤`, `글자체`, `글씨크기`, `스크롤`, `여백` 자동 확장 ➔ `#63 /zzfitview` 1순위 즉시 추천
