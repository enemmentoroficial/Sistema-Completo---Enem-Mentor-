@echo off
chcp 65001 >nul
cls
echo ============================================
echo  COMPILANDO ENEM MENTOR EM EXECUTÁVEL
echo ============================================
echo.

REM Verificar se está na pasta correta
if not exist "main.py" (
    echo Erro: arquivo main.py não encontrado!
    echo Execute este script na pasta do projeto.
    pause
    exit /b 1
)

REM Instalar dependências se necessário
echo [1/3] Instalando dependências...
pip install --upgrade pip >nul 2>&1
pip install pyinstaller groq Pillow >nul 2>&1

REM Limpar builds anteriores
if exist "build" (
    echo [2/3] Limpando builds anteriores...
    rmdir /s /q build >nul 2>&1
)
if exist "dist" (
    rmdir /s /q dist >nul 2>&1
)
del *.spec >nul 2>&1

REM Compilar o executável
echo [3/3] Compilando executável (isso pode levar alguns minutos)...
python -m PyInstaller --onefile --windowed --name ENEM_Mentor --distpath dist main.py

REM Verificar se foi bem-sucedido
if exist "dist\ENEM_Mentor.exe" (
    echo.
    echo ============================================
    echo  ✓ SUCESSO! EXECUTÁVEL CRIADO
    echo ============================================
    echo.
    echo Localização: dist\ENEM_Mentor.exe
    echo.
    echo Copiar o arquivo para usar em outro local.
    pause
) else (
    echo.
    echo ✗ Erro ao compilar!
    pause
    exit /b 1
)
