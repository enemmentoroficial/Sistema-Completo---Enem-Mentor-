from groq import Groq
from utils.conexao import conectar

client = None

def salvar_api_key(api_key):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT OR REPLACE INTO configuracoes (chave, valor) VALUES ('groq_api_key', ?)", (api_key,))
        conn.commit()
        return True
    except Exception as e:
        print("Erro ao salvar:", e)
        return False
    finally:
        conn.close()

def carregar_api_key():
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT valor FROM configuracoes WHERE chave='groq_api_key'")
        result = cursor.fetchone()
        return result[0] if result else None
    except:
        return None
    finally:
        conn.close()

def configurar_groq():
    global client
    api_key = carregar_api_key()
    if api_key:
        try:
            client = Groq(api_key=api_key.strip())
            return True
        except Exception as e:
            print("Erro ao configurar Groq:", e)
            return False
    return False

def testar_conexao_openai():
    global client
    try:
        if not configurar_groq():
            return False, "API key nao configurada"
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": "teste"}],
            max_tokens=5
        )
        
        return True, "Conexao OK!"
        
    except Exception as e:
        return False, str(e)

def get_client():
    global client
    if client is None:
        configurar_groq()
    return client