# 📖 `/zzwiki.24.direct(v)` — ZZ-OS `[24]` `/zz24direct(v)` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.23.direct(d)`](../zzwiki.23.direct%28d%29/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.25.direct(m)`](../zzwiki.25.direct%28m%29/README.md)  
> [원본 SKILL.md](../../zz24direct%28v%29/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz24direct%28v%29/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.24.direct(v)`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 2) 스카이다이브 실시간 Direct 창작 스튜디오 (`22 ~ 29`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: SOTA 비디오 생성·장편 샤딩 복제·10인 멀티보이스·MuseTalk 1.5/F5-TTS GPU 키트 Dual-Display 엔진. (/zz24direct(v) · /zz다이렉트(v))

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz24direct(v)`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzdirect(v)`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz다이렉트(v)`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz다이렉트(v)_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzdirect(v) <원하는 작업 내용>` 또는 `/zz다이렉트(v) <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzdirect(v) + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)\scripts\zzdirect_v_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz24direct(v)" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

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

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

_SBOM 표 추출 생략 (원본 APPLIED_TECH_SBOM.md 참조)_

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz다이렉트(v)_적용기법` (APPLIED_TECH_SBOM.md)](../../zz24direct%28v%29/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 24 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [24] `/zz24direct(v)` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 24 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-24-001"
> ```
