@echo off
setlocal
cd /d "%~dp0"
title PIPCTV - Compilador Windows

echo ==========================================
echo       PIPCTV - COMPILACION WINDOWS
echo ==========================================
echo.

where py >nul 2>nul
if errorlevel 1 (
  echo ERROR: No se encontro Python Launcher.
  echo Instala Python 3.12 de 64 bits desde https://www.python.org/downloads/windows/
  echo Marca "Add python.exe to PATH" durante la instalacion.
  pause
  exit /b 1
)

if not exist ".venv-build\Scripts\python.exe" (
  py -3.12 -m venv .venv-build
  if errorlevel 1 (
    echo ERROR: No se pudo crear el entorno virtual con Python 3.12.
    pause
    exit /b 1
  )
)

call ".venv-build\Scripts\activate.bat"
python -m pip install --upgrade pip
if errorlevel 1 goto :error
python -m pip install -r requirements.txt
if errorlevel 1 goto :error

if exist build rmdir /s /q build
if exist dist\PIPCTV rmdir /s /q dist\PIPCTV

pyinstaller --noconfirm --clean --windowed --onedir ^
  --name PIPCTV ^
  --icon "assets\PIPCTV.ico" ^
  --add-data "web;web" ^
  --add-data "assets;assets" ^
  --add-data "config.json;." ^
  --collect-all PySide6 ^
  --collect-all shiboken6 ^
  --collect-all flask ^
  --collect-all feedparser ^
  --collect-all werkzeug ^
  --collect-all jinja2 ^
  --collect-all markupsafe ^
  --collect-all click ^
  --collect-all blinker ^
  --collect-all itsdangerous ^
  --collect-all requests ^
  --collect-all certifi ^
  --collect-all charset_normalizer ^
  --collect-all idna ^
  --collect-all urllib3 ^
  main.py

if errorlevel 1 goto :error

echo.
echo COMPILACION TERMINADA.
echo Ejecutable: dist\PIPCTV\PIPCTV.exe
echo Distribuye la carpeta completa dist\PIPCTV.
explorer "dist\PIPCTV"
pause
exit /b 0

:error
echo.
echo ERROR DURANTE LA COMPILACION.
echo Revisa los mensajes anteriores.
pause
exit /b 1
