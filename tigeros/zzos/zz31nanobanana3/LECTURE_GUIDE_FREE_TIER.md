# 🎓 `/zz나노바나나3 v2.0` 무료 요금제 수강생 60분 강의 교안

> **대상**: 유료 API 카드 등록 없음 · 무료 Google/HuggingFace 계정만 가진 일반 수강생 (저사양 Windows 노트북 기준)  
> **비용**: **`$0.00` (완전 무료 오픈소스 · Antigravity 쿼터 소모 0%)**

---

## 1. 수강생 10초 사전 설치 (강의장 PowerShell 1줄)
```powershell
irm https://raw.githubusercontent.com/zzsystems/tigersystem/main/install.ps1 | iex
```
설치 완료 후 로컬 스튜디오 실행:
```powershell
python "$env:USERPROFILE\tigersystem\tigeros\zzos\zz31nanobanana3\scripts\zznanobanana3_engine.py" serve --dir .
```
브라우저에서 자동으로 `http://127.0.0.1:7860`이 열립니다.

---

## 2. 강의장 60분 실전 진행표

| 시간 | 단계 | 실습 내용 | 사용 백엔드 (`$0`) |
| :---: | :--- | :--- | :--- |
| **00~10분** | 환경 확인 | 1줄 설치 → `http://127.0.0.1:7860` 접속 → 상단 `[⚡ 무료 GPU 브리지 설정]` 열기 | 로컬 CPU |
| **10~20분** | 초고속 AI 생성 연결 | **선택 A (가장 빠름 · 10초)**: `[⚡ HF FLUX.1 프리셋 채우기]` → 무료 Hugging Face 토큰(`hf_...`) 붙여넣기 → `[🔍 연결 테스트]` 초록불 확인<br>**선택 B (무제한 무료 GPU)**: `zz_nanobanana3_colab_gpu_server.ipynb`를 무료 Colab T4에서 실행 → `trycloudflare.com` 주소 붙여넣기 → `[🔍 연결 테스트]` | **HF 무료 `FLUX.1-schnell`** 또는 **Colab 무료 T4 `FLUX.1-schnell NF4`** |
| **20~30분** | 화풍 제어 생성 | **화풍 프리셋**(`수채·잉크 일러스트`, `은염 흑백`, `상업 실사`) + **배경 모드(네이티브 투명 RGBA)** 비교 실습 | 위 무료 GPU + 로컬 자동 누끼 |
| **30~42분** | 4-Layer 분해 & 라이브 `<text>` | `[🍰 4-Layer 분해 + 배경복원 + OCR]` 클릭 → 가려진 배경 복원 확인 → AI 재호출 없이 텍스트 문구·색상 즉시 수정 | **로컬 CPU/ONNX (무제한)** |
| **42~52분** | 하드마스크 0% 픽셀락 | 브러시로 원하는 영역만 칠한 뒤 HEX 컬러 교체·객체 제거 → `비마스크 픽셀 오차 = 0` 실측 확인 | **로컬 CIE-Lab (무제한)** |
| **52~60분** | 프로덕션 4종 내보내기 | `PNG(RGBA)` · `Layered SVG` · **포토샵 `.PSD`** · **수정가능 파워포인트 `.PPTX`** 일괄 내보내기 → `result/[001]~` 확인 | **로컬 CPU (무제한)** |

---

## 3. 강의장 현장 트러블슈팅 FAQ (3초 해결)
1. **Q. "로컬 모드에서 생성하기를 눌렀는데 샘플 포스터만 나와요!"**
   - **A.** 정상입니다! 로컬 CPU 모드는 오프라인 편집기이며, 진짜 AI 그림 생성은 상단 **[⚡ 무료 GPU 브리지 설정]**에서 **HF 무료 토큰(`FLUX.1-schnell`)** 또는 **Colab T4 터널** 중 하나를 선택하고 **[🔍 연결 테스트]** 초록불을 확인하면 즉시 고화질 생성됩니다.
2. **Q. "수강생 30명이 동시에 Colab을 켜도 되나요?"**
   - **A.** 각 수강생 본인 무료 Google 계정에서 Colab T4를 각각 1개씩 실행하므로 충돌 0%입니다. 만약 강의장 Wi-Fi 속도 때문에 Colab 모델 다운로드(약 1~2분)가 부담스러우면, **Track 2 (Hugging Face 무료 `FLUX.1-schnell` 프리셋)**로 10초 만에 전원 동시 실습하시는 것이 가장 쾌적합니다!
3. **Q. "Hugging Face 무료 토큰은 어디서 10초 만에 받나요?"**
   - **A.** `https://huggingface.co/settings/tokens` → **Create new token** → **Fine-grained** → `Make calls to Inference Providers` 체크 → 생성된 `hf_...` 복사! (카드 등록 불필요, 무료 티어 제공)
