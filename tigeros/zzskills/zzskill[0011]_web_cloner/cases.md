# [ts03_001] 웹페이지_1대1_클론 — 고급사례 장부 (Golden Cases)

> 무거운 최종 과실(동영상·대용량 파일)은 `result/` 또는 원래 작업 폴더에 두고,  
> 이 문서에는 **1줄 목차 + 사례별 상세 카드(성과 요약 · URL · 기존 작업 폴더 · 2단계 폴더 계층구조 스냅샷)**를 자동 누적합니다.

## 전체 고급사례 목차
| 코드 | 날짜 | TigerID | 사례명 | 핵심 돌파구 | 버전 | 결과물 위치 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| c001 | 2026-12-07 | ts03_001 | vf01_webclone | Self-Contained 단일 파일 HTML 및 반응형 레이아웃 100% 보존 | v1.0 | `%USERPROFILE%\TigerSYSTEM\TigerSTUDIO\ts03_webapp\legacy_123_vf01_webclone\result` |
| c002 | 2026-12-07 | ts03_001 | vf03_webclone(gemini_notebook)_주제변경 | Self-Contained 단일 파일 HTML 및 반응형 레이아웃 100% 보존 | v1.0 | `%USERPROFILE%\TigerSYSTEM\TigerSTUDIO\ts03_webapp\legacy_127_vf03_webclone_gemini_notebook\result` |
| c003 | 2026-12-07 | ts03_001 | vf06_advanced_web_cloner_skill | Self-Contained 단일 파일 HTML 및 반응형 레이아웃 100% 보존 | v1.0 | `%USERPROFILE%\TigerSYSTEM\TigerSTUDIO\ts03_webapp\legacy_130_vf06_advanced_web_cloner_skill\result` |

---

## 고급사례 상세 카드

### [c001] vf01_webclone (2026-12-07 · ts03_001 v1.0)
- **결과물 위치 (`result`)**: `%USERPROFILE%\TigerSYSTEM\TigerSTUDIO\ts03_webapp\legacy_123_vf01_webclone\result`
- **기존 작업 폴더**: `%USERPROFILE%\TigerSYSTEM\TigerSTUDIO\ts03_webapp\legacy_123_vf01_webclone`
- **성과 요약**: 1년치 실전 레거시 발굴·이식 (241.3 MB, 166개 파일)
- **핵심 기법 / 돌파구**: Self-Contained 단일 파일 HTML 및 반응형 레이아웃 100% 보존
- **결과물 폴더 계층구조 (자동 스냅샷)**:
```text
result/
├── [001]_ma_ji_young_main_page.png
├── [002]_artwork_lightbox_modal.png
├── [003]_exhibition_cheongmok_modal.png
├── [004]_search_suggest_layer.png
├── [005]_FINAL_REPORT.md
├── [006]_2026_modernized_blueprint.md
└── output_manifest.json
```
- **작업 폴더 계층구조 (자동 스냅샷)**:
```text
legacy_123_vf01_webclone/
├── command/
│   ├── extract_pptx.py
│   ├── list_images.py
│   ├── test_server.py
│   ├── test_ui_playwright.py
│   └── zero_trace_verifier.py
├── i-plan/
│   ├── 01_analysis_artnedition.md
│   └── 02_integration_plan_ma_ji_young.md
├── j-notebook/
├── process/
│   └── 01_execution_log.md
├── result/
│   ├── [001]_ma_ji_young_main_page.png
│   ├── [002]_artwork_lightbox_modal.png
... (외 10개 항목 생략)
```

