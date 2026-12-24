# 📖 `/zzwiki.32.modal` — ZZ-OS `[32]` `/zz32modal` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.31.nanobanana3`](../zzwiki.31.nanobanana3/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.33.osli`](../zzwiki.33.osli/README.md)  
> [원본 SKILL.md](../../zz32modal/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz32modal/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.32.modal`** · **현재 진화 버전**: **`v2.0`** · **누적 실전 사례**: **`1건`**
- **소속 카테고리**: 3) 특화 스튜디오 · 감사 · SOTA 방어막 (`30 ~ 36`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: Modal 클라우드 GPU(T4/L4/A10G/A100) 서버리스 오프로드 및 HF 이중화($0 발열·제로토큰). (/zz32modal · /zz모달)

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz32modal`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzmodal`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz모달`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz모달_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzmodal <원하는 작업 내용>` 또는 `/zz모달 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzmodal + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 4조 1셋트**: `/zz32modal` · `/zzmodal` · `/zz모달` · `/zz모달_적용기법`  
> **자립 실행 엔진**: [scripts/zzmodal_engine.py](./scripts/zzmodal_engine.py) *(Python 3 stdlib · `$0`)*
> **Dual-Display 표준**: 상단 공통 입력 ➔ 하단 좌(`Direct`) / 우(`Craft`) + 각 패널 `[ ⛶ 전체화면 ]` · 3단계 출고(모두아이·AWS·유튜브)

## 1. 호출 즉시 실행 프로토콜
```powershell
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py"
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" status
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" catalog
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal\scripts\zzmodal_engine.py" scaffold --template flux --dir "<현재_작업폴더>"
```

## 2. 상세 매뉴얼 & 검증 자산 (Progressive Disclosure)
- 상세 공정·규격·원본 가이드: [references/DETAIL_GUIDE.md](./references/DETAIL_GUIDE.md) · [references/GRAPH_SPEC.json](./references/GRAPH_SPEC.json)
- 평가·트리거 시험지: [evals/evals.json](./evals/evals.json)
- 오픈소스 SBOM & Clean-Room 법적 근거: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource
- `/zz36sota` + `/zz19opensource` 100% Clean-Room Permissive `$0` 준수 (`zzsota_engine.py verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz32modal" --with-opensource`)

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Modal Python SDK (modal.com Serverless Starter 월 $30 무료)` | **Apache-2.0 SDK / Cloud Platform** | Scale-to-Zero 클라우드 GPU(T4·L4·A10G·A100) 오프로드 — 로컬 발열 0%·토큰 0% |
| `FLUX.1-schnell · faster-whisper · Demucs · Qwen2.5 · edge-tts` | **Apache-2.0 / MIT / LGPL** | 6대 제로토큰·제로발열 GPU 템플릿(flux·whisper·demucs·tts·llm·batch) |
| `Python 3 표준 라이브러리` | **PSF License (Permissive)** | 환경 진단·비용 시뮬레이터·무덮어쓰기 스캐폴딩 엔진 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz모달_적용기법` (APPLIED_TECH_SBOM.md)](../../zz32modal/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
### `CASE-32-001` — ZZ-OS [32] /zz32modal 명칭 통일 및 Modal ≡ Hugging Face 필수 무중단 이중화·$29 무료 한도 잠금 실전 적용 (2026-12-21)
- **적용 상황·방법**: Modal Starter 무료 $30 크레딧 해제 후 Usage limit $29 잠금($0 실결제) + L4 GPU 60% 절감 + 비공개 내부 GPU 격리 + Hugging Face Tier 1 동급 병행 표준 확립
- **실측 결과**: 최초 볼륨 캐싱·원화 13장 $0.47 완주, 3회 체험 게이트·일일 60회 퓨즈 실측 통과, ZZ-OS 47/47 전수 감사 PASS
- **핵심 교훈(고도화 포인트)**: 공개 서비스용 Modal GPU는 비인증 공개 URL을 제거하고 CPU 게이트웨이 내부 호출로 격리하며, 반드시 Hugging Face와 동급 병행(BYO-Key)으로 무중단·무과금 운영
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [32] `/zz32modal` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
| **`v2.0`** | 2026-12-21 | 실전 사례 반영: /zz32modal·/zzmodal·/zz모달 4조1셋트 명칭 통일 및 Modal ≡ Hugging Face 필수 무중단 이중화·Usage limit $29 안전 잠금 원칙 명문화 | `CASE-32-001` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 32 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-32-001"
> ```
