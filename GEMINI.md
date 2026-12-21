---
description: "TigerSYSTEM / ZZ-OS 전 워크스페이스 상시 의무 규칙 — 모든 스킬·ZZ-OS·웹앱 생성 시 /zzsota + /zzopensource Clean-Room 이중 방어막 자동 강제"
---

# TigerSYSTEM · ZZ-OS 상시 의무 규칙 (Always-On Mandatory Governance)

> 본 규칙은 `C:\Users\note\tigersystem\` 및 모든 하위 프로젝트(`tiger&d`, `tigeros`, `zzskills` 등)에서 **사용자가 따로 언급하지 않거나 잊어버리더라도 매 대화·매 작업에 무조건 자동 적용**된다.

## 1. [절대 의무] 모든 스킬 · ZZ-OS · 웹앱 제작 시 `/zzsota` + `/zzopensource` 자동 반영
새로운 스킬(`zzskill[NNNN]`), ZZ-OS 모듈(`/zzNN...`), 또는 웹앱/자동화 도구를 설계·구현·등록할 때는 **예외 없이** 아래 5대 기준을 자동 적용한다:
1. **SOTA 동등·초월 품질 (`/zz36sota` · `/zzsota`)**: 상용 최고급 서비스 대비 동등 이상(`≥100% Parity`)의 출력·UX 품질을 유지한다. 단순 도형·SVG 와이어프레임·저품질 플레이스홀더로 때우지 않는다.
2. **Permissive `$0` 오픈소스 우선 (`/zz19opensource` · `/zzopensource`)**: 상업·교육·재배포가 자유로운 허용적 라이선스(`Apache-2.0` · `MIT` · `BSD` · `PSF` · `ISC` · `OFL`)만 핵심 본체에 채택한다. 강제 전파형 Copyleft(`GPL`/`AGPL`) 본체 혼입 금지(필요 시 외부 CLI 프로세스 격리), 비상업(`NC`) 모델 채택 금지, 유료 API 강제 락인 `$0` 유지.
3. **Clean-Room 타사 침해 `0%`**: 타사 상용 제품의 소스코드·독점 모델 가중치·상표·UI 에셋·비공개 프롬프트 복제 `0건`.
4. **SBOM 문서 & 실측 감사 필수**: 신규 스킬/ZZ-OS 폴더마다 반드시 **`APPLIED_TECH_SBOM.md`**를 작성하고, 완료 전 아래 합동 감사 명령을 실측 통과(`PASS`)시킨다:
   ```powershell
   python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "<신규_스킬_폴더>" --with-opensource
   ```
5. **ZZ-OS 4조 1셋트 & `/zzwiki` 동기화**: ZZ-OS 신규 모듈 등록 시 `① /zzNNen · ② /zzen · ③ /zz한글 · ④ /zz한글_적용기법` 4조 1셋트 + `zzos_4set_registry.json` + `/zzosli` + `/zzwiki` 백과사전을 함께 동기화한다.

## 2. [절대 의무] Modal 사용 앱은 `Modal ≡ Hugging Face` 무중단 이중화 필수
- Modal(`/zz32modal`)을 사용하는 모든 앱·엔진은 월 크레딧 소진·장애 시에도 중단 없이 동작하도록 **Hugging Face(`HF_TOKEN`)와 동급 이중화(Dual-Peer)** 구조를 기본 설계한다.
- 공개 웹앱 배포 시 호스트 크레딧 보호를 위해 비인증 GPU URL 직접 노출을 금지하고, 체험 쿼터 가드 + 본인 키(BYO-Key) 무제한 전환 + 복제 도우미를 기본 제공한다.

## 3. [절대 의무] 고선명 3D 썸네일 · 비일본풍 · AWS 100+ 등록 표준
- 콘텐츠 썸네일은 복잡한 UI 캡처 대신 **선명하고 단순한 `1280×720` (16:9) 3D 아이콘형 표준**을 사용하며, 일본풍 시각 요소를 배제한다.
- AWS 포털(`https://www.zzarchive.kr/`) 등록은 **`/zz48awsupload` (`/zzawsupload` · `/zz아마존업로드`)** 표준 엔진을 사용한다.

## 4. [절대 의무] 보안 0건 & 무덮어쓰기
- AWS·Modal·Hugging Face·YouTube 등 모든 비밀키·토큰·인증 파일은 화면·코드·`site/`·GitHub에 단 1바이트도 노출·커밋하지 않는다.
- `prompt/[NNN]`, `result/[NNN]`, `zzcopy/[NNN]` 번호 파일은 절대 덮어쓰지 않고 순차 채번한다.
