# zzsmartbook — AI 실사 스마트북 스튜디오 (`v6.2.2` · MIT License)

> **유료 API `$0` · 외부 CDN `0건` · 브라우저 단독 완주**  
> 주제 하나만 입력하면 20~50쪽 실사 스마트북, 33배 초고속 한·영 실음성 + 낮은 첼로 BGM 동영상(`.mp4`), 클릭 이동 동적 PDF, HTML/Markdown 슬라이드까지 한 번에 완성하는 오픈소스 웹앱입니다.

![zzsmartbook thumbnail](./thumb_zzsmartbook_1280x720.png)

## 바로 체험 & 수강생 오프라인 다운로드
- **Vercel 라이브 스튜디오**: https://zzstorybook-studio.vercel.app
- **AWS 영구 포털 (`#020`)**: https://www.zzarchive.kr/apps/020-zzstorybook-studio/
- **수강생 오프라인 HTML 1클릭 다운로드**: https://www.zzarchive.kr/apps/020-zzstorybook-studio/zzsmartbook-student-offline-webapp.html
- **무료 신경망 TTS API**: `https://zzstorybook-studio.vercel.app/api/tts`

## 핵심 기능 (`v6.2.2`)
1. **구글 시작페이지형 미니멀 3단계 UI**: `1. 아이디어·AI 선택(모두아이 이음·a.ll·톡톡박사·ChatGPT·Claude·Gemini)` → `2. 시나리오·실사 썸네일 사전 승인` → `3. 3D 양장북 리더 & 출판`
2. **중복 이미지 0건 & 사전 승인 게이트**: 20~50쪽 전 페이지 1:1 고유 실사(도형 금지), `유지/교체` 체크박스 예약 및 50쪽 끝까지 페이지네이션 기반 100% 실제 교체 반영
3. **Zero-Antigravity 브라우저 단독 두뇌**: `$0` 라이브 한·영 위키백과 리서치(동음이의 노이즈·중첩 한자괄호 정제) + 선택적 직결 LLM(HF Router / Gemini Free / 로컬 Ollama)
4. **33배 초고속 WebCodecs MP4 엔진**: 1:1 실시간 대기 없이 `VideoEncoder`(H.264 Main 1280×720) + `AudioEncoder`(AAC 44.1kHz Stereo) + MIT `mp4-muxer@5.2.2` 인라인 + 16병렬 `/api/tts`로 12분 30초 영상을 약 22초 만에 생성
5. **따뜻한 낮은 첼로 BGM 영구 표준**: 피아노 BGM 금지 · `C2~G3` 낮은 첼로(`lowpass 340Hz`, `185Hz` 바디 공명) + 나레이션 `-12 dB` 오토 덕킹 + 완독 후 `2.0초+` 여운
6. **5종 출판 & 오프라인 앱 추출**: 단독 HTML · 클릭 이동 동적 PDF 1.4 · 16:9 HTML 슬라이드 · Marp 마크다운 슬라이드 · 초고속 MP4

## 포함된 파일
- `index.html` — 프로덕션 풀버전 웹앱 (`v6.2.2`)
- `zzsmartbook-student-offline-webapp.html` — 수강생 즉석 오프라인 실행판
- `zzsmartbook-universal-casefree.html` — 사례 0% 경량 순수 범용 엔진 (`298 KB`)
- `api/tts.py` & `requirements.txt` — Vercel `$0` 한·영 신경망 TTS 서버리스 함수 (`edge-tts` + Google TTS 폴백)
- `thumb_zzsmartbook_1280x720.png` — 1280×720 대표 썸네일

## License
Permissive Open-Source Clean-Room (`MIT` · `W3C Open Spec` · `PSF`).
