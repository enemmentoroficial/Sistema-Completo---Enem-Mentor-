"""
Script para preencher o banco de dados com os simulados
Executa uma vez para incluir as 10 questões de Matemática e Português
"""

from utils.conexao import conectar
import sys

def preencher_questoes_padrao():
    """Popula o banco de dados com as questões padrão"""
    
    questoes_padrao = {
        "Matemática": [
            {"pergunta": "Um celular custava R$ 2.000,00 e teve um desconto de 15% na promoção. Qual é o novo preço?", 
             "opcao_a": "R$ 1.600,00", "opcao_b": "R$ 1.700,00", "opcao_c": "R$ 1.750,00", "opcao_d": "R$ 1.800,00", "opcao_e": "R$ 1.850,00",
             "resposta_correta": "B", "explicacao": "15% de 2000 = 300 → 2000 − 300 = 1700"},
            
            {"pergunta": "Se 5 impressoras imprimem 500 páginas em 2 horas, quantas páginas 3 impressoras imprimem no mesmo tempo?", 
             "opcao_a": "200", "opcao_b": "250", "opcao_c": "300", "opcao_d": "350", "opcao_e": "400",
             "resposta_correta": "C", "explicacao": "Proporção direta: 3/5 × 500 = 300 páginas"},
            
            {"pergunta": "A média das idades de três irmãos é 20 anos. Dois deles têm 18 e 22 anos. Qual é a idade do terceiro?", 
             "opcao_a": "18", "opcao_b": "20", "opcao_c": "22", "opcao_d": "24", "opcao_e": "26",
             "resposta_correta": "B", "explicacao": "(18 + 22 + x)/3 = 20 → x = 20"},
            
            {"pergunta": "O perímetro de um quadrado é 36 cm. Qual é a área desse quadrado?", 
             "opcao_a": "64 cm²", "opcao_b": "72 cm²", "opcao_c": "81 cm²", "opcao_d": "90 cm²", "opcao_e": "100 cm²",
             "resposta_correta": "C", "explicacao": "Lado = 36/4 = 9 → Área = 9² = 81 cm²"},
            
            {"pergunta": "O custo de produção de uma camiseta é dado por C(x) = 20x + 500, e o preço de venda é 35x. O lucro será zero quando o número de camisetas vendidas for aproximadamente:", 
             "opcao_a": "10", "opcao_b": "20", "opcao_c": "25", "opcao_d": "34", "opcao_e": "35",
             "resposta_correta": "D", "explicacao": "Lucro = 35x − (20x + 500) = 15x − 500 → 0 = 15x − 500 → x ≈ 33,3 ≈ 34"},
            
            {"pergunta": "Numa sequência aritmética, o primeiro termo é 12 e o oitavo termo é 33. Qual é a razão?", 
             "opcao_a": "2", "opcao_b": "3", "opcao_c": "4", "opcao_d": "5", "opcao_e": "6",
             "resposta_correta": "B", "explicacao": "a₈ = 12 + 7r = 33 → 7r = 21 → r = 3"},
            
            {"pergunta": "Uma urna contém 4 bolas vermelhas e 6 azuis. Ao se retirar uma bola ao acaso, qual é a probabilidade de ela ser vermelha?", 
             "opcao_a": "1/6", "opcao_b": "1/3", "opcao_c": "2/5", "opcao_d": "3/5", "opcao_e": "4/10",
             "resposta_correta": "C", "explicacao": "Total = 10 → vermelhas = 4 → 4/10 = 2/5"},
            
            {"pergunta": "Um caixote tem dimensões 40 cm × 30 cm × 25 cm. Qual é o seu volume em litros?", 
             "opcao_a": "25 L", "opcao_b": "30 L", "opcao_c": "40 L", "opcao_d": "50 L", "opcao_e": "60 L",
             "resposta_correta": "B", "explicacao": "40×30×25 = 30.000 cm³ → 1 L = 1.000 cm³ → 30.000/1000 = 30 L"},
            
            {"pergunta": "O número de bactérias em uma cultura dobra a cada 3 horas. Inicialmente há 500 bactérias. Quantas haverá após 9 horas?", 
             "opcao_a": "1000", "opcao_b": "2000", "opcao_c": "4000", "opcao_d": "5000", "opcao_e": "6000",
             "resposta_correta": "C", "explicacao": "9h = 3 períodos → N = 500 × 2³ = 4000"},
            
            {"pergunta": "A equação da reta que passa pelos pontos A(2, 3) e B(6, 7) é:", 
             "opcao_a": "y = x + 1", "opcao_b": "y = x + 2", "opcao_c": "y = x + 3", "opcao_d": "y = 2x + 1", "opcao_e": "y = ½x + 2",
             "resposta_correta": "A", "explicacao": "Inclinação = (7−3)/(6−2) = 1 → y = x + b → 3 = 2 + b → b = 1 → y = x + 1"}
        ],
        
        "Português": [
            {"pergunta": "Texto: 'No trânsito, somos todos responsáveis. Respeitar o pedestre é respeitar a vida.' O objetivo principal do texto é:", 
             "opcao_a": "Informar sobre o número de acidentes.", "opcao_b": "Convencer o leitor a dirigir com mais prudência.", "opcao_c": "Divulgar uma nova lei de trânsito.", "opcao_d": "Relatar uma experiência pessoal.", "opcao_e": "Ensinar como atravessar a rua.",
             "resposta_correta": "B", "explicacao": "É um texto publicitário e persuasivo, que busca mudar comportamentos."},
            
            {"pergunta": "Assinale a alternativa em que todas as palavras estão escritas corretamente:", 
             "opcao_a": "Exceção – Beneficiente – Recem-nascido", "opcao_b": "Exceção – Beneficente – Recém-nascido", "opcao_c": "Excessão – Beneficente – Recém nascido", "opcao_d": "Exceção – Beneficiente – Recém-nascido", "opcao_e": "Excessão – Beneficente – Recém-nascido",
             "resposta_correta": "B", "explicacao": "Exceção – Beneficente – Recém-nascido estão corretas"},
            
            {"pergunta": "Na frase 'Ela sempre fala com calma', a expressão 'com calma' exerce a função de:", 
             "opcao_a": "Sujeito", "opcao_b": "Objeto direto", "opcao_c": "Objeto indireto", "opcao_d": "Adjunto adverbial", "opcao_e": "Predicativo",
             "resposta_correta": "D", "explicacao": "Indica o modo como a ação é realizada."},
            
            {"pergunta": "Na frase 'Ele é um leão quando defende seus filhos', há o uso de:", 
             "opcao_a": "Hipérbole", "opcao_b": "Metáfora", "opcao_c": "Ironia", "opcao_d": "Eufemismo", "opcao_e": "Comparação",
             "resposta_correta": "B", "explicacao": "Substitui uma ideia por outra com sentido figurado."},
            
            {"pergunta": "Texto: 'Mesmo após tantos avanços tecnológicos, ainda precisamos aprender a usar o tempo a nosso favor.' O texto sugere que:", 
             "opcao_a": "O tempo é um recurso infinito.", "opcao_b": "A tecnologia resolve todos os problemas.", "opcao_c": "O uso do tempo continua sendo um desafio.", "opcao_d": "A tecnologia nos faz mais organizados.", "opcao_e": "Devemos usar menos tecnologia.",
             "resposta_correta": "C", "explicacao": "A frase expressa contraste entre progresso e dificuldade humana."},
            
            {"pergunta": "Assinale a frase em que a concordância está correta:", 
             "opcao_a": "Fazem três anos que ele viajou.", "opcao_b": "Houveram muitas reclamações.", "opcao_c": "Deve haver soluções rápidas.", "opcao_d": "Devem haver soluções rápidas.", "opcao_e": "Haviam muitas pessoas na festa.",
             "resposta_correta": "C", "explicacao": "O verbo haver no sentido de existir é impessoal."},
            
            {"pergunta": "Na palavra 'desconfortável', quantos fonemas há:", 
             "opcao_a": "10", "opcao_b": "11", "opcao_c": "12", "opcao_d": "13", "opcao_e": "14",
             "resposta_correta": "C", "explicacao": "des-con-for-tá-vel = 12 fonemas"},
            
            {"pergunta": "O romance 'Dom Casmurro' foi escrito por:", 
             "opcao_a": "Aluísio Azevedo", "opcao_b": "Machado de Assis", "opcao_c": "Cruz e Sousa", "opcao_d": "Raul Pompeia", "opcao_e": "José de Alencar",
             "resposta_correta": "B", "explicacao": "Machado de Assis é o autor de Dom Casmurro."},
            
            {"pergunta": "Qual é o complemento verbal na frase 'O professor entregou a prova aos alunos':", 
             "opcao_a": "O professor", "opcao_b": "a prova", "opcao_c": "aos alunos", "opcao_d": "a prova e aos alunos", "opcao_e": "entregou",
             "resposta_correta": "D", "explicacao": "O verbo 'entregar' é transitivo direto e indireto."},
            
            {"pergunta": "A figura de linguagem predominante no verso 'Meu coração é um balde despejado' é:", 
             "opcao_a": "Comparação", "opcao_b": "Metáfora", "opcao_c": "Metonímia", "opcao_d": "Sinestesia", "opcao_e": "Antítese",
             "resposta_correta": "B", "explicacao": "Há substituição do termo próprio por figurado, característica da metáfora."}
        ]
    }
    
    try:
        conn = conectar()
        cursor = conn.cursor()
        
        # Verificar quantas questões já existem
        cursor.execute("SELECT COUNT(*) FROM questoes WHERE materia IN ('Matemática', 'Português')")
        total_existentes = cursor.fetchone()[0]
        
        if total_existentes >= 20:
            print("✓ Banco de dados já contém as questões (20 ou mais)")
            conn.close()
            return True
        
        # Inserir questões
        total_inseridas = 0
        for materia, questoes in questoes_padrao.items():
            for q in questoes:
                try:
                    cursor.execute("""
                        INSERT INTO questoes 
                        (materia, dificuldade, pergunta, opcao_a, opcao_b, opcao_c, opcao_d, opcao_e, resposta_correta, explicacao, gerado_ia)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0)
                    """, (
                        materia, "média",
                        q['pergunta'],
                        q['opcao_a'], q['opcao_b'], q['opcao_c'], q['opcao_d'], q['opcao_e'],
                        q['resposta_correta'],
                        q['explicacao']
                    ))
                    total_inseridas += 1
                except Exception as e:
                    print(f"Erro ao inserir questão: {e}")
                    continue
        
        conn.commit()
        conn.close()
        
        print(f"✓ {total_inseridas} questões inseridas no banco de dados!")
        return True
        
    except Exception as e:
        print(f"✗ Erro ao preencher banco de dados: {e}")
        return False

if __name__ == "__main__":
    print("Preenchendo banco de dados com questões padrão...")
    sucesso = preencher_questoes_padrao()
    
    if sucesso:
        print("\n✓ Concluído! Suas questões estão prontas.")
    else:
        print("\n✗ Erro ao atualizar banco de dados.")
        sys.exit(1)
