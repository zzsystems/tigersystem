# (d) 디자인·드로잉·이미지 공유 코어 표준 명세 (TigerOS v3.0)

> **`/zz23direct(d)` (좌: 다이슨 즉시완주)**와 **`/zz37craft(d)` (우: 장인 7단계 정밀제어)**가 공유하는 $0 SOTA Permissive 오픈소스 풀스택 및 7단계 공정 상세 명세 (Progressive Disclosure `references/` 계층).

## 1. 7단계 결정론 디자인·드로잉 공정
1. **Stage 1**: 기획·아트디렉션·SOW 고정 (`DESIGN_SPEC.json`, 2K/4K/1280×720 3D 썸네일 규격)
2. **Stage 2**: 구도·황금비 3분할 그리드·HEX 팔레트·ControlNet 가이드맵 고정
3. **Stage 3**: Tier-1 `$0` SOTA 생성 (`FLUX.1-schnell` Apache-2.0 · `Z-Image-Turbo` · `/zz31nanobanana3` · `/zz32modal` ↔ HF 이중화)
4. **Stage 4**: 4-Layer 정밀 편집 (`SAM 2`/`BiRefNet` RGBA 누끼 · 배경복원 · 하드마스크 0% 픽셀락 · 물리 접지 2중 그림자 · `Real-ESRGAN`)
5. **Stage 5**: 정밀 벡터·타이포 (`SVG` · `VTracer` · `OFL` 한글 라이브 `<text>` · `0-Tofu`)
6. **Stage 6**: 5종 프로덕션 출고 (`RGBA PNG` · `Layered SVG` · `.PSD` · `.PPTX` · 벡터 `PDF`)
7. **Stage 7**: `zzcraft_d_engine.py qa` 정량 실측 + `/zz36sota verify` + `/zz12dod` + **3단계 온라인 진출(모두아이·AWS `zzarchive.kr`·유튜브)**

## 2. 좌(Direct) vs 우(Craft) 실행 모드 분리
- **`/zz23direct(d)`**: 스마트 기본값으로 Stage 1~7을 내부 자동 완주 → 즉시 완성 PNG/SVG 출력
- **`/zz37craft(d)`**: 4-Layer·팔레트·조명·그림자·그리드 체크포인트를 열어 단계별 정밀 편집
- **Dual-Display 통합 웹앱 생성기**: `zz37craft(d)/scripts/zz_d_dual_studio.py build --out-dir <폴더>`
