#!/usr/bin/env python3
"""
Script para compilar ENEM Mentor em executável
Uso: python compilar_exe.py
"""

import os
import sys
import shutil
import subprocess
import time
from pathlib import Path

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    clear_screen()
    print("=" * 50)
    print(" COMPILANDO ENEM MENTOR EM EXECUTÁVEL")
    print("=" * 50)
    print()

    # Verificar se main.py existe
    if not Path("main.py").exists():
        print("❌ Erro: arquivo main.py não encontrado!")
        print("   Execute este script na pasta do projeto.")
        sys.exit(1)

    try:
        # Passo 1: Instalar/atualizar PyInstaller
        print("[1/4] Instalando/atualizando PyInstaller...")
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "--upgrade", 
             "pyinstaller", "groq", "Pillow", "-q"],
            check=True
        )
        print("      ✓ PyInstaller instalado")
        print()

        # Passo 2: Limpar compilações anteriores
        print("[2/4] Limpando compilações anteriores...")
        for folder in ["build", "dist"]:
            if Path(folder).exists():
                shutil.rmtree(folder)
                print(f"      ✓ Pasta {folder} removida")
        
        # Remover specs
        for spec in Path(".").glob("*.spec"):
            spec.unlink()
        print()

        # Passo 3: Compilar executável
        print("[3/4] Compilando executável (pode levar alguns minutos)...")
        print("      Aguarde...")
        
        result = subprocess.run(
            [sys.executable, "-m", "PyInstaller", 
             "--onefile", "--windowed", 
             "--name", "ENEM_Mentor",
             "--distpath", "dist",
             "main.py"],
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            print("❌ Erro durante compilação!")
            print(result.stderr)
            sys.exit(1)
        
        print("      ✓ Compilação concluída")
        print()

        # Passo 4: Verificar resultado
        print("[4/4] Verificando resultado...")
        time.sleep(1)

        exe_path = Path("dist/ENEM_Mentor.exe")
        if exe_path.exists():
            size_mb = exe_path.stat().st_size / (1024 * 1024)
            print()
            print("=" * 50)
            print(" ✅ SUCESSO! EXECUTÁVEL CRIADO")
            print("=" * 50)
            print()
            print(f"📁 Localização: {exe_path}")
            print(f"📊 Tamanho: {size_mb:.2f} MB")
            print()
            print("✅ Executável pronto para uso!")
            print()
            print("Você pode:")
            print("  • Executar: double-click no arquivo")
            print("  • Copiar: para usar em outro computador")
            print("  • Distribuir: como um programa normal")
            print()
            return 0
        else:
            print("❌ Erro: executável não foi criado!")
            sys.exit(1)

    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        sys.exit(1)

if __name__ == "__main__":
    sys.exit(main())
