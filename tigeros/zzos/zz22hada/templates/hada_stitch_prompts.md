# `/zzHada Studio` (= `/zz그리기`) — 범용 실시간 Hada Studio 작도 스튜디오 Google Stitch UI/UX 마스터 프롬프트 & `$0` SOTA 설계서

> **설계 확정 근거 (`/grill-me` 5단계 합의 완료)**
> - **앱/명령어 명칭**: **`/zzHada Studio`** *(한글 별칭: `/zz그리기`)* — 시계 전용을 넘어 **어떤 주제든(키워드·참고이미지·코멘트)** 실시간으로 그려내는 범용 AI 스튜디오
> - **생성 대상 범위**: 범용 2D 벡터·일러스트·다이어그램·도해·UI·제품스케치(SVG/Canvas) + 필요 시 3D PBR(Three.js) 자동 전환
> - **좌측 패널 UX (380px)**: **3단계 순차 스텝 카드** (`① 입력: 키워드·이미지·코멘트` ➔ `② /grill-me 1문1답 추천버튼` ➔ `③ Hada Studio 작도 로그 & 실시간 중간 개입`) — 오른쪽 캔버스를 절대 가리지 않음
> - **우측 디스플레이 (Flex-1)**: **어댑티브 멀티-아트보드** (일러스트레이터 화이트 아트보드 / 무한 도트 화이트보드 / 다크 3D 스튜디오 자동 변신) + Hada Studio 커서·스마트가이드(`anchor`/`glyphbound`)·`X/Y pt` 툴팁 + 마우스 직접 앵커 편집 + 프로 내보내기(`SVG·4K PNG·3D GLB·단독 HTML`)
> - **비용·품질 기준**: **`/zzopensource` `$0` SOTA 오픈소스 풀스택**으로 유료 API `$0.00`, 품질·속도는 Hada AI Hada Studio 시연 이상

---

## 1. Google Stitch 마스터 프롬프트 — Screen 1 (Step 2 `/grill-me` 문답 + 실시간 2D 벡터 작도)

> **복사·붙여넣기 가이드**: Google Stitch (Desktop Web App `1440×900`)에 아래 영문 프롬프트 전체를 그대로 붙여넣으세요.

```text
Design an ultra-sleek, executive-grade desktop web application UI (1440x900) named "/zzHada Studio — Universal Live Drawing Studio", inspired by OpenAI's real-time Hada Studio Computer-Use demo, redesigned as a universal "draw anything live from keywords, reference images, and comments after an interactive /grill-me interview" workspace.

VISUAL DESIGN SYSTEM & ACCESSIBILITY:
- Theme: High-contrast Obsidian & Deep Slate dark glassmorphism (#0B0F17 base, #0F172A left studio panel, #1E293B elevated cards, crisp 1px borders #334155).
- Accent Palette: Electric Blue (#3B82F6) & Cyan (#06B6D4) for primary AI controls and active steps, Emerald (#10B981) for "$0 Open-Source Local SOTA" badges and recommended choices, Magenta (#E040FB) & Lime (#7CB342) strictly for authentic CAD Smart Guides on the right artboard.
- Typography: Clean Inter / Pretendard UI sans-serif + JetBrains Mono for coordinates, telemetry, and tool shortcuts. High-contrast legible text (13px–15px body) designed for effortless clarity without clutter.

TWO-COLUMN SPLIT LAYOUT (NEVER OBSTRUCTING THE RIGHT CANVAS):

1. LEFT PANEL — 3-STEP UNIVERSAL COMMAND & /GRILL-ME STUDIO (Fixed 380px width, #0F172A, sticky header + scrollable workflow + sticky bottom steering bar):
- Sticky Header:
  - Left: Minimal glowing cursor-spark emblem + "/zzHada Studio" bold title + Korean subtitle "범용 실시간 작도 스튜디오".
  - Right: Compact Emerald status pill "● $0 SOTA Local".
- 3-Step Progress Stepper Bar (clean horizontal pills):
  - `1. 입력` (Completed check) → `2. /grill-me 문답` (Active glowing blue) → `3. 실시간 작도 & 수정`
- Compact Collapsed Summary of Step 1 Input (at top of panel, expandable):
  - Shows entered Keyword pill `#아날로그 시계` `#미니멀`, a tiny uploaded Reference Image thumbnail with label `ref_clock.png (Vision DNA 추출 완료)`, and user comment snippet `"일러스트레이터 스타일로 정밀하게 그려주고 현재 시간 맞춰줘"`.
