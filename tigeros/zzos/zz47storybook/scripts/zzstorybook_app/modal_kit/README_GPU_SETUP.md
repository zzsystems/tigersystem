# `/zzstorybook` SOTA GPU 추론 브리지 우선순위 가이드 (`v2.1`)

`/zzstorybook`은 저품질 도형 그림을 영구 배제하고, 아래 확정된 **2+1 우선순위 정책**으로 `Apache-2.0` 최정상 원화(`FLUX.1-schnell`)를 자동 생성합니다.

## Tier 1 · 최우선 동급 (`Hugging Face` ≡ `Modal L40S`)
- **동급 병행 (`balanced`, 기본값)**: 둘 다 설정 시 페이지별로 **HF와 Modal에 교차 분산**하고, 한쪽이 한도 초과·지연되면 **0초 지연으로 즉시 동급 파트너로 자동 페일오버**합니다.
- **Peer A · 무료 Hugging Face 토큰 (`FLUX.1-schnell` Apache-2.0)**:
  ```powershell
  python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" bridge --hf-token "hf_여기에_토큰"
  ```
- **Peer B · Modal `L40S` (`/zz32modal` · `FLUX.1-schnell` + `FluxImg2Img`)**:
  ```powershell
  modal deploy zzstorybook_modal_worker.py
  python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" bridge --modal-url "https://<your-app>--zzstorybook-gpu.modal.run"
  ```

## Tier 2 · 후순위 백업 (`무료 Google Colab T4`)
- Tier 1 동급(HF & Modal)이 모두 미설정이거나 일시 중단된 경우에만 자동 투입되는 후순위 백업 트랙입니다.
- `zzstorybook_colab_gpu.ipynb`를 Colab(T4 GPU)에서 실행 후 출력된 `https://*.trycloudflare.com` URL을 등록합니다:
  ```powershell
  python "%USERPROFILE%\tigersystem\tigeros\zzos\zz47storybook\scripts\zzstorybook_engine.py" bridge --colab-url "https://xxxx.trycloudflare.com"
  ```

## Tier 3 · 오프라인 아트보드 프리뷰
- GPU 브리지가 전혀 연결되지 않은 오프라인 환경에서는 도형 클립아트 대신 **Character DNA·미술감독 프롬프트·팔레트 아트보드 프리뷰**를 정직하게 표시합니다.
