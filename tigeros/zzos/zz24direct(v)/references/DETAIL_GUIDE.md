# /zz24direct(v) (= /zzdirect(v) · /zz다이렉트(v)) SOTA 실전 운영 매뉴얼 (v3.1)

## 1. 실전 비디오 생성 (`generate` + `--multi-voice`)
- **단일 성우 / 10인 멀티보이스(`vf08` 계승)**: `[배역명]` 태그(`해설`, `주인공`, `여주인공`, `사령관`, `악역`, `어머니`, `친구`, `소년`, `라이벌녀`, `시스템`)와 `(속마음)` 태그를 자동 파싱한다.
- `(속마음)` / `[독백]` 구간은 자동으로 **`lip_lock_timeline.json`의 `lip_close_lock: true`**로 기록되어 립싱크 시 입술 폐쇄 락이 보장된다.
- 출력물: `direct_v_generated.mp4`(H.264/AAC), `direct_v_audio.wav`(48kHz EBU R128), `direct_v_subtitles.srt/.ass`(화자라벨 0건), `lip_lock_timeline.json`, `VIDEO_MANIFEST.json`.

## 2. 실전 비디오 복제 · 장편 샤딩 (`clone` + `--shard-min`)
- **단편 복제**: 원본 MP4/URL → Whisper 자동 대본(또는 `--script`) + `vf08` 동적 속도매칭(`-25%~+30%`) 한국어 더빙 + `dub` / `shorts916` / `restyle` + `--mask-bottom` 하단 원본자막 ROI 마스킹.
- **장편 4막 샤딩 (`vf09` 계승)**: `--shard-min 30` 지정 시 1~2시간 영상도 30분 막별로 분할 복제한 뒤 FFmpeg `-c copy` 무손실 병합으로 **누적 싱크 오차 `0.00s`**를 유지한다.

## 3. 10인 멀티보이스 단독 (`voice`) & 2026 SOTA GPU 립싱크·보이스클론 키트 (`lipsync-pack`)
- `voice`: 10인 불변 로스터 오디오북 + 30fps `lip_lock_timeline.json` 즉시 생성.
- `lipsync-pack`: 저품질 2D 검은 타원 워핑과 유료 ElevenLabs를 영구 제거하고, 2026 Permissive `$0` SOTA(**`MuseTalk 1.5` MIT + `LivePortrait` MIT + `F5-TTS` MIT / `CosyVoice 2` Apache-2.0**) 3중 실행 키트를 일괄 생성한다:
  1. `modal_sota_video_gpu.py` (`/zz32modal` L4/T4 Scale-to-Zero `$0`)
  2. `hf_peer_client.py` (`GEMINI.md` 제2조 `Modal ≡ Hugging Face` 무중단 이중화)
  3. `sota_colab_musetalk_f5tts.ipynb` (Google Colab 무료 T4 원클릭 노트북)