### [c002] vf03_webclone(gemini_notebook)_주제변경 (2026-12-07 · ts03_001 v1.0)
- **결과물 위치 (`result`)**: `%USERPROFILE%\TigerSYSTEM\TigerSTUDIO\ts03_webapp\legacy_127_vf03_webclone_gemini_notebook\result`
- **기존 작업 폴더**: `%USERPROFILE%\TigerSYSTEM\TigerSTUDIO\ts03_webapp\legacy_127_vf03_webclone_gemini_notebook`
- **성과 요약**: 1년치 실전 레거시 발굴·이식 (175.9 MB, 342개 파일)
- **핵심 기법 / 돌파구**: Self-Contained 단일 파일 HTML 및 반응형 레이아웃 100% 보존
- **결과물 폴더 계층구조 (자동 스냅샷)**:
```text
result/
├── [024]_공공데이터포털_정부기관_공식통계_원천데이터셋(6종)/
│   ├── 01_global_robotics_market_2024_2035.csv
│   ├── 02_humanoid_hardware_benchmark.csv
│   ├── 03_saemangeum_re100_energy_mix.csv
│   ├── 04_datacenter_cooling_pue_comparison.csv
│   ├── 05_triport_logistics_benchmark.csv
│   └── 06_macroeconomic_inducement_matrix.csv
├── [026]_10대_핵심_EDA_시각화_고해상도_차트팩/
│   ├── 01_market_growth_forecast.png
│   ├── 02_hardware_payload_benchmark.png
│   ├── 03_battery_hot_swap_simulation.png
│   ├── 04_saemangeum_energy_mix.png
│   ├── 05_datacenter_pue_cost_comparison.png
│   ├── 06_cer_latency_architecture.png
│   ├── 07_sdf_flexible_efficiency.png
... (외 47개 항목 생략)
```
- **작업 폴더 계층구조 (자동 스냅샷)**:
```text
legacy_127_vf03_webclone_gemini_notebook/
├── command/
│   ├── build_pptx.py
│   ├── generate_slide_html.py
│   ├── make_data_js.py
│   ├── render_slides_playwright.py
│   ├── slides_data.json
│   ├── test_ui_playwright.py
│   └── zero_trace_verifier.py
├── data/
│   ├── 01_global_robotics_market_2024_2035.csv
│   ├── 02_humanoid_hardware_benchmark.csv
│   ├── 03_saemangeum_re100_energy_mix.csv
│   ├── 04_datacenter_cooling_pue_comparison.csv
│   ├── 05_triport_logistics_benchmark.csv
│   └── 06_macroeconomic_inducement_matrix.csv
... (외 23개 항목 생략)
```

### [c003] vf06_advanced_web_cloner_skill (2026-12-07 · ts03_001 v1.0)
- **결과물 위치 (`result`)**: `%USERPROFILE%\TigerSYSTEM\TigerSTUDIO\ts03_webapp\legacy_130_vf06_advanced_web_cloner_skill\result`
- **기존 작업 폴더**: `%USERPROFILE%\TigerSYSTEM\TigerSTUDIO\ts03_webapp\legacy_130_vf06_advanced_web_cloner_skill`
- **성과 요약**: 1년치 실전 레거시 발굴·이식 (99.2 MB, 154개 파일)
- **핵심 기법 / 돌파구**: Self-Contained 단일 파일 HTML 및 반응형 레이아웃 100% 보존
- **결과물 폴더 계층구조 (자동 스냅샷)**:
```text
result/
├── [001]_admin_auth_login_admin_1234567.png
├── [002]_admin_dashboard_kpi_overview.png
├── [003]_admin_batch_price_weight_modal.png
├── [004]_admin_batch_price_applied_10000krw.png
├── [005]_admin_artwork_studio_price_edit.png
├── [006]_admin_inquiry_ledger_realtime.png
├── [007]_admin_supabase_cloud_settings.png
├── [008]_main_with_admin_cms_entry.png
├── [009]_artwork_inquiry_modal_form.png
├── [010]_supabase_schema.sql
├── [011]_supabase_seed.sql
├── [012]_admin_index.html
├── [013]_admin_controller.js
├── [014]_admin_style.css
├── [015]_supabase_hybrid_client.js
... (외 39개 항목 생략)
```
- **작업 폴더 계층구조 (자동 스냅샷)**:
```text
legacy_130_vf06_advanced_web_cloner_skill/
├── command/
│   ├── extract_pptx.py
│   ├── list_images.py
│   ├── test_admin_and_db_flow.py
│   ├── test_admin_auth_and_batch_pricing.py
│   ├── test_responsive_and_security.py
│   ├── test_server.py
│   ├── test_ui_playwright.py
│   └── zero_trace_verifier.py
├── database/
│   ├── firebase_rules.json
│   ├── firebase_schema.json
│   ├── supabase_schema.sql
│   └── supabase_seed.sql
├── i-plan/
... (외 15개 항목 생략)
```
