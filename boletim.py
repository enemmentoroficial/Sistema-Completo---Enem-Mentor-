from utils.conexao import conectar
from datetime import datetime

def gerar_boletim(aluno_id):
    """Gera boletim completo do aluno"""
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("SELECT nome, email FROM alunos WHERE id=?", (aluno_id,))
    aluno = cursor.fetchone()
    
    if not aluno:
        conn.close()
        return None
    
    cursor.execute("""
        SELECT materia, acertos, total, porcentagem, data
        FROM desempenho
        WHERE aluno_id=?
        ORDER BY data DESC
    """, (aluno_id,))
    simulados = cursor.fetchall()
    
    cursor.execute("""
        SELECT tema, nota, competencia1, competencia2, competencia3, 
               competencia4, competencia5, data_envio
        FROM redacoes
        WHERE aluno_id=?
        ORDER BY data_envio DESC
    """, (aluno_id,))
    redacoes = cursor.fetchall()
    
    conn.close()
    
    materias_dict = {}
    for sim in simulados:
        materia = sim[0]
        if materia not in materias_dict:
            materias_dict[materia] = {
                'total_acertos': 0,
                'total_questoes': 0,
                'tentativas': 0,
                'historico': []
            }
        materias_dict[materia]['total_acertos'] += sim[1]
        materias_dict[materia]['total_questoes'] += sim[2]
        materias_dict[materia]['tentativas'] += 1
        materias_dict[materia]['historico'].append({
            'acertos': sim[1],
            'total': sim[2],
            'porcentagem': sim[3],
            'data': sim[4]
        })
    
    media_redacoes = 0
    if redacoes:
        notas_validas = [r[1] for r in redacoes if r[1]]
        if notas_validas:
            media_redacoes = sum(notas_validas) / len(notas_validas)
    
    if materias_dict:
        total_acertos = sum([m['total_acertos'] for m in materias_dict.values()])
        total_questoes = sum([m['total_questoes'] for m in materias_dict.values()])
        media_geral = (total_acertos / total_questoes * 100) if total_questoes > 0 else 0
    else:
        media_geral = 0
    
    boletim = {
        'aluno': {
            'nome': aluno[0],
            'email': aluno[1]
        },
        'materias': materias_dict,
        'redacoes': [
            {
                'tema': r[0],
                'nota': r[1],
                'competencias': {
                    'c1': r[2], 
                    'c2': r[3], 
                    'c3': r[4], 
                    'c4': r[5], 
                    'c5': r[6]
                },
                'data': r[7]
            } for r in redacoes
        ],
        'resumo': {
            'media_geral': media_geral,
            'media_redacoes': media_redacoes,
            'total_simulados': len(simulados),
            'total_redacoes': len(redacoes)
        }
    }
    
    return boletim

def calcular_situacao(media):
    """Calcula situação do aluno baseado na média"""
    if media >= 70:
        return "APROVADO", "#00C851"  # Verde
    elif media >= 50:
        return "RECUPERAÇÃO", "#ffbb33"  # Amarelo
    else:
        return "NECESSITA MELHORAR", "#ff4444"  # Vermelho

def formatar_boletim_texto(boletim):
    """Formata boletim em texto para exportação"""
    if not boletim:
        return "Boletim não encontrado"
    
    texto = "=" * 80 + "\n"
    texto += "📋 BOLETIM ESCOLAR - ENEM MENTOR\n"
    texto += "=" * 80 + "\n\n"
    
    texto += f"👤 Aluno: {boletim['aluno']['nome']}\n"
    texto += f"📧 Email: {boletim['aluno']['email']}\n"
    texto += f"📅 Data: {datetime.now().strftime('%d/%m/%Y %H:%M')}\n\n"
    
    texto += "=" * 80 + "\n"
    texto += "📝 DESEMPENHO NOS SIMULADOS\n"
    texto += "=" * 80 + "\n\n"
    
    if boletim['materias']:
        for materia, dados in boletim['materias'].items():
            media = (dados['total_acertos'] / dados['total_questoes']) * 100
            situacao, _ = calcular_situacao(media)
            
            texto += f"📚 {materia}\n"
            texto += f"   Tentativas: {dados['tentativas']}\n"
            texto += f"   Acertos: {dados['total_acertos']}/{dados['total_questoes']}\n"
            texto += f"   Média: {media:.1f}%\n"
            texto += f"   Situação: {situacao}\n\n"
    else:
        texto += "   Nenhum simulado realizado ainda.\n\n"
    
    texto += "=" * 80 + "\n"
    texto += "📄 DESEMPENHO NAS REDAÇÕES\n"
    texto += "=" * 80 + "\n\n"
    
    if boletim['redacoes']:
        for i, red in enumerate(boletim['redacoes'], 1):
            texto += f"✍️ Redação {i}: {red['tema']}\n"
            texto += f"   Nota: {red['nota']}/1000\n"
            texto += f"   Competências: C1={red['competencias']['c1']} | "
            texto += f"C2={red['competencias']['c2']} | C3={red['competencias']['c3']} | "
            texto += f"C4={red['competencias']['c4']} | C5={red['competencias']['c5']}\n\n"
    else:
        texto += "   Nenhuma redação corrigida ainda.\n\n"
    
    texto += "=" * 80 + "\n"
    texto += "📊 RESUMO GERAL\n"
    texto += "=" * 80 + "\n\n"
    
    texto += f"🎯 Média Geral dos Simulados: {boletim['resumo']['media_geral']:.1f}%\n"
    
    if boletim['resumo']['total_redacoes'] > 0:
        texto += f"📝 Média das Redações: {boletim['resumo']['media_redacoes']:.1f}/1000\n"
    
    texto += f"📚 Total de Simulados: {boletim['resumo']['total_simulados']}\n"
    texto += f"✍️ Total de Redações: {boletim['resumo']['total_redacoes']}\n\n"
    
    situacao_geral, _ = calcular_situacao(boletim['resumo']['media_geral'])
    texto += f"🏆 Situação Geral: {situacao_geral}\n\n"
    
    texto += "=" * 80 + "\n"
    texto += "🎓 ENEM MENTOR - Sistema de Preparação para o ENEM\n"
    texto += "=" * 80 + "\n"
    
    return texto

if __name__ == "__main__":
    boletim = gerar_boletim(1)
    if boletim:
        print(formatar_boletim_texto(boletim))
    else:
        print("Aluno não encontrado")