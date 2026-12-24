# /zzagy 따라하기 41 — 6대 플랫폼 원스톱 배포 가이드
**(모두아이 · AWS · 허깅페이스 · 깃허브 · 버셀 · 유튜브)**

모든 파일이 `C:\Users\note\tigersystem\tiger&d\zzagy\upload\zzagy_lab_webapp\` 안에 출고 준비 완료되었습니다!

---

## 1. 모두아이 (실험실 앱 등록)
- **업로드 파일**: `zzagy_lab_modooai_bundle.zip` (단일 HTML + 1280×720 썸네일 + README 포함)
- **대표 이미지**: `thumb_1280x720.png`
- **한 줄 소개**: 최신 AI 유튜브 41종을 8대 기능별로 정리해 유료 결제·설치 없이 무료 구글 AI(Gemini·NotebookLM·Google Labs)로 즉시 따라하는 실시간 실습 코치 앱

## 2. AWS S3 / CloudFront (`https://www.zzarchive.kr` 공식 #010 앱)
- **원클릭 배포 명령** (`/zzawsupload`):
```powershell
python "C:\Users\note\tigersystem\tigeros\zzos\zz48awsupload\scripts\zzawsupload_engine.py" upload --source "C:\Users\note\tigersystem\tiger&d\zzagy\upload\zzagy_lab_webapp" --slug "zzagy-lab" --title "zzagy 따라하기 41" --desc "최신 AI 유튜브 41종 No-Antigravity $0 무료 따라하기 실습 앱"
```
- **수강생 100명 접속 주소**: `https://www.zzarchive.kr/apps/010-zzagy-lab/`

## 3. 허깅페이스 스페이스 (Hugging Face Static Space)
- **준비 폴더**: `hf_space/` (`README.md` YAML 메타데이터 + `index.html` + `thumb_1280x720.png`)
- **배포 방법**:
  1. Hugging Face ➔ **New Space** ➔ Space SDK: **Static (Blank)** ➔ License: **MIT**
  2. `hf_space/` 안의 3개 파일을 업로드(또는 `git push`)하면 즉시 무료 호스팅 완료!

## 4. 깃허브 (GitHub Repository + GitHub Pages)
- **준비 폴더**: `github_pages/` (`index.html` + `.nojekyll` + `thumb_1280x720.png`)
- **배포 방법**:
  1. 새 Public 저장소(`zzagy-follow-along-41`) 생성 후 `github_pages/` 파일 푸시
  2. 저장소 **Settings ➔ Pages ➔ Branch: main / root ➔ Save** ➔ `https://<계정>.github.io/zzagy-follow-along-41/` 즉시 공개!

## 5. 버셀 (Vercel 초고속 글로벌 CDN)
- **준비 파일**: `vercel.json` + `index.html`
- **배포 명령** (폴더에서 1줄 실행):
```powershell
cd "C:\Users\note\tigersystem\tiger&d\zzagy\upload\zzagy_lab_webapp"
npx vercel --prod
```
- 또는 GitHub 저장소를 Vercel 대시보드에서 **Import** 하면 코드 수정 시 자동 재배포!

## 6. 유튜브 (`/zz zzARCHIVE` 공식 채널)
- **준비 파일**: `thumb_1280x720.png` (썸네일) + `youtube_channel_kit.md` (제목 3안·8대 카테고리 설명란·고정 댓글·해시태그)
- **운영 팁**: 시연 화면 녹화 영상 업로드 후 고정 댓글에 위 AWS `zzarchive.kr` 앱 URL을 걸어두면 시청자가 영상 보며 바로 따라하기 실습 진입!
