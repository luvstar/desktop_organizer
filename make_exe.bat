@echo off
chcp 65001 > nul
setlocal enabledelayedexpansion

cd /d "%~dp0"

echo ========================================================
echo  [긴급 복구 모드] 파이썬 패키지 관리자(PIP) 수리 중...
echo ========================================================
echo.

:: 1. 고장 난 PIP를 파이썬 기본 내장 모듈로 강제 초기화
python -m ensurepip --default-pip
python -m pip install --upgrade pip

if %errorlevel% neq 0 (
    echo.
    echo [경고] 자동 수리가 실패했습니다.
    echo 하지만 일단 다음 단계를 시도해봅니다...
) else (
    echo.
    echo [성공] PIP가 정상적으로 복구되었습니다!
)

echo.
echo ========================================================
echo  [2단계] PyInstaller 설치 및 EXE 변환
echo ========================================================

:: 2. PyInstaller 강제 재설치 (캐시 없이)
python -m pip install --force-reinstall --no-cache-dir pyinstaller

:: 3. EXE 변환
echo.
echo [변환 중] 프로그램을 만들고 있습니다...
python -m PyInstaller --onefile --clean --noconfirm --name "바탕화면정리기" organize_desktop.py

:: 4. 결과 확인
if exist "dist\바탕화면정리기.exe" (
    move /Y "dist\바탕화면정리기.exe" . > nul
    rmdir /S /Q build
    rmdir /S /Q dist
    del /Q "바탕화면정리기.spec"
    
    echo.
    echo ★★★★★★★★★★★★★★★★★★★★★★★★★★★
    echo  [대성공] 복구 및 생성이 완료되었습니다!
    echo  '바탕화면정리기.exe' 파일을 확인하세요.
    echo ★★★★★★★★★★★★★★★★★★★★★★★★★★★
) else (
    echo.
    echo [실패] 여전히 오류가 발생합니다.
    echo 아래 [수동 해결법]을 참고해주세요.
)

pause