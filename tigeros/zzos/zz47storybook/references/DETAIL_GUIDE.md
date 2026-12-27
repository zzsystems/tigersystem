# /zz47storybook (=zzstorybook · zz스토리북) — 상세 매뉴얼 & 원본 스펙 (Progressive Disclosure)

# /zz47storybook (= /zzstorybook · /zz스토리북 · /zz스토리북_적용기법) — Clean-Room SOTA 인터랙티브 스토리북 엔진 (`v1.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz47storybook`**
> - **영문형**: **`/zzstorybook`**
> - **한글형**: **`/zz스토리북`**
> - **적용기법·법적근거형**: **`/zz스토리북_적용기법`**
> - **마스터 보관소**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook`
> - **자립 실행 엔진**: `./scripts/zzstorybook_engine.py` *(유료 API `$0.00` · GPU 우선순위: **Tier 1 동급 최우선 [Hugging Face `FLUX.1-schnell` ≡ Modal `L40S`]** → **Tier 2 후순위 [무료 Colab T4]** → **Tier 3 [오프라인 아트보드 프리뷰]**)*

---

## 1. 핵심 역량 (`v1.0` — Clean-Room SOTA `≥100% Parity + α`)
1. **구조화 스토리보드 & Character DNA 시트**: 표지 + 4~24p(기본 10p) 기승전결, 4단계 연령·어휘 레벨(유아/초등/청소년/**교육·강의용 지식 스토리북**), 한/영 이중언어 병기, Kid-Safe 안전 필터.
2. **10대 공식 화풍 프리셋 & 사진/그림 개인화**: 한국 수채·잉크 동화 · 3D 클레이메이션 · 코바늘 뜨개/펠트 · 레트로 픽셀아트 · 그래픽노블/코믹스 · 연필·어반스케치 · 인쇄용 컬러링북 흑백선화 · 한국 민화·전통채색 · 페이퍼컷 디오라마 · 몽환 파스텔. 업로드 사진/아이 그림에서 CIE-Lab/K-means 팔레트 및 참조 엠블럼 자동 추출·반영.
3. **다국어 Read-Aloud 낭독 & 카라오케 싱크**: Tier 1 Modal `CosyVoice 2`/`Kokoro-82M`(Apache-2.0) → Tier 2 로컬 `Piper`(MIT) → Tier 3 오프라인 OS 네이티브 한/영 음성 + 문장 단위 하이라이트 큐 자동 정렬.
4. **대화형 단일 페이지 원자적 수정 (`0% Drift`)**: 특정 1페이지만 텍스트·화풍·자연어 지시로 수정·재생성하며 나머지 전 페이지 해시/이미지/오디오 100% 무훼손 보장.
5. **4종 프로덕션 다중 출판**: ① **오프라인 자립 3D 책넘김 HTML 동화책** ② **300DPI 인쇄용 PDF(`Typst` Apache-2.0 / `ReportLab` BSD)** ③ **인쇄용 컬러링북 선화 PDF(OpenCV XDoG)** ④ **읽어주는 MP4 영상 동화책(외부 `FFmpeg` CLI 격리)**.
6. **3단 `$0` GPU 추론 브리지 & 인터랙티브 웹 스튜디오**: FastAPI 기반 로컬 웹 스튜디오 + Modal(`/zz32modal`) Scale-to-Zero 서버리스 GPU 워커 + 무료 Colab T4 노트북 키트 동봉.

---

## 1-1. [절대 철칙] 2대 불변 법칙 — 중복 0건 & 시나리오·썸네일 사전 승인 게이트
1. **이미지 중복 0% 절대 원칙**: 20~50쪽 장편 스마트북 포함 모든 페이지(표지 + 본문 1~N쪽)에 **단 한 장의 이미지도 2번 이상 반복 배치할 수 없다** (`i % K` 순환 재사용 원천 금지).
2. **시나리오·썸네일 사전 검토 기본 공정 (본문-장면 1:1 일치 의무)**:
   - 최종 스마트북 생성 전 반드시 **전 페이지 시나리오(제목 · 본문 · 장면 연출 지시문)와 썸네일 미리보기 그리드**를 먼저 제시한다.
   - 본문 내용과 아무런 관계가 없는 무관 이미지 출력을 원천 금지하며, 사용자가 각 페이지의 시나리오·썸네일을 확인·수정·승인한 뒤 최종 스마트북을 생성한다.
3. **이중 고유성 감사**: 출판 전 모든 페이지 이미지에 대해 ① **SHA-256 바이너리 해시 중복 0건**, ② **64-bit dHash 지각 해시 해밍 거리 `≥ 6`**을 자동 검증(`verify_zero_duplicate_images`)한다.
4. **도형 삽화 전면 금지 & 실사 우선**: 기하학 도형 기반 Canvas 클립아트를 금지하고, 본문 장면과 1:1 일치하는 실사·AI 원화만 사용한다.

---

## 2. 호출 즉시 실행 프로토콜

```powershell
# 1) 10대 공식 화풍 프리셋 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" list-styles

