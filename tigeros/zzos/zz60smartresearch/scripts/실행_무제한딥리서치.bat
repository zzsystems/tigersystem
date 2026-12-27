@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================================================
echo   zzDeepResearch Studio v5.0 — $0 최고정밀 10축 교차검증 · 무제한 Deep Research
echo   (10축 150+ 직접URL · 100+ 고유도메인 · 85페이지 원문정독 · A++ 인장 · A4 PDF)
echo ============================================================================
python deepresearch_engine.py serve --port 8787 --open
pause
