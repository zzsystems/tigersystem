# /zz스마트북_적용기법 — 오픈소스 법적 근거 & Clean-Room SBOM (`v1.0`)

> **공식 4조 1셋트**: `/zz59smartbook` · `/zzsmartbook` · `/zz스마트북` · `/zz스마트북_적용기법`  
> **이중 방어막 준수**: `/zz36sota` (`/zzsota`) + `/zz19opensource` (`/zzopensource`) 100% Clean-Room Permissive `$0`  
> **원칙**: Permissive `$0` SOTA 오픈소스 최우선 · 유료 API 락인 `0%` · 타사 불법복제 `0%` · 사례 데이터 혼입 `0%`

## 1. 채택 오픈소스 & 공개 표준 명세서 (SBOM)

| 계층 | 적용 기술 / 오픈소스 | 라이선스 | 역할 및 Clean-Room 근거 |
| :--- | :--- | :---: | :--- |
| **브라우저 UI & 3D 리더** | `HTML5 / CSS3 / ES2024` · `Canvas 2D` · `Web Speech API` | **W3C Open Spec** | 외부 CDN 0건 · 구글형 미니멀 3단계 UI · 3D 양장북 · 수강생 오프라인 실행 |
| **33배 초고속 MP4 엔진** | `W3C WebCodecs API` (`VideoEncoder` H.264 · `AudioEncoder` AAC) · **`mp4-muxer@5.2.2`** | **W3C / MIT** | 비실시간 오프라인 H.264+AAC MP4 인코딩 및 `fastStart` 무손실 컨테이너 조립(인라인 내장) |
| **낮은 첼로 BGM & 믹싱** | `W3C Web Audio API` (`OfflineAudioContext` · `BiquadFilterNode` · Float32 DSP) | **W3C Open Spec** | 32초 심리스 낮은 첼로(`C2~G3`, 340Hz LP) 합성 · `-12 dB` 오토 덕킹 · 소프트 클립 리미터 |
| **무료 리서치 & 고유 실사** | `MediaWiki Action API` (Wikipedia · Wikimedia Commons CORS `origin=*`) | **CC BY-SA / Public API** | `$0` 라이브 한·영 리서치 및 중복 0건 고유 실사 이미지 병렬 수집 |
| **동적 PDF & 슬라이드** | Clean-Room `PDF 1.4` (`ISO 32000-1`) · `Marp` 호환 Markdown · HTML5 16:9 Slide | **MIT / ISO / W3C** | 클릭 이동 링크·북마크 내장 동적 PDF 및 2종 슬라이드 즉시 컴파일 |
| **CLI 엔진** | `Python 3 표준 라이브러리` (`argparse`·`hashlib`·`json`·`pathlib`·`shutil`) | **PSF License** | 16대 기법 조회 · 범용 프로젝트 스캐폴딩 · SHA-256 이미지 중복 감사 · 자가 검증 |
| **음성·영상 격리 워커** | `edge-tts` (`LGPL-3.0` 서버리스 HTTP 격리) · `FFmpeg` (외부 CLI 프로세스 격리) | **HTTP/CLI 완전 격리** | 본체 코드 Copyleft 혼입 `0%` · Vercel `/api/tts` 및 로컬 배치 렌더러 분리 운영 |

## 2. Clean-Room 5중 방어 감사 명령
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook" --with-opensource
```
