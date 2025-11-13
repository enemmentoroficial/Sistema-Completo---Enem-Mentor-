import json
from config import get_client   

def gerar_questoes(materia, dificuldade, quantidade=5):
    client = get_client()
    if not client:
        return []
    
    prompt = f"""Gere {quantidade} questões de múltipla escolha sobre {materia} para o ENEM brasileiro.
Nível de dificuldade: {dificuldade}

IMPORTANTE: Retorne APENAS um array JSON válido, sem nenhum texto adicional antes ou depois.

[
    {{
        "pergunta": "texto da pergunta completa",
        "opcao_a": "primeira alternativa",
        "opcao_b": "segunda alternativa",
        "opcao_c": "terceira alternativa",
        "opcao_d": "quarta alternativa",
        "opcao_e": "quinta alternativa",
        "resposta_correta": "A",
        "explicacao": "explicação detalhada da resposta"
    }}
]"""
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Você é um especialista em criar questões do ENEM. Retorne sempre JSON válido."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=4000
        )
        
        conteudo = response.choices[0].message.content.strip()
        
        if "```" in conteudo:
            partes = conteudo.split("```")
            for parte in partes:
                if "[" in parte and "]" in parte:
                    conteudo = parte
                    if conteudo.startswith("json"):
                        conteudo = conteudo[4:]
                    break
        
        conteudo = conteudo.strip()
        questoes = json.loads(conteudo)
        return questoes
    except Exception as e:
        print(f"Erro ao gerar questões: {e}")
        if 'conteudo' in locals():
            print(f"Conteúdo recebido: {conteudo[:200]}...")
        return []

def corrigir_redacao(tema, texto):
    client = get_client()
    if not client:
        return None
    
    prompt = f"""Analise esta redação do ENEM brasileiro sobre o tema: "{tema}"

TEXTO DA REDAÇÃO:
{texto}

Avalie seguindo as 5 competências do ENEM (cada uma vale de 0 a 200 pontos):
1. Domínio da escrita formal da língua portuguesa
2. Compreensão da proposta de redação
3. Argumentação e organização das ideias
4. Conhecimento dos mecanismos linguísticos (coesão)
5. Proposta de intervenção

Retorne APENAS um objeto JSON válido:
{{
    "competencia1": 150,
    "competencia2": 170,
    "competencia3": 140,
    "competencia4": 160,
    "competencia5": 180,
    "nota_total": 800,
    "feedback": "Análise detalhada da redação com pontos positivos e o que pode melhorar..."
}}"""
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Você é um corretor especializado em redações do ENEM. Retorne sempre JSON válido."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=2500
        )
        
        conteudo = response.choices[0].message.content.strip()
        
        if "```" in conteudo:
            partes = conteudo.split("```")
            for parte in partes:
                if "{" in parte and "}" in parte:
                    conteudo = parte
                    if conteudo.startswith("json"):
                        conteudo = conteudo[4:]
                    break
        
        conteudo = conteudo.strip()
        resultado = json.loads(conteudo)
        return resultado
    except Exception as e:
        print(f"Erro ao corrigir redação: {e}")
        if 'conteudo' in locals():
            print(f"Conteúdo recebido: {conteudo[:200]}...")
        return None

def chatbot_duvidas(mensagem, historico=[]):
    client = get_client()
    if not client:
        return "Erro: API não configurada"
    
    mensagens = [
        {"role": "system", "content": "Você é um tutor especializado no ENEM brasileiro. Ajude os alunos com dúvidas sobre Matemática, Português, Biologia, Inglês e Geografia de forma clara, objetiva e didática."}
    ]
    
    for item in historico[-10:]:
        mensagens.append({"role": "user", "content": item['mensagem']})
        mensagens.append({"role": "assistant", "content": item['resposta']})
    
    mensagens.append({"role": "user", "content": mensagem})
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=mensagens,
            temperature=0.7,
            max_tokens=600
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Erro chatbot: {e}")
        return "Desculpe, ocorreu um erro. Tente novamente."

def gerar_dica_personalizada(materia, desempenho):
    client = get_client()
    if not client:
        return "Configure a API Groq primeiro."
    
    prompt = f"""Um aluno brasileiro teve {desempenho['acertos']} acertos de {desempenho['total']} questões na matéria de {materia}.

Gere uma dica de estudo motivadora e prática para ajudá-lo a melhorar nessa matéria.
Seja específico sobre o que estudar e como estudar.
Máximo 150 palavras."""
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Você é um mentor educacional especializado no ENEM brasileiro."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=350
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Erro ao gerar dica: {e}")
        return "Continue estudando! Pratique mais questões dessa matéria e revise os conceitos fundamentais."

def gerar_plano_estudos(desempenhos):
    client = get_client()
    if not client:
        return "Configure a API Groq primeiro."
    
    if not desempenhos or desempenhos[0]['materia'] == 'Geral':
        resumo = "O aluno ainda não realizou nenhum simulado."
    else:
        resumo = "\n".join([
            f"- {d['materia']}: {d['acertos']}/{d['total']} questões corretas ({d['porcentagem']:.1f}%)"
            for d in desempenhos
        ])
    
    prompt = f"""Baseado no desempenho de um aluno brasileiro nos simulados do ENEM:

{resumo}

Crie um plano de estudos semanal personalizado para as próximas 2 semanas.
Priorize as matérias com menor desempenho, mas mantenha revisões das outras matérias.
Inclua dicas práticas, recursos de estudo e objetivos claros para cada dia da semana."""
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Você é um especialista em planejamento de estudos para o ENEM brasileiro."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=1200
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"Erro ao gerar plano: {e}")
        return "Não foi possível gerar o plano de estudos no momento. Tente novamente mais tarde."