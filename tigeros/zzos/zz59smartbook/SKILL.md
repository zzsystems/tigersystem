---
name: zz59smartbook
description: "실사 0중복·사전승인·33배 초고속 WebCodecs MP4·한영실음성·낮은첼로 BGM 범용 스마트북 엔진. (/zzsmartbook · /zz스마트북)"
---

# /zz59smartbook (= /zzsmartbook · /zz스마트북) — TigerOS v4.0 범용 실사 스마트북 엔진

> **공식 4조 1셋트**: `/zz59smartbook` · `/zzsmartbook` · `/zz스마트북` · `/zz스마트북_적용기법`  
> **순수 범용 16대 기법 결정체**: 특정 사례 데이터 `0%` · 외부 CDN `0건` · 유료 API 락인 `0%`  
> **자립 실행 엔진**: [scripts/zzsmartbook_engine.py](./scripts/zzsmartbook_engine.py) *(Python 3 stdlib · `$0`)*  
> **범용 웹앱 본체**: [scripts/zzsmartbook_webapp_universal.html](./scripts/zzsmartbook_webapp_universal.html) *(~170 KB · MIT `mp4-muxer` 인라인)*

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 모듈 정보 및 무손실 탑재 16대 핵심·세부 기법 전체 조회
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook\scripts\zzsmartbook_engine.py" info
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook\scripts\zzsmartbook_engine.py" techniques

# 2) 새 프로젝트 폴더에 사례 0% 범용 스마트북 웹앱 + Vercel /api/tts 키트 즉시 배포
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook\scripts\zzsmartbook_engine.py" scaffold --dir "<대상폴더>"

# 3) 이미지 폴더 SHA-256 중복 0건 감사 및 모듈 자가 무결성 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook\scripts\zzsmartbook_engine.py" audit-images --dir "<이미지폴더>"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook\scripts\zzsmartbook_engine.py" verify
```

## 2. 절대 불변 5대 철칙
1. **중복 이미지 0건**: 표지~50쪽 전 페이지 1:1 고유 실사 전용(도형 삽화 금지 · `SHA-256 + dHash`).
2. **사전 승인 & 유지/교체 게이트**: 최종 생성 전 반드시 Step 2 시나리오·썸네일을 공개하고 `유지/교체` 체크 승인 후 생성.
3. **Zero-Antigravity 브라우저 단독 완주**: `$0` 라이브 한·영 위키백과(+선택적 직결 LLM)로 어떤 주제든 타주제 오염 `0%` 즉시 생성.
4. **33배 초고속 WebCodecs MP4**: 1:1 대기 없이 16병렬 TTS + `VideoEncoder`(H.264) + `AudioEncoder`(AAC) + MIT `mp4-muxer`로 12분 영상을 ~22초에 생성.
5. **낮은 첼로 BGM 영구 표준**: 피아노 금지 · 따뜻한 낮은 첼로(`C2~G3`, `lowpass 340Hz`) + `-12 dB` 오토 덕킹 + 한·영 완독 후 `2.0초+` 여운.

## 3. 상세 레퍼런스 (Progressive Disclosure)
- **16대 기법 완전 명세**: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- **평가·트리거 시험지**: [evals/evals.json](./evals/evals.json)
- **오픈소스 SBOM & Clean-Room 근거**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **서버리스 TTS & 배치 MP4 키트**: [scripts/api_tts_serverless.py](./scripts/api_tts_serverless.py) · [scripts/render_10min_bilingual_mp4.py](./scripts/render_10min_bilingual_mp4.py)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` + `/zz58humanprompt` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz59smartbook" --with-opensource`)
