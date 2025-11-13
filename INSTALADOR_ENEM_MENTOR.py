"""
╔══════════════════════════════════════════════════════════════╗
║         ENEM MENTOR - INSTALADOR AUTOMÁTICO                 ║
║                                                              ║
║  Este script cria TODA a estrutura do projeto               ║
║  automaticamente com todos os arquivos!                     ║
║                                                              ║
║  Execute: python INSTALADOR_ENEM_MENTOR.py                  ║
╚══════════════════════════════════════════════════════════════╝
"""

import os
import sys
import subprocess

print("🚀 ENEM MENTOR - INSTALADOR AUTOMÁTICO")
print("=" * 70)
print()

# Criar estrutura de pastas
print("📁 Criando estrutura de pastas...")

if not os.path.exists("utils"):
    os.makedirs("utils")
    print("   ✅ Pasta 'utils' criada")
else:
    print("   ⚠️  Pasta 'utils' já existe")

print()
print("📝 Criando arquivos do projeto...")
print()

# ==================== UTILS/__INIT__.PY ====================
print("   Criando utils/__init__.py...")
with open("utils/__init__.py", "w", encoding="utf-8") as f:
    f.write("# Pacote utils\n")
print("   ✅ utils/__init__.py")

# ==================== UTILS/CONEXAO.PY ====================
print("   Criando utils/conexao.py...")
conexao_code = """import sqlite3

def conectar():
    return sqlite3.connect("enem_mentor.db")
"""
with open("utils/conexao.py", "w", encoding="utf-8") as f:
    f.write(conexao_code)
print("   ✅ utils/conexao.py")

# ==================== BANCO.PY ====================
print("   Criando banco.py...")
banco_code = """import sqlite3

def criar_banco():
    conn = sqlite3.connect("enem_mentor.db")
    cursor = conn.cursor()

    cursor.execute(\"\"\"
        CREATE TABLE IF NOT EXISTS alunos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    \"\"\")

    cursor.execute(\"\"\"
        CREATE TABLE IF NOT EXISTS professores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    \"\"\")

    cursor.execute(\"\"\"
        CREATE TABLE IF NOT EXISTS desempenho ( 
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aluno_id INTEGER,
            materia TEXT,
            acertos INTEGER,
            total INTEGER,
            porcentagem REAL,
            data TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (aluno_id) REFERENCES alunos(id)
        ) 
    \"\"\")
    
    cursor.execute(\"\"\"
        CREATE TABLE IF NOT EXISTS questoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            materia TEXT NOT NULL,
            dificuldade TEXT NOT NULL,
            pergunta TEXT NOT NULL,
            opcao_a TEXT NOT NULL,
            opcao_b TEXT NOT NULL,
            opcao_c TEXT NOT NULL,
            opcao_d TEXT NOT NULL,
            opcao_e TEXT NOT NULL,
            resposta_correta TEXT NOT NULL,
            explicacao TEXT,
            gerado_ia BOOLEAN DEFAULT 0,
            data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    \"\"\")
    
    cursor.execute(\"\"\"
        CREATE TABLE IF NOT EXISTS redacoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aluno_id INTEGER,
            tema TEXT NOT NULL,
            texto TEXT NOT NULL,
            nota INTEGER,
            feedback TEXT,
            competencia1 INTEGER,
            competencia2 INTEGER,
            competencia3 INTEGER,
            competencia4 INTEGER,
            competencia5 INTEGER,
            data_envio TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (aluno_id) REFERENCES alunos(id)
        )
    \"\"\")
    
    cursor.execute(\"\"\"
        CREATE TABLE IF NOT EXISTS chat_historico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aluno_id INTEGER,
            mensagem TEXT NOT NULL,
            resposta TEXT NOT NULL,
            data TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (aluno_id) REFERENCES alunos(id)
        )
    \"\"\")
    
    cursor.execute(\"\"\"
        CREATE TABLE IF NOT EXISTS configuracoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chave TEXT UNIQUE NOT NULL,
            valor TEXT NOT NULL
        )
    \"\"\")
    
    conn.commit()
    conn.close()
    print("✅ Banco de dados criado com sucesso!")

if __name__ == "__main__":
    criar_banco()
"""
with open("banco.py", "w", encoding="utf-8") as f:
    f.write(banco_code)
print("   ✅ banco.py")

# ==================== CONFIG.PY ====================
print("   Criando config.py...")
config_code = """import openai
from utils.conexao import conectar

def salvar_api_key(api_key):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute(\"\"\"
            INSERT OR REPLACE INTO configuracoes (chave, valor) 
            VALUES ('openai_api_key', ?)
        \"\"\", (api_key,))
        conn.commit()
        return True
    except Exception as e:
        print(f"Erro ao salvar API key: {e}")
        return False
    finally:
        conn.close()

def carregar_api_key():
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT valor FROM configuracoes WHERE chave='openai_api_key'")
        result = cursor.fetchone()
        return result[0] if result else None
    except:
        return None
    finally:
        conn.close()

def configurar_openai():
    api_key = carregar_api_key()
    if api_key:
        openai.api_key = api_key
        return True
    return False

def testar_conexao_openai():
    try:
        if not configurar_openai():
            return False, "API key não configurada"
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "teste"}],
            max_tokens=5
        )
        return True, "Conexão OK"
    except Exception as e:
        return False, str(e)
"""
with open("config.py", "w", encoding="utf-8") as f:
    f.write(config_code)
print("   ✅ config.py")

# ==================== REQUIREMENTS.TXT ====================
print("   Criando requirements.txt...")
with open("requirements.txt", "w", encoding="utf-8") as f:
    f.write("openai>=1.0.0\n")
print("   ✅ requirements.txt")

# ==================== MENSAGEM FINAL ====================
print()
print("=" * 70)
print("🎉 ESTRUTURA BÁSICA CRIADA COM SUCESSO!")
print("=" * 70)
print()
print("📦 Instalando dependências...")

try:
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-q", "openai"])
    print("✅ OpenAI instalado!")
except:
    print("⚠️  Erro ao instalar. Execute: pip install openai")

print()
print("💾 Criando banco de dados...")
try:
    import banco
    banco.criar_banco()
except Exception as e:
    print(f"⚠️  Erro: {e}")

print()
print("=" * 70)
print("✅ INSTALAÇÃO CONCLUÍDA!")
print("=" * 70)
print()
print("📋 PRÓXIMOS PASSOS:")
print()
print("1. Abra o VS Code nesta pasta")
print("2. Copie os códigos restantes que vou te mandar")
print("3. Cole em seus respectivos arquivos")
print("4. Execute: python main.py")
print()
print("⚠️  IMPORTANTE: Configure a API OpenAI no programa!")
print()
print("🚀 Boa sorte com seu projeto!")
print("=" * 70)