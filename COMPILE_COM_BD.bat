@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul 2>&1
color 0B
cls

echo.
echo ============================================================
echo  COMPILADOR ENEM MENTOR v2.0 (COM BANCO DE DADOS)
echo ============================================================
echo.
echo Verificando arquivos...

REM Verificar se banco de dados existe
if not exist "enem_mentor.db" (
    echo.
    echo [AVISO] Banco de dados nao encontrado!
    echo          Criando arquivo vazio...
    echo.
    type nul > enem_mentor.db
)

echo Instalando dependencias...
pip install --upgrade pip pyinstaller groq Pillow >nul 2>&1

REM Limpar builds antigos
if exist build rmdir /s /q build >nul 2>&1
if exist dist rmdir /s /q dist >nul 2>&1
del ENEM_Mentor.spec >nul 2>&1

cls
echo.
echo ============================================================
echo  COMPILANDO ENEM MENTOR EM EXECUTAVEL
echo ============================================================
echo.
echo Incluindo banco de dados e imagens...
echo.

REM Compilar com arquivos adicionais
python -m PyInstaller ^
    --onefile ^
    --windowed ^
    --name ENEM_Mentor ^
    --add-data "enem_mentor.db;." ^
    --add-data "images;images" ^
    main.py

cls
echo.
echo ============================================================

if exist dist\ENEM_Mentor.exe (
    echo  ✓ COMPILACAO CONCLUIDA COM SUCESSO!
    echo ============================================================
    echo.
    echo Arquivo: dist\ENEM_Mentor.exe
    echo.
    echo Conteudo incluido:
    echo   - Codigo Python compilado
    echo   - Banco de dados (enem_mentor.db)
    echo   - Imagens (pasta images)
    echo.
    echo Voce pode:
    echo  1. Double-click para abrir
    echo  2. Copiar para outro local
    echo  3. Enviar para alguem
    echo.
) else (
    echo  ✗ ERRO NA COMPILACAO
    echo ============================================================
    echo.
    echo Verifique os erros acima.
)

echo.
pause
