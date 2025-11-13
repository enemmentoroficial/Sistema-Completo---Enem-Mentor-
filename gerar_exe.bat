@echo off
echo ========================================
echo   ENEM MENTOR - Gerador de Executavel
echo ========================================
echo.

echo [1/3] Instalando PyInstaller...
python -m pip install pyinstaller
echo.

echo [2/3] Gerando executavel...
pyinstaller --noconfirm --onedir --windowed --icon=images/icon-enem-mentor.jpeg --name=EnemMentor --add-data "images;images" --add-data "*.py;." --add-data "utils;utils" --collect-all groq main.py
echo.

echo [3/3] Processo concluido!
echo.
echo O executavel esta em: dist\EnemMentor\EnemMentor.exe
echo.
echo IMPORTANTE: Copie a pasta dist\EnemMentor completa!
echo.
pause
