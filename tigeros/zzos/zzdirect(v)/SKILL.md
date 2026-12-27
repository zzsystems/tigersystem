---
name: zzdirect(v)
description: "SOTA 비디오 생성·장편 샤딩 복제·10인 멀티보이스·MuseTalk 1.5/F5-TTS GPU 키트 Dual-Display 엔진. (/zzdirect(v) · /zz다이렉트(v))"
---

# /zzdirect(v) (= /zz다이렉트(v) · 관리번호 #24 `/zz24direct(v)`) — TigerOS v3.0 활성 표준 명령

> **표준 호출 (번호 없음)**: **`/zzdirect(v)`** *(한글형: `/zz다이렉트(v)` · 관리·레퍼런스 원본: `zzos/zz24direct(v)/`)*  
> **오픈소스·Clean-Room SBOM**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)\APPLIED_TECH_SBOM.md` (`/zz다이렉트(v)_적용기법`)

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

## 2. 관리용 원본 및 상세 레퍼런스 (Progressive Disclosure)
- **통합 호출 규약 (`/zzdirect(v)+/zzcraft(v)`)**: 함께 호출 시 단일 통합 코어(`zz38craft(v)/scripts/zz_video_unified.py` + `[0039]` 6대 대량생산 팩토리·Modal 렌더팜)로 정밀 마스터(`craft`)와 고속/다국어 대량 양산(`direct`)을 자동 배합 실행한다.
- 원본 SKILL & 스크립트 본체: `%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)\SKILL.md`
- 상세 가이드·StateGraph·Eval: `%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)\references\`
