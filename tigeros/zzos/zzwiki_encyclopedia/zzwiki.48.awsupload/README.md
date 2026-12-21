# 📖 `/zzwiki.48.awsupload` — ZZ-OS `[48]` `/zz48awsupload` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.47.storybook`](../zzwiki.47.storybook/README.md) &nbsp;|&nbsp; ▶ 다음 없음  
> [원본 SKILL.md](../../zz48awsupload/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz48awsupload/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.48.awsupload`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`1건`**
- **소속 카테고리**: 5) 살아있는 백과사전 · 차세대 확장 (`46 ~`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [48] 공식 AWS S3·CloudFront 글로벌 100+ 확장 콘텐츠 자동 등록·고선명 3D 썸네일 표준·원클릭 배포 엔진(/zz48awsupload · /zzawsupload · /zz아마존업로드 · /zz아마존업로드_적용기법). 신규 웹앱·AI 도구·영상·전자출판(#001~#100+)을 자동 3자리 채번(--auto-id), 1280x720(16:9) 고선명 3D 클릭유발 썸네일 표준화, 우상단 zzarchive.kr/tigerstudio 시그니처·한/영/중 3개국어 배선, catalog.json·sitemap.xml 공개/비공개 제어, AWS S3(ap-southeast-2) + CloudFront 글로벌 무효화까지 1줄로 완결한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz48awsupload`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzawsupload`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz아마존업로드`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz아마존업로드_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzawsupload <원하는 작업 내용>` 또는 `/zz아마존업로드 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzawsupload + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz48awsupload" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz48awsupload`**
> - **영문형**: **`/zzawsupload`**
> - **한글형**: **`/zz아마존업로드`**
> - **적용기법·법적근거형**: **`/zz아마존업로드_적용기법`**
> - **마스터 보관소**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz48awsupload`
> - **기준 AWS 인프라**: `https://www.zzarchive.kr/` (`S3 ap-southeast-2` + `CloudFront E2OZADMDL2SIMW` · Always-Free `$0` 글로벌 CDN)
> - **자립 실행 엔진**: `./scripts/zzawsupload_engine.py` *(연동: `rnd18_zzarchive.kr/scripts/register_zzarchive_app.py` · `zzskill[0031]`)*

---

## 1. 핵심 역량 (`v1.0` — 10 · 20 · 100+ 무제한 확장 AWS 발행)
1. **자동 3자리 채번 (`#001 ~ #999`)**: `--auto-id`로 `site/catalog.json` 기준 다음 순번(`005`, `006`, ..., `020`, ..., `100`) 자동 부여.
2. **클릭유발 고선명 16:9 3D 썸네일 표준**: 복잡한 UI 캡처 배제 · 중앙 3D 라운드 스퀘어클 아이콘 + 단일 상징 오브젝트 + `1280×720` PNG 자동 리사이징 (`비일본풍`, 작은 텍스트 0건).
3. **100+ 확장형 포털 자동 연동**: `catalog.json` 1건 추가만으로 `www.zzarchive.kr` 메인 포털의 페이지네이션(`12/24/48/전체`), 20개 단위 범위 점프(`#001~020` … `#081~100`), 정렬, `⚡ 100-그리드` 컴팩트 뷰, 24시간 `zzbot` 자동 추천까지 무수정 자동 반영.
4. **공개 / 비공개(`public` · `private`) 이중 배포**:
   - `public`: `www.zzarchive.kr` 메인 카드 노출 + `sitemap.xml` 검색엔진 등재
   - `private`: 메인 비노출 · 수강생/VIP 직통 URL(`https://www.zzarchive.kr/apps/NNN-slug/`) 전용 배포
5. **보안·무손실 불변 가드**: 우상단 `zzarchive.kr/tigerstudio` 배지 + 한/영/중 3개국어(`zz-dict-NNN.js`) 안전 삽입(`rfind("</body>")`), AWS 키·비밀정보 `site/`·GitHub 노출 0건.

---

## 2. 호출 즉시 실행 프로토콜

```powershell
# 1) 현재 AWS 포털 등록 현황 & 다음 자동 채번 확인
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py" status

# 2) 신규 콘텐츠(#005 ~ #100+) 1줄 자동 채번·등록·AWS 실서버 배포
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py" upload `
  --auto-id `
  --slug "my-new-app" `
  --src "C:\경로\빌드폴더_또는_index.html" `
  --thumb "C:\경로\고선명_16x9_썸네일.png" `
  --category webapp `
  --title-ko "신규 웹앱 제목" `
  --title-en "New Web App Title" `
  --title-zh "新网页应用标题" `
  --sub-ko "한 줄 핵심 소개" `
  --visibility public `
  --deploy

# 3) 업로드 전 안전 사전 점검 (--dry-run: 파일/AWS 미변경, 채번·JSON 미리보기만)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py" upload `
  --auto-id --slug "test-app" --src ".\index.html" --title-ko "테스트" --sub-ko "점검" --dry-run
```

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 계층 | 오픈소스 / 표준 | 라이선스 | 역할 및 상업·교육 안전성 |
|---|---|---|---|
| 자동 배포 SDK | `boto3` · `botocore` (AWS SDK for Python) | **Apache-2.0** | Private S3(`ap-southeast-2`) 업로드 + CloudFront OAC 무효화 자동화 |
| 썸네일 표준화 | `Pillow` (PIL Fork) | **HPND / MIT-CMU** | `1280×720` (16:9) Lanczos 고선명 썸네일 자동 리사이징·최적화 |
| 실행 오케스트레이터 | Python 3 Standard Library (`pathlib`, `json`, `argparse`, `mimetypes`) | **PSF-2.0** | 100+ 카탈로그 채번·배지 삽입·`sitemap.xml` 무손실 갱신 |
| 100+ 확장 포털 UI | Vanilla HTML5 / CSS3 Grid / ES2022 (`index.html` + `catalog.json`) | **W3C / MIT** | 외부 CDN·유료 CMS 0건, 100+ 페이지네이션·범위 점프·100-그리드·3개국어 `zzbot` |
| 실측 품질 검증 | `Playwright` (Chromium/Edge 자동화) | **Apache-2.0** | 배포 후 HTTP 200 · 100건 부하 · 데스크톱/모바일 0px 오버플로 실측 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz아마존업로드_적용기법` (APPLIED_TECH_SBOM.md)](../../zz48awsupload/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
### `CASE-48-001` — AWS zzarchive.kr #004 /zzstorybook 등록 · 4종 3D 썸네일 통일 · 100+ 확장 포털 (2026-12-21)
- **적용 상황·방법**: zzarchive.kr 포털을 10~100+ 무제한 확장 아키텍처(페이지네이션·20개 범위 점프·100-그리드·동적 zzbot)로 업그레이드하고 #001~#004 전 4종을 16:9 3D 클릭유발 썸네일로 통일 후 1줄 자동등록기(register_zzarchive_app.py)로 AWS 배포
- **실측 결과**: DoD 6/6 PASS (HTTP 200 전량 통과, 100건 부하 스트레스 0오류·0px 오버플로, 자동 채번 #005 검증 완료)
- **핵심 교훈(고도화 포인트)**: 복잡한 UI 캡처 대신 16:9 3D 스퀘어클 아이콘 통일 + catalog.json 기반 100+ 확장 포털이 클릭률과 유지보수성을 극대화함
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-21 | ZZ-OS [48] `/zz48awsupload` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 48 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-48-001"
> ```
