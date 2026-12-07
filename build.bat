@echo off
setlocal
cd /d "%~dp0"

set "PYTHON_EXE="
if exist "build_venv312\Scripts\python.exe" set "PYTHON_EXE=%CD%\build_venv312\Scripts\python.exe"
if not defined PYTHON_EXE if exist ".venv\Scripts\python.exe" set "PYTHON_EXE=%CD%\.venv\Scripts\python.exe"
if not defined PYTHON_EXE (
    for /f "delims=" %%P in ('where python 2^>nul') do if not defined PYTHON_EXE set "PYTHON_EXE=%%P"
)
if not defined PYTHON_EXE (
    echo Python was not found. Install Python 3.12 and the project requirements first.
    exit /b 1
)

"%PYTHON_EXE%" -c "import PyInstaller, torch, torchvision, ultralytics, cv2, customtkinter, supabase"
if errorlevel 1 (
    echo Build dependencies are missing from:
    echo   %PYTHON_EXE%
    echo Install requirements.txt and requirements_dqn.txt, then install PyInstaller.
    exit /b 1
)

echo Building SystemOptiflow with PyInstaller...
"%PYTHON_EXE%" -m PyInstaller --clean --noconfirm SystemOptiflow.spec
if errorlevel 1 exit /b 1

set "ISCC_EXE="
if exist "%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe" set "ISCC_EXE=%LOCALAPPDATA%\Programs\Inno Setup 6\ISCC.exe"
if not defined ISCC_EXE if exist "%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe" set "ISCC_EXE=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
if not defined ISCC_EXE if exist "%ProgramFiles%\Inno Setup 6\ISCC.exe" set "ISCC_EXE=%ProgramFiles%\Inno Setup 6\ISCC.exe"
if not defined ISCC_EXE (
    echo Inno Setup 6 is required to create the desktop installer.
    echo Install it from https://jrsoftware.org/isdl.php and run this script again.
    exit /b 1
)

"%ISCC_EXE%" installer\SystemOptiflow.iss
if errorlevel 1 exit /b 1

echo Installer created at dist\installer\OptiFlow-Setup.exe
