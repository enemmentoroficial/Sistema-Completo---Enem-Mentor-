@echo off
echo limpando cache
del /s /q *.pyc >nul 2>&1
for /d /r . %%d in (__pycache__) do @if exist "%%d" rd /s /q "%%d"
echo.
echo iniciando
python -B main.py
pause
