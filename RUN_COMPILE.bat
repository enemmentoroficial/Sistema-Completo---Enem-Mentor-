@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul 2>&1
color 0B
cls

echo.
echo ============================================================
echo  COMPILADOR ENEM MENTOR v1.0
echo ============================================================
echo.
echo Instalando dependencias...

REM Instalar PyInstaller e dependencias
pip install --upgrade pip pyinstaller groq Pillow >nul 2>&1

REM Limpar builds antigos
if exist build rmdir /s /q build >nul 2>&1
if exist dist rmdir /s /q dist >nul 2>&1
del *.spec >nul 2>&1

cls
echo.
echo ============================================================
echo  COMPILANDO ENEM MENTOR EM EXECUTAVEL
echo ============================================================
echo.
echo Isso pode levar alguns minutos...
echo.

REM Compilar
python -m PyInstaller --onefile --windowed --name ENEM_Mentor main.py

cls
echo.
echo ============================================================

if exist dist\ENEM_MENTOR.exe (
    echo  ✓ COMPILACAO CONCLUIDA COM SUCESSO!
    echo ============================================================
    echo.
    echo Arquivo: dist\ENEM_Mentor.exe
    echo Tamanho: ~180 MB
    echo.
    echo Voce pode:
    echo  1. Double-click para abrir
    echo  2. Copiar para outro local
    echo  3. Enviar para alguem
    echo.
) else if exist dist\ENEM_Mentor.exe (
    echo  ✓ COMPILACAO CONCLUIDA COM SUCESSO!
    echo ============================================================
    echo.
    echo Arquivo: dist\ENEM_Mentor.exe
    echo.
) else (
    echo  ✗ ERRO NA COMPILACAO
    echo ============================================================
    echo.
    echo Verifique os erros acima.
)

echo.
pause
