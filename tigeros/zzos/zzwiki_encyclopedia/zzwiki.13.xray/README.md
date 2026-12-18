# 📖 `/zzwiki.13.xray` — ZZ-OS `[13]` `/zz13xray` 백과사전

> [📚 전체 백과사전 총목차](../README.md) &nbsp;|&nbsp; [◀ 이전: `/zzwiki.12.dod`](../zzwiki.12.dod/README.md) &nbsp;|&nbsp; [▶ 다음: `/zzwiki.14.assetization`](../zzwiki.14.assetization/README.md)  
> [원본 SKILL.md](../../zz13xray/SKILL.md) &nbsp;|&nbsp; [법적근거 SBOM](../../zz13xray/APPLIED_TECH_SBOM.md)

---

## 1. 한눈에 보기 (Overview & 4조 1셋트 호출표)

- **위키 항목 ID**: **`/zzwiki.13.xray`** · **현재 진화 버전**: **`v1.0`** · **누적 실전 사례**: **`0건`**
- **소속 카테고리**: 1) 코어 인프라 · 작업 오케스트레이션 · 관제 (`01 ~ 21`)
- **방어막 등급**: 🛡️ `/zz36sota` + `/zz19opensource` 이중 방어막 탑재 (`SOTA ≥ Parity` · Clean-Room 0% 시비)
- **핵심 요약**: ZZ-OS [13] 공식 저장용량 X-레이 관제 & 고갈 방지 경보 엔진(/zz13xray · /zzxray · /zz엑스레이). 작업 중 저장용량 고갈을 미연에 방지하기 위해 300GB 이하 시 시작 경고창을 띄우고, 100GB 이하로 내려오면 위험경보를 반복 발령한다. /zz10nightmode 진행 시에는 작업 전(preflight) 미리 공간을 확보하되, 일단 작업이 시작되면 팝업 차단 없이(--nightmode) 쉬지 않고 끝까지 완주하도록 보장한다.

| 구분 | 호출 명령어 | 역할 |
| :--- | :--- | :--- |
| ① 번호형 (원본 본체) | **`/zz13xray`** | 공식 번호 고정 본체 실행 |
| ② 영문형 (단축) | **`/zzxray`** | 빠른 영문 호출 |
| ③ 한글형 (단축) | **`/zz엑스레이`** | 직관적 한글 호출 |
| ④ 적용기법·법적근거 | **`/zz엑스레이_적용기법`** | 채택 오픈소스 SBOM & Clean-Room 불법복제 `0%` 근거 즉시 보고 |

---

## 2. 빠른 활용 가이드 (Quick Start)

1. **대화창 즉시 호출**:
   - 단독 실행: `/zzxray <원하는 작업 내용>` 또는 `/zz엑스레이 <원하는 작업 내용>`
   - 장인·안전 풀조합 추천: `/zzsow + /zzxray + /zzsota + /zzopensource + /zzdod`
2. **CLI 자립 엔진 직접 실행**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray\scripts\zzxray_engine.py"
   ```
3. **실시간 Clean-Room 무결성 검증**:
   ```powershell
   python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz13xray" --with-opensource
   ```

---

## 3. 상세 명세 · 아키텍처 · 실행 프로토콜 (원본 `SKILL.md` 직결)

> **공식 3벌식 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz13xray`**
> - **영문형**: **`/zzxray`**
> - **한글형**: **`/zz엑스레이`**
>
> **절대 원칙**: **100% 읽기 전용(Read-Only)** — 어떠한 파일도 임의로 삭제·이동하지 않고 초고속 진단·경보·정리 후보 안내만 수행한다.  
> **자립 실행 엔진**: `./scripts/zzxray_engine.py` *(Python 표준 라이브러리 전용 · 외부 패키지 0개)*

---

## 1. 4단계 저장용량 경보 & `/zz10nightmode` 무중단 연동 규격

