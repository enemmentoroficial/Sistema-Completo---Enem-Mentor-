from utils.conexao import conectar
from tkinter import messagebox

def cadastrar_gui(nome, email, senha, tipo):
    if not nome or not email or not senha:
        messagebox.showwarning("Atenção", "Preencha todos os campos!")
        return False
    
    conn = conectar()
    cursor = conn.cursor()
    tabela = "alunos" if tipo == "aluno" else "professores"
    
    try:
        cursor.execute(
            f"INSERT INTO {tabela} (nome, email, senha) VALUES (?, ?, ?)",
            (nome, email, senha)
        )
        conn.commit()
        messagebox.showinfo("Sucesso", f"{tipo.capitalize()} cadastrado com sucesso!")
        return True
    except Exception as e:
        if "UNIQUE constraint" in str(e):
            messagebox.showerror("Erro", "Email já cadastrado!")
        else:
            messagebox.showerror("Erro", f"Erro: {e}")
        return False
    finally:
        conn.close()

def login_gui(email, senha, tipo):
    if not email or not senha:
        messagebox.showwarning("Atenção", "Preencha email e senha!")
        return None
    
    conn = conectar()
    cursor = conn.cursor()
    tabela = "alunos" if tipo == "aluno" else "professores"
    
    try:
        cursor.execute(
            f"SELECT id, nome, email FROM {tabela} WHERE email=? AND senha=?",
            (email, senha)
        )
        usuario = cursor.fetchone()
        
        if usuario:
            messagebox.showinfo("Sucesso", f"Bem-vindo, {usuario[1]}!")
            return {'id': usuario[0], 'nome': usuario[1], 'email': usuario[2]}
        else:
            messagebox.showerror("Erro", "Email ou senha incorretos!")
            return None
    except Exception as e:
        messagebox.showerror("Erro", f"Erro no login: {e}")
        print(f"Erro detalhado: {e}")
        return None
    finally:
        conn.close()