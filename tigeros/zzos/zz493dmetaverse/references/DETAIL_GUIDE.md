# /zz493dmetaverse (=zz3dmetaverse · zz3d메타버스) — 상세 매뉴얼 & 원본 스펙 (Progressive Disclosure)

# /zz493dmetaverse (= /zz3dmetaverse · /zz3d메타버스 · /zz3d메타버스_적용기법) — 7단계 단체미션 3D 숲 메타버스 엔진 (`v1.0`)

> **공식 4조 1셋트 호출 표준 (완전 고정)**:
> - **번호형 (원본 본체)**: **`/zz493dmetaverse`**
> - **영문형**: **`/zz3dmetaverse`**
> - **한글형**: **`/zz3d메타버스`**
> - **적용기법·법적근거형**: **`/zz3d메타버스_적용기법`**
> - **마스터 보관소**: `%USERPROFILE%\tigersystem\tigeros\zzos\zz493dmetaverse`
> - **기준 메타버스 프로젝트**: `%USERPROFILE%\tigersystem\tiger&d\rnd30_zz에이다게임\v3_3dmetaverse` (`result3/index.html`)
> - **자립 실행 엔진**: `./scripts/zz3dmetaverse_engine.py` *(Python 3 표준 라이브러리 전용 · 외부 패키지 0개 · 유료 API `$0.00`)*

---

## 1. 공식 7단계 단체미션 메타버스 게임 규칙
1. **홈페이지 회원가입 & 로그인**: 모두아이 × `zzarchive.kr` 포털에서 회원가입/로그인 + **20종 창의적 복제에이다(4테마 × 5종)** 선택
2. **대기장 (`Z01`) 대기 → 입장 요청 → 리더 입장 승인**: 수강생 입장 요청 발송 → 리더(`이한규 본부장`) 콘솔에서 개별/전원 승인 및 활동 구역 배정
3. **각자의 방 (`Z03`~`Z10`) 입장 → 12간지 동물 OX 퀴즈 쪽지 (`+1점 × 3 = 3점`)**: 각 방에 배치된 12간지 동물(쥐·소·호랑이·토끼·용·뱀·말·양·원숭이·닭·개·돼지)이 들고 있는 OX 쪽지를 만나 풀 때마다 `+1점` 획득
4. **전체모임방 이동 자격 획득 (`OX 3점`)**: OX 3점을 달성해야만 전체모임방으로 이동할 수 있음 *(3점 미달 시 이동 차단)*
5. **경계 통과 과제 (`Boundary Checkpoint`)**: 구역 간 3D 경계 관문을 넘을 때마다 경계 통과 과제 성공 필수 (`+30 PT`)
6. **마지막 모이는 방 가위바위보 대결 (승 +1점 / 패 -1점 → 최고 5점 버튼 해금)**: 마주치는 참가자와 가위바위보를 진행해 5점을 달성한 사람만 최종 버튼 클릭 가능
7. **최종 버튼 → 3문제 풀이 → 3D 깃발 옆 양팔 만세(Manse) & 순서·시각·이름 기록**: 버튼 클릭 시 출제되는 3가지 문제를 모두 풀면 3D 승리의 깃발 옆에서 만세를 부르며 완주하고, 끝나는 순서대로 완료 시각(`HH:MM:SS`)·경과시간·이름이 실시간 기록됨

---

## 2. 호출 즉시 실행 프로토콜

```powershell
# 1) /zz493dmetaverse 현황·배포본·규칙 점검
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz493dmetaverse\scripts\zz3dmetaverse_engine.py" status

# 2) 단일 무료배포 번들(dist/index.html + result3/index.html) 빌드
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz493dmetaverse\scripts\zz3dmetaverse_engine.py" build

# 3) Playwright 2탭(리더+수강생) 7단계 전규칙 자동 검증
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz493dmetaverse\scripts\zz3dmetaverse_engine.py" verify

# 4) /zz48awsupload 연동 AWS zzarchive.kr 원클릭 배포 안내/실행
python "%USERPROFILE%\tigersystem\tigeros\zzos\zz493dmetaverse\scripts\zz3dmetaverse_engine.py" deploy-aws
```

---

## [SOTA · Open-Source 이중 방어막] /zzsota & /zzopensource 동등·초월 품질 규격
- **적용 엔진**: **`/zz36sota`** (`/zzsota` · `/zz오픈탑`) **+** **`/zz19opensource`** (`/zzopensource` · `/zz오픈소스`)
- **동등·초월 품질 보증 (`G1 · SOTA ≥ Parity`)**: Three.js + 22-Shell Volumetric GLSL Fur 20종 아바타 + 460m 10공간 숲 + 무서버 OASIS MQTT over WSS 실시간 다중접속 + 7단계 게임 규칙 완비
- **비용 `$0`·토큰 최소화 (`G2 · Open-Source First`)**: `three`(MIT) · `vite`(MIT) · `vite-plugin-singlefile`(MIT) · W3C WebGL2/WebSocket/WebAudio · AWS Always-Free CDN(`zzarchive.kr`)
- **불법복제·도용 시비 `0%` (`G3 · Clean-Room 5중 방어`)**:
  1. 타사 소스코드·상표·3D 메시·오디오 차용 `0건`
  2. 공개 표준(`W3C`·`OASIS MQTT`·`GLSL`) 기반 100% Clean-Room 독자 구현
  3. Permissive 라이선스(`MIT`·`PSF`) 전용 채택, Copyleft(`GPL/AGPL`) 본체 미혼입
  4. [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md) 및 실시간 무결성 감사 통과:
     ```powershell
     python "%USERPROFILE%\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "%USERPROFILE%\tigersystem\tigeros\zzos\zz493dmetaverse" --with-opensource
     ```

---

## [4조 1셋트 표준] 적용기법 · 오픈소스 법적 근거
- **공식 4조 1셋트**: **`/zz493dmetaverse`** (번호형) · **`/zz3dmetaverse`** (영문형) · **`/zz3d메타버스`** (한글형) · **`/zz3d메타버스_적용기법`** (적용기법·법적근거형)
- **오픈소스·Clean-Room 근거 명세서**: [APPLIED_TECH_SBOM.md](./APPLIED_TECH_SBOM.md)
- **`/zz3d메타버스_적용기법` 호출 시 동작**: 본 모듈에 채택된 오픈소스 라이선스(SBOM)와 타사 불법복제·도용 0% Clean-Room 독자 구현 근거를 즉시 보고한다.
