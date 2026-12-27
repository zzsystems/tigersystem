---
name: zz24direct(v)
description: "SOTA 비디오 생성·장편 샤딩 복제·10인 멀티보이스·MuseTalk 1.5/F5-TTS GPU 키트 Dual-Display 엔진. (/zz24direct(v) · /zz다이렉트(v))"
---

# /zz24direct(v) (= /zzdirect(v) · /zz다이렉트(v)) — TigerOS v3.1 SOTA 비디오 생성·복제·보이스·립싱크 (`v3.1`)

> **공식 4조 1셋트**: `/zz24direct(v)` · `/zzdirect(v)` · `/zz다이렉트(v)` · `/zz다이렉트(v)_적용기법`  
> **SOTA + Open-Source 원칙**: 본부장님 검증 자산(`vf08` 10인 보이스·속도매칭 · `vf09` 장편 샤딩 0.00s 복제 · `vf51` Lip-Close Lock) + 2026 Permissive `$0` SOTA(`MuseTalk 1.5` · `LivePortrait` · `F5-TTS` · `Modal≡HF` 이중화) 통합  
> **자립 실행 엔진**: [scripts/zzdirect_v_engine.py](./scripts/zzdirect_v_engine.py) · [zzdirect_v_voice.py](./scripts/zzdirect_v_voice.py) · [zzdirect_v_lipsync_sota.py](./scripts/zzdirect_v_lipsync_sota.py)

## 1. 호출 즉시 실행 프로토콜
```powershell
# 1) 실전 비디오 생성 (단일/10인 멀티보이스 --multi-voice + 자막 + Lip-Close Lock + H.264/AAC MP4)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)\scripts\zzdirect_v_engine.py" generate --topic "<주제>" --multi-voice --ratio 16:9 --out-dir "<출력폴더>"

# 2) 실전 비디오 복제·장편 샤딩 (--shard-min 30 · Whisper · 한국어 더빙 · 9:16 크롭 · 하단 ROI 마스킹)
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)\scripts\zzdirect_v_engine.py" clone --source "<원본.mp4>" --mode shorts916 --mask-bottom 0.16 --shard-min 30 --out-dir "<출력폴더>"

# 3) vf08 10인 멀티보이스 + 속마음 Lip-Close Lock 단독 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)\scripts\zzdirect_v_engine.py" voice --script "<대본.txt>" --out-dir "<출력폴더>"

# 4) 2026 SOTA(MuseTalk 1.5 · LivePortrait · F5-TTS) Modal≡HF + Colab T4 3중 GPU 키트 생성
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)\scripts\zzdirect_v_engine.py" lipsync-pack --audio "<음성.wav>" --portrait "<인물.png>" --out-dir "<출력폴더>"

# 5) Dual-Display 웹 스튜디오 & 정량 QA · Clean-Room 감사
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)\scripts\zzdirect_v_engine.py" studio
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)\scripts\zzdirect_v_engine.py" qa --dir "<출력폴더>"
```

## 2. 레퍼런스 & 검증 자산 (Progressive Disclosure)
- **통합 호출 규약 (`/zzdirect(v)+/zzcraft(v)`)**: 두 명령을 함께 호출 시 단일 통합 코어(`zz38craft(v)/scripts/zz_video_unified.py` + `[0039]` 6대 대량생산 팩토리·Modal 렌더팜 `tiger-video-render-farm`)로 자동 라우팅하여 정밀 마스터(`craft`) + 고속/다국어 대량 양산(`direct`)을 최적 배합 실행한다.
- 실전 운영 매뉴얼 & 파라미터 규격: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지 & 실측 SBOM: [evals/evals.json](./evals/evals.json) · [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)" --with-opensource`)
