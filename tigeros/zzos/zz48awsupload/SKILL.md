---
name: zz48awsupload
description: "ZZ-OS [48] 공식 AWS S3·CloudFront 글로벌 100+ 확장 콘텐츠 자동 등록·고선명 3D 썸네일 표준·원클릭 배포 엔진(/zz48awsupload · /zzawsupload · /zz아마존업로드 · /zz아마존업로드_적용기법). 신규 웹앱·AI 도구·영상·전자출판(#001~#100+)을 자동 3자리 채번(--auto-id), 1280x720(16:9) 고선명 3D 클릭유발 썸네일 표준화, 우상단 zzarchive.kr/tigerstudio 시그니처·한/영/중 3개국어 배선, catalog.json·sitemap.xml 공개/비공개 제어, AWS S3(ap-southeast-2) + CloudFront 글로벌 무효화까지 1줄로 완결한다. [4조1셋트: /zz48awsupload · /zzawsupload · /zz아마존업로드 · /zz아마존업로드_적용기법]"
---

# /zz48awsupload (= /zzawsupload · /zz아마존업로드 · /zz아마존업로드_적용기법) — AWS `zzarchive.kr` 100+ 확장 원클릭 업로드·포털 등록 엔진 (`v1.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz48awsupload`**
> - **영문형**: **`/zzawsupload`**
> - **한글형**: **`/zz아마존업로드`**
> - **적용기법·법적근거형**: **`/zz아마존업로드_적용기법`**
> - **마스터 보관소**: `C:\Users\note\tigersystem\tigeros\zzos\zz48awsupload`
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
python "C:\Users\note\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py" status

# 2) 신규 콘텐츠(#005 ~ #100+) 1줄 자동 채번·등록·AWS 실서버 배포
python "C:\Users\note\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py" upload `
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
python "C:\Users\note\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py" upload `
  --auto-id --slug "test-app" --src ".\index.html" --title-ko "테스트" --sub-ko "점검" --dry-run
```

---

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource 동등·초월 품질 규격
- **적용 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`)
- **Permissive `$0` 표준**: Python (`PSF`), `boto3`/`botocore` (`Apache-2.0`), `Pillow` (`HPND/MIT`), Vanilla HTML5/CSS3/JS (`W3C/MIT`) — 유료 CMS/SaaS 락인 `0%`, 타사 침해 `0%`.
- **법적 무결성 감사**:
  ```powershell
  python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "C:\Users\note\tigersystem\tigeros\zzos\zz48awsupload" --with-opensource
  ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz48awsupload`** (번호형) · **`/zzawsupload`** (영문형) · **`/zz아마존업로드`** (한글형) · **`/zz아마존업로드_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz아마존업로드_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 Clean-Room 0% 침해·보안 격리 근거를 즉시 보고한다.
