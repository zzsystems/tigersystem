@echo off
chcp 65001 >nul
title zz나노바나나3 v2.0 (/zz31nanobanana3) - $0 SOTA Open-Source Studio
echo ============================================================================
echo   [ZZ-OS 31] zz나노바나나3 v2.0 (무료 수강생 1순위 HF FLUX.1 + 로컬 스튜디오)
echo   URL : http://127.0.0.1:7860  (브라우저 자동 오픈)
echo ============================================================================
cd /d "%~dp0"
if "%ZZ_NANOBANANA3_WORKDIR%"=="" set "ZZ_NANOBANANA3_WORKDIR=%CD%"

python -c "import fastapi, uvicorn, httpx, cv2, PIL, numpy, pptx" 2>nul
if errorlevel 1 (
  echo [첫 실행 준비] 필수 오픈소스 패키지 자동 설치 중 (약 20~40초)...
  python -m pip install -q fastapi uvicorn httpx opencv-python-headless pillow numpy python-pptx rapidocr-onnxruntime psd-tools
)

python "%~dp0server.py" --host 127.0.0.1 --port 7860
pause
