# Script para compilar ENEM Mentor em executável
# Executar com: powershell -ExecutionPolicy Bypass -File compilar.ps1

$ErrorActionPreference = "Stop"
$WarningPreference = "SilentlyContinue"

Write-Host "============================================" -ForegroundColor Cyan
Write-Host " COMPILANDO ENEM MENTOR EM EXECUTÁVEL" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host ""

# Verificar se main.py existe
if (-not (Test-Path "main.py")) {
    Write-Host "❌ Erro: arquivo main.py não encontrado!" -ForegroundColor Red
    Write-Host "Execute este script na pasta do projeto." -ForegroundColor Red
    exit 1
}

Write-Host "[1/4] Instalando/atualizando PyInstaller..." -ForegroundColor Yellow
pip install --upgrade pyinstaller groq Pillow -q

Write-Host "[2/4] Limpando compilações anteriores..." -ForegroundColor Yellow
Remove-Item -Path "build", "dist", "*.spec" -Recurse -Force -ErrorAction SilentlyContinue

Write-Host "[3/4] Compilando executável (pode levar alguns minutos)..." -ForegroundColor Yellow
python -m PyInstaller --onefile --windowed --name ENEM_Mentor --distpath dist main.py

Write-Host "[4/4] Verificando resultado..." -ForegroundColor Yellow
Start-Sleep -Seconds 2

if (Test-Path "dist/ENEM_Mentor.exe") {
    Write-Host ""
    Write-Host "============================================" -ForegroundColor Green
    Write-Host " ✓ SUCESSO! EXECUTÁVEL CRIADO" -ForegroundColor Green
    Write-Host "============================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "📁 Localização: dist\ENEM_Mentor.exe" -ForegroundColor Cyan
    Write-Host "📊 Tamanho: $(((Get-Item 'dist/ENEM_Mentor.exe').Length/1MB).ToString('F2')) MB" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "✅ Executável pronto para uso!" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "❌ Erro ao compilar! Verifique os erros acima." -ForegroundColor Red
    exit 1
}
