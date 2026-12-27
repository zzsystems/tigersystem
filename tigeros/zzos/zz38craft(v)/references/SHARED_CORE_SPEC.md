# (v) 비디오·쇼츠·시네마 공유 코어 명세 (TigerOS v3.0 게임기 본체)

- **좌 `DIRECT(v)` (`/zz24direct(v)`)**: 카트리지 DNA 자동 주입 → 9:16/16:9 스토리보드·`.ass` 자막·오토더킹 즉시 완주 + `[ ⛶ 전체화면 ]`
- **우 `CRAFT(v)` (`/zz38craft(v)`)**: 7단계 결정론 타임코드·다중성우 보이스·BGM `-12dB` 오토더킹·`0.00초` 무드리프트 정밀 편집 + `[ ⛶ 전체화면 ]`
- **게임팩 카트리지 연동 (`tigeros/zzskills`)**: `zzskill[0001]_arch_shorts`, 향후 `로마의휴일`, `중국영화**`, `베트남영화**`, `몽골영화**` 등의 `CARTRIDGE_DNA.json`을 장착해 즉시 재현
- **Permissive `$0` SOTA 스택**: `Wan2.1/2.2`, `MuseTalk 1.5`, `LivePortrait`, `CosyVoice 2`/`Kokoro`, `WhisperX`, `Remotion`, `Demucs`, `FFmpeg CLI`(격리)
- **통합 호출 규약 (`/zzdirect(v)+/zzcraft(v)`)**: 단일 통합 라우터 `zz_video_unified.py` + `[0039] 타이거_기업용_대량영상생산_6대엔진팩토리`(Data-to-Video · SHA-256 씬 증분캐시 · Modal 클라우드 렌더팜 `tiger-video-render-farm` · 하이브리드 B-Roll · 10개국어 EBU R128 · 자동 QC 포털)를 자동 배합 실행한다. (1호 마스터·정밀 3D·부분 수정 = `craft`, CSV/다국어 대량·고속 출고 = `direct` + `--backend modal`)