| 상태 | 여유 공간 기준 (`C:` 기본) | 일반 주간 작업 동작 | `/zz10nightmode` 야간 작업 동작 |
| :---: | :---: | :--- | :--- |
| **`OPTIMAL`** | `>= 500 GB` | 최상 정상 (팝업 없음) | 즉시 착수 `PASS` |
| **`NORMAL`** | `300 ~ 500 GB` | 정상 (팝업 없음) | 즉시 착수 `PASS` |
| **`WARN`** | **`100 < 여유 <= 300 GB`** | **작업 시작 시 경고 팝업창 1회 발령** + 대용량 폴더 안내 | **착수 전(`preflight`)**: 미리 공간 확보 안내<br>**작업 시작 후(`--nightmode`)**: 팝업 차단 0% · 로그만 기록하며 무중단 계속 |
| **`CRITICAL`** | **`여유 <= 100 GB`** | **위험경보 반복 발령 (`watch`: 주기적 팝업 + 비프음 + 경보)** | **착수 전(`preflight`)**: 사전 공간 확보 필수 안내<br>**작업 시작 후(`--nightmode`)**: 작업 중단 없이 로그(`xray_night_alerts.log`)에 기록 후 아침 보고 |

---

## 2. 호출 즉시 실행 프로토콜

```powershell
# 1) 기본 초고속 진단 (<=300GB 시 시작 경고창 자동 발령 · <=100GB 시 위험경보)
python "<본_스킬폴더>\scripts\zzxray_engine.py" scan

# 2) 실시간 반복 위험경보 파수꾼 (100GB 이하 시 60초마다 위험경보 반복 발령)
python "<본_스킬폴더>\scripts\zzxray_engine.py" watch --interval 60

# 3) /zz10nightmode 착수 전 사전 공간 확보 점검 (300GB 미만 시 대용량 정리 후보 TOP 안내)
python "<본_스킬폴더>\scripts\zzxray_engine.py" preflight --min-gb 300

# 4) /zz10nightmode 야간 본작업 중 비차단 감시 (팝업 0% · 1초도 쉬지 않고 완주 보장)
python "<본_스킬폴더>\scripts\zzxray_engine.py" watch --interval 300 --nightmode

# 5) 주요 폴더별 대용량 점유 X-레이 정밀 진단 (읽기 전용)
python "<본_스킬폴더>\scripts\zzxray_engine.py" deep
```

---

## 4. 채택 오픈소스 & Clean-Room 법적 근거 요약 (SBOM)

| 적용 기술 / 오픈소스 | 공식 라이선스 | 적용 역할 및 구현 근거 |
| :--- | :---: | :--- |
| `Python 3 표준 라이브러리 (shutil·os·winsound·ctypes)` | **PSF License (Permissive)** | C: 드라이브 실측 용량·DriveFS 캐시·300GB/100GB 경보 진단 |

> 상세 5대 법적 소명 및 Clean-Room 체크리스트는 [`/zz엑스레이_적용기법` (APPLIED_TECH_SBOM.md)](../../zz13xray/APPLIED_TECH_SBOM.md)에서 확인할 수 있습니다.

---

## 5. ★ 실전 누적 사례 (Accumulated Field Cases — 살아있는 지식)

<!-- WIKI_DYNAMIC_CASES_START -->
> 아직 누적된 실전 사례가 없습니다. 실전 적용 후 아래 명령으로 첫 사례를 기록하면 본 백과사전과 총목차에 즉시 누적되어 스킬 고도화의 밑거름이 됩니다.
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-case --module 13 --title "<사례 제목>" --summary "<적용 내용>" --outcome "<실측 결과>" --lesson "<개선 교훈>"
> ```
<!-- WIKI_DYNAMIC_CASES_END -->

---

## 6. ★ 스킬 고도화 진화 이력 (Skill Evolution History)

<!-- WIKI_EVOLUTION_LOG_START -->
| 버전 | 일자 | 고도화·진화 내용 | 근거 사례 |
| :---: | :---: | :--- | :---: |
| **`v1.0`** | 2026-12-18 | ZZ-OS [13] `/zz13xray` 백과사전 최초 등재 (4조 1셋트 · SBOM · 활용법 기준선 수립) | `BASELINE` |
<!-- WIKI_EVOLUTION_LOG_END -->

> **고도화 기록 추가 명령**:
> ```powershell
> python "%USERPROFILE%\tigersystem\tigeros\zzos\zz46wiki\scripts\zzwiki_engine.py" add-evolution --module 13 --version "v1.1" --change "<고도화 개선 내용>" --from-case "CASE-13-001"
> ```
