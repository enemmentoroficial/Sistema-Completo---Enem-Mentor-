import sqlite3
import os

def criar_banco():
    project_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(project_dir, "enem_mentor.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS professores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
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
    """)
    
    cursor.execute("""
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
    """)
    
    cursor.execute("""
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
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chat_historico (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aluno_id INTEGER,
            mensagem TEXT NOT NULL,
            resposta TEXT NOT NULL,
            data TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (aluno_id) REFERENCES alunos(id)
        )
    """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS configuracoes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            chave TEXT UNIQUE NOT NULL,
            valor TEXT NOT NULL
        )
    """)
    
    conn.commit()
    conn.close()
    print("✅ Banco de dados criado com sucesso!")

def adicionar_tabela_faltas():
    """Adiciona tabela de faltas se não existir"""
    project_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(project_dir, "enem_mentor.db")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS faltas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aluno_id INTEGER,
            data DATE DEFAULT CURRENT_DATE,
            quantidade INTEGER DEFAULT 1,
            observacao TEXT,
            FOREIGN KEY (aluno_id) REFERENCES alunos(id)
        )
    """)
    
    conn.commit()
    conn.close()
    print("✅ Tabela de faltas criada!")

if __name__ == "__main__":
    criar_banco()
    adicionar_tabela_faltas()