# 2) 주제·화풍·언어·참조그림으로 10페이지(+표지) 스토리북 E2E 생성 -> result/[NNN]_zzstorybook_<제목>/
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" create `
  --dir "<현재_작업폴더>" `
  --topic "AI는 어떻게 그림을 그리고 말을 배울까?" `
  --style watercolor `
  --audience knowledge_edu `
  --lang bilingual `
  --pages 10 `
  --formats "html,pdf,coloring_pdf,mp4"

# 3) 특정 1페이지만 원자적 수정·재생성 (타 페이지 0% Drift 검증 리포트 출력)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" edit-page `
  --book "<스토리북_폴더>" `
  --page 4 `
  --style minhwa `
  --instruction "밤하늘에 찬란한 오로라 빛줄기를 추가해줘"

# 4) 인터랙티브 웹북 스튜디오 & 3D 책넘김 리더 기동 (http://127.0.0.1:7870)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" serve --dir "<현재_작업폴더>" --port 7870

# 5) SOTA GPU 브리지 우선순위 설정/조회 (Tier 1 동급: HF ≡ Modal -> Tier 2 후순위: Colab T4)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" bridge --hf-token "hf_..." --modal-url "https://...modal.run" --mode balanced

# 6) Modal(/zz32modal) Scale-to-Zero + 무료 Colab T4 GPU 배포 키트 내보내기
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" deploy-modal --dir "<현재_작업폴더>"
```

---

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource 동등·초월 품질 규격
- **적용 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`) — **단독·합동 실행 완전 호환**
- **동등·초월 품질 보증 (`G1 · SOTA ≥ Parity`)**: 저품질 타협 `0%` — 상용·기존 도구 대비 **동등 또는 동등 이상(`≥100%`)의 기술·모델·성능·출력 품질**을 기본 기준선으로 유지한다.
- **비용 `$0`·토큰 최소화 (`G2 · Open-Source First`)**: 유료 API 강제 락인 `0%` — 허용적(Permissive) SOTA 오픈소스와 로컬·결정론 스크립트 오프로드(`85~100%`)를 최우선 적용한다. *(유료 에셋은 기본 `$0` 버전을 훼손하지 않는 선택적 플러그인 슬롯으로만 분리)*
- **불법복제·도용 시비 `0%` (`G3 · Clean-Room 5중 방어`)**:
  1. 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋·비공개 프롬프트 복제 **`0건`**
  2. 공개 표준(`W3C`·`ISO`·`POSIX`·`SPDX`) 및 기능 명세로부터 **100% Clean-Room 독자 설계·구현**
  3. 상업·교육·재배포 허용 **Permissive 라이선스(`MIT`·`Apache-2.0`·`BSD`·`PSF`·`ISC`·`OFL`)** 전용 채택
  4. 강제 전파형 Copyleft(`GPL`/`AGPL`) 핵심 본체 미혼입 *(필요 시 외부 CLI 프로세스 호출로 완전 격리)*
  5. 본 모듈의 [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md) 및 아래 원커맨드 실측 감사로 언제든 법적 무결성 즉시 입증:
     ```powershell
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz47storybook`** (번호형) · **`/zzstorybook`** (영문형) · **`/zz스토리북`** (한글형) · **`/zz스토리북_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz스토리북_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
