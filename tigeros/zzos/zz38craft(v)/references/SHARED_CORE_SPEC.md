# (v) 비디오·쇼츠·시네마 공유 코어 명세 (TigerOS v3.0 게임기 본체)

- **좌 `DIRECT(v)` (`/zz24direct(v)`)**: 카트리지 DNA 자동 주입 → 9:16/16:9 스토리보드·`.ass` 자막·오토더킹 즉시 완주 + `[ ⛶ 전체화면 ]`
- **우 `CRAFT(v)` (`/zz38craft(v)`)**: 7단계 결정론 타임코드·다중성우 보이스·BGM `-12dB` 오토더킹·`0.00초` 무드리프트 정밀 편집 + `[ ⛶ 전체화면 ]`
- **게임팩 카트리지 연동 (`tigeros/zzskills`)**: `zzskill[0001]_arch_shorts`, 향후 `로마의휴일`, `중국영화**`, `베트남영화**`, `몽골영화**` 등의 `CARTRIDGE_DNA.json`을 장착해 즉시 재현
- **Permissive `$0` SOTA 스택**: `Wan2.1/2.2`, `MuseTalk 1.5`, `LivePortrait`, `CosyVoice 2`/`Kokoro`, `WhisperX`, `Remotion`, `Demucs`, `FFmpeg CLI`(격리)
