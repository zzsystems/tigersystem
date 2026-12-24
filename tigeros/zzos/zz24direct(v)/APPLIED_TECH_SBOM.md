# /zz다이렉트(v)_적용기법 — 2026 SOTA 실측 적용기법 · 오픈소스 SBOM & Clean-Room 법적 근거 (`v3.1`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> 1. **번호형 (원본 본체)**: **`/zz24direct(v)`**
> 2. **영문형**: **`/zzdirect(v)`**
> 3. **한글형**: **`/zz다이렉트(v)`**
> 4. **적용기법·법적근거형**: **`/zz다이렉트(v)_적용기법`**
>
> **Zero-Vaporware & SOTA 보증**: 본 문서는 `scripts/`와 `templates/`에 **실제로 코드가 구현되고 E2E 실측 테스트를 통과한 2026 Permissive `$0` SOTA 기법만** 등재한다.

---

## 1. 실제 구현·검증 완료 `$0` SOTA 오픈소스 명세서 (SBOM)

| 적용 오픈소스 / 표준 기술 | 공식 라이선스 | 실제 구현 위치 및 검증 역할 |
| :--- | :---: | :--- |
| `FFmpeg CLI` *(외부 프로세스 격리 호출)* | **LGPL/GPL CLI 격리** | H.264(`libx264`, `yuv420p`, CRF 18), AAC 192k, EBU R128(`loudnorm=-16 LUFS`), 오토더킹, `vf09` 장편 막별 샤딩 무손실 병합(`0.00s` 드리프트) |
| `edge-tts` + **`vf08` 10인 멀티보이스 로스터** | **LGPL/MIT** | [zzdirect_v_voice.py](./scripts/zzdirect_v_voice.py) — 10인 불변 한국어 배역(`InJoon`·`HyunsuMultilingual`·`SunHi`) + 글자밀도 동적 속도매칭(`-25%~+30%`) + `(속마음)` Lip-Close Lock |
| `OpenAI Whisper` *(로컬 STT)* | **MIT** | 원본 영상 오디오에서 타임코드 자막 자동 추출 (`clone` 단편/장편 복제 핵심) |
| `Pillow (PIL) · OpenCV (cv2) · NumPy` | **HPND / Apache-2.0 / BSD-3** | Ken Burns 팬/줌, `shorts916` 스마트 크롭, 하단 원본자막 ROI 마스킹, 0-Tofu 한글(`Malgun Gothic`) 렌더링, 인물 얼굴 ROI 사전 검증 |
| `MuseTalk 1.5 · LivePortrait · F5-TTS / CosyVoice 2` *(GPU 브리지)* | **MIT / Apache-2.0** | [zzdirect_v_lipsync_sota.py](./scripts/zzdirect_v_lipsync_sota.py) — ASCII 안전 번들 + **`Modal L4/T4(/zz32modal)` ≡ `Hugging Face Dual-Peer` + `Colab 무료 T4 .ipynb`** 3중 SOTA 립싱크·제로샷 보이스클론 키트 |
| `yt-dlp CLI` *(선택 URL 입력)* | **Unlicense** | `clone --source "https://..."` URL 입력 시 로컬 MP4 다운로드 |
| `Python 3 stdlib · W3C HTML5/CSS3/ES2024` | **PSF / W3C Standard** | 외부 CDN 0건 Dual-Display 로컬 웹 스튜디오([direct_v_studio.html](./templates/direct_v_studio.html)) 및 결정론 정량 QA 하네스 |

---

## 2. SOTA 기준으로 영구 제거한 구식·저품질·유료 기능 내역
- ❌ **제거**: 입 영역에 검은 타원(`cv2.ellipse`)을 그리던 구 `vf51` 로컬 2D 입모핑 *(SOTA `MuseTalk 1.5 + LivePortrait` GPU 키트로 완전 대체)*
- ❌ **제거**: 구세대 2023 `SadTalker` 단일 의존 노트북 및 유료 `ElevenLabs` API 보이스클론 스크립트 *(`$0` MIT `F5-TTS` / Apache-2.0 `CosyVoice 2`로 완전 대체)*
- ❌ **제거**: 구 `direct_v_studio_master.html`의 JS 문법 오류, Google Fonts 외부 CDN, 장난감 Canvas 도형 목업 및 타사명 잔존 별칭

---

## 3. /zzsota & /zzopensource Clean-Room 5중 법적 방어막 · `Modal ≡ HF` 이중화
1. **타사 복제 `0%`**: 타사 소스·독점 모델·상표·UI 에셋·비공개 프롬프트 복제 `0건`.
2. **Permissive & CLI 격리**: `MIT` · `Apache-2.0` · `BSD-3` · `HPND` · `PSF` · `Unlicense` · `W3C` 중심, FFmpeg 외부 CLI 완전 격리.
3. **`Modal ≡ Hugging Face` 무중단 이중화 (`GEMINI.md` 제2조)**: Modal 크레딧 소진 시 `hf_peer_client.py`(`HF_TOKEN` 환경변수 BYO-Key) 및 Colab 무료 T4로 무중단 전환.
4. **상시 실측 감사**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)" --with-opensource
   ```
