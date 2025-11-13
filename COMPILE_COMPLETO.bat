@echo off
setlocal enabledelayedexpansion
chcp 65001 >nul 2>&1
color 0B
cls

echo.
echo ============================================================
echo  COMPILADOR ENEM MENTOR v3.0 (COM SIMULADOS INCLUSOS)
echo ============================================================
echo.

REM Etapa 1: Preencher banco de dados
echo [1/4] Preenchendo banco de dados com simulados...
python preencher_questoes.py
if errorlevel 1 (
    echo.
    echo Erro ao preencher banco de dados!
    pause
    exit /b 1
)

REM Etapa 2: Instalar dependências
echo [2/4] Instalando dependencias...
pip install --upgrade pip pyinstaller groq Pillow >nul 2>&1

REM Etapa 3: Limpar builds antigos
echo [3/4] Limpando compilacoes antigas...
if exist build rmdir /s /q build >nul 2>&1
if exist dist rmdir /s /q dist >nul 2>&1
del ENEM_Mentor.spec >nul 2>&1

cls
echo.
echo ============================================================
echo  COMPILANDO ENEM MENTOR EM EXECUTAVEL
echo ============================================================
echo.
echo Incluindo:
echo   - Banco de dados com 20 questoes (Matematica + Portugues)
echo   - Imagens
echo   - Modulos Python
echo.

REM Etapa 4: Compilar com arquivos adicionais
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
    echo   - Banco de dados com 20 questoes
    echo     * 10 questoes de Matematica
    echo     * 10 questoes de Portugues
    echo   - Imagens (pasta images)
    echo.
    echo Voce pode:
    echo  1. Double-click para abrir e usar
    echo  2. Copiar para outro local
    echo  3. Enviar para alguem
    echo.
    echo PRONTO PARA USAR!
    echo.
) else (
    echo  ✗ ERRO NA COMPILACAO
    echo ============================================================
    echo.
    echo Verifique os erros acima.
)

echo.
pause