- ACTIVE MAIN CARD — Step 2 Interactive `/grill-me` Interview Card (elevated #1E293B card with subtle blue border glow):
  - Header badge: `/grill-me 질문 2 / 3` + small button `문답 건너뛰기 →`.
  - Question text (clear 14px bold white): `"작도 스타일과 완성 후 활용 방식을 선택해 주세요."`
  - 3 Large Clickable Radio/Pill Option Cards (single-click selection, generous padding):
    - Option 1 (Selected, Emerald/Blue highlighted border): `★ (추천) 2D 일러스트레이터 벡터 작도 + 완료 후 실시간 작동 & 3D 전환 가능`
    - Option 2: `도트 화이트보드 아키텍처 도표 스타일로 구성`
    - Option 3: `처음부터 다크 3D PBR 실사 스튜디오 모델로 제작`
  - Compact custom reply line: `"또는 직접 세부 조건 입력..."`
- Sticky Bottom Primary CTA & Quick Input:
  - Full-width luminous gradient button (#3B82F6 → #06B6D4, 46px height): `▶ 확인 · Hada Studio 실시간 작도 시작`
  - Below it: Clean compact universal prompt/voice bar with glowing Mic icon (`🎤 말로 중간 지시`) + input `"예: 더 빨리, 색 바꿔줘, 요소 추가..."`.

2. RIGHT PANEL — ADAPTIVE MULTI-ARTBOARD Hada Studio DISPLAY STAGE (Flex-1 remaining width, dark studio backdrop #282B33):
- Top Slim Stage Bar (48px, #141821):
  - Left: Adaptive Canvas Mode Switcher pills — `[✦ Illustrator 2D 벡터 (Active)]`, `[⊞ 도트 화이트보드]`, `[◈ 3D PBR 스튜디오]` (showing auto-adaptive capability).
  - Center: Speed & Replay Controls — `1x` | `2x` (active) | `4x` + `↺ 다시 작도` + `⛶ 전체화면 (F)`.
  - Right: Pro Export Button Group — `SVG`, `4K PNG`, `3D GLB`, `HTML`.
- Inner Left Mini Vector Tool Rail (42px vertical bar, #1B202B):
  - Authentic crisp vector CAD tool icons: Selection (V), Direct Anchor (A, active glowing blue), Shape/Ellipse (L), Pen/Path (P), Type Tool (T), Connector Line (\), 3D Extrude.
- Centerpiece Live Artboard (Centered crisp square #F3F3F3 Vector Studio-style artboard with soft studio elevation shadow):
  - Shows a high-precision vector graphic actively being drawn & adjusted live by a crisp black Hada Studio pointer cursor:
    - Example active artwork: clean minimalist vector analog clock with thin precision outer ring, crisp numerals 12–11, hollow center hub, sleek hour & minute hands, with the black AI cursor actively dragging the hour-hand tip anchor.
    - Authentic Computer-Use vector overlays: blue active path highlight, tiny white/blue square anchor handle, magenta horizontal Smart Guide labeled `anchor`, lime-green vertical Smart Guide labeled `glyphbound`, and a floating grey Illustrator measurement tooltip `X: 250.18 pt / Y: 290.17 pt`.
  - Floating bottom-center dark glass narration pill: `"지금 시간으로 맞춰 줄래?"` with subtle yellow action sub-tag `Direct Selection 앵커 실시간 이동 · 마우스로 직접 편집 가능`.
- Bottom Telemetry HUD Strip (56px sleek dark glass footer inside right panel):
  - Left: 4 parallel Hada Studio pipeline status lamps — `● 1. Vision DNA`, `● 2. /grill-me Intent`, `● 3. Concurrent Math`, `● 4. 120fps GUI`.
  - Center: Monospace live coordinate/vector telemetry (`Anchor: (250.18, 290.17) pt | Paths: 15 | 0.0ms lag`).
  - Right: Subtle stack tag `SVG/Three.js · Whisper · Qwen3 · Kokoro`.

QUALITY MANDATE:
- Ultra-crisp vector precision, clean spacing, zero overlapping elements, seamless harmony between the Obsidian left 3-step studio and the luminous live-drawing artboard on the right.
```

---

## 2. Google Stitch 추가 시안 프롬프트 — Screen 2 (Step 3 실시간 중간 개입 + 화이트보드/3D 어댑티브 전환 상태)

> **복사·붙여넣기 가이드**: Stitch에서 두 번째 화면(Step 1 입력 완료 → Step 3 실시간 작도·중간 수정 로그 + 도트 화이트보드/3D 전환 시연)을 이어서 만들 때 붙여넣으세요.

```text
Create Screen 2 of the same "/zzHada Studio — Universal Live Drawing Studio" desktop web app (1440x900), keeping the exact same Obsidian design system (#0B0F17 / #0F172A), top bar, and two-column split layout, showing the app in STEP 3 (Live Drawing & Real-Time Mid-Flight Steering) for a completely different subject to prove universal adaptability:

1. LEFT PANEL (380px) — STEP 3 ACTIVE ("3. 실시간 작도 & 수정" highlighted in stepper):
- Top Compact Universal Input Card (always accessible to start a new subject):
  - Clean Keyword tag input (`#AI 에이전트 아키텍처` `#파이프라인`), compact drag-and-drop Reference Image zone with paste icon (`이미지 드래그 / Ctrl+V`), and comment input box.
- Middle Card — Live Hada Studio Action Stream Log (clean monospace scrolling feed):
  - `[VISION] 참고 이미지 레이아웃 DNA 추출 완료`
  - `[/GRILL-ME] 3문항 확정 → 도트 화이트보드 + 3D 뷰 활성화`
  - `[ACTION] 박스 6개 배치 · 커넥터 연결 · 라벨 타이핑 중 (2x)`
  - `[VOICE] 사용자 중간 개입: "오른쪽 노드를 초록색으로 강조하고 더 빨리 그려줘"`
- Bottom Prominent Live Steering & Voice Command Box:
  - Glowing active Microphone button (`🔴 듣는 중...` or ready state) + text input `"중간 수정 지시 (예: 더 빨리, 색상 변경, 노드 추가, 3D로 전환)"` + Quick steering chips (`⚡ 4x 가속`, `🎨 테마 변경`, `➕ 요소 추가`, `◈ 3D 입체화`).

2. RIGHT PANEL (Flex-1) — ADAPTIVE DOT WHITEBOARD MODE ACTIVE (`[⊞ 도트 화이트보드]` active in top bar, with a glowing badge showing `[◈ 3D PBR 스튜디오]` ready):
- Centerpiece Artboard transformed into a crisp infinite light-grey dot-grid whiteboard (#F8FAFC with subtle dots):
  - Shows a clean modern AI system architecture flowchart (colorful pastel-bordered rounded nodes connected by crisp orthogonal arrows, mirroring OpenAI Hada Studio's whiteboard demo) actively being drawn by the black Hada Studio pointer cursor:
  - The AI cursor is mid-drag connecting an arrow to a highlighted Emerald node, displaying magenta alignment guide `align center`, blue selection handles, and grey tooltip `dX: +120.0 pt / dY: 0.0 pt`.
  - Floating bottom-center narration pill: `"오른쪽 노드를 초록색으로 강조해 줘"` + sub-label `실시간 중간 개입 반영 중 · 완성 후 마우스로 노드/앵커 직접 드래그 가능`.
- Keep the identical sleek bottom Telemetry HUD strip (`● 1. Vision DNA · ● 2. /grill-me · ● 3. Concurrent Math · ● 4. 120fps GUI`) and top-right export buttons (`SVG`, `4K PNG`, `3D GLB`, `HTML`).
```

---

## 3. `/zzHada Studio` `$0` SOTA 오픈소스 아키텍처 (Hada AI Hada Studio 수준 이상 보장)

| 모듈 | 역할 | `/zzopensource` `$0` SOTA 오픈소스 엔진 | Hada AI Hada Studio 대비 초격차 포인트 |
| :--- | :--- | :--- | :--- |
| **1. 참고 이미지 DNA 추출** | 업로드·클립보드 이미지에서 구조·색상·윤곽선 추출 | **`Qwen2.5-VL` / `Gemma 3 Vision` (Ollama)** + **`SAM 2`** + **`OpenCV` / `VTracer`** | 텍스트뿐 아니라 참고 이미지까지 즉시 벡터·레이아웃 DNA로 역공학 |
| **2. `/grill-me` 지능형 문답기** | 모호성 제거를 위한 2~3문항 추천 선택지 자동 생성 | **`Qwen 3` / `Gemma 3` (Ollama 구조화 JSON)** + 로컬 결정론적 규칙 엔진 | 잘못된 방향으로 헛그리기 0% — 1클릭 추천 선택 후 설계 확정 |
| **3. 범용 `Hada StudioSceneGraph` 컴파일러** | 어떤 주제든 작도 순서(액션 그래프)로 분해 | **커스텀 JSON Action Graph** (도형·베지어·텍스트·커넥터·3D 메쉬 순서도) | 시계·다이어그램·건축도해·UI·아이콘·3D 제품까지 단일 파이프라인으로 통합 |
| **4. 120fps 실시간 작도 & 편집 엔진** | 커서 비행·스마트가이드·직접 앵커 편집 | **Native SVG + Canvas2D + GSAP(MIT)** + **Three.js (MIT) PBR Studio** | 클라우드 왕복 지연 `0ms`, 2D 벡터 ⇄ 도트 화이트보드 ⇄ 3D PBR 즉시 전환 |
| **5. 실시간 중간 개입 (음성·채팅)** | 그리는 도중 말/텍스트로 방향·속도·색상 수정 | **`Web Speech API` / `faster-whisper (Whisper large-v3-turbo)`** + **`Kokoro-82M` / `edge-tts`** + **`Web Audio API`** | 작업 중단 없이 실시간 스트리밍 수정 + Hada Studio 음성 피드백 `$0` 무제한 |
| **6. 실제 PC OS 제어 확장 (선택)** | 원할 때 진짜 Illustrator/Inkscape 커서 조작 | **`UI-TARS-1.5`** + **`Microsoft OmniParser v2`** + **`PyAutoGUI/Win32`** | 웹 스튜디오를 넘어 실제 Windows 앱 대리 조작까지 확장 가능 |
| **7. 프로 내보내기** | 완성본 영구 자산화 | **네이티브 `.SVG` · 4K `.PNG` · 3D `.GLB` (`GLTFExporter`) · 단독 `.HTML`** | 실무 디자인·발표·웹 배포로 즉시 연결 |
