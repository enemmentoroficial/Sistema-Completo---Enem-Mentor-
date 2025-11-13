from utils.conexao import conectar
import tkinter as tk
from tkinter import ttk, messagebox

def salvar_questao_bd(materia, dificuldade, questao_dict):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO questoes (materia, dificuldade, pergunta, opcao_a, opcao_b, 
            opcao_c, opcao_d, opcao_e, resposta_correta, explicacao, gerado_ia)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
        """, (materia, dificuldade, questao_dict['pergunta'], questao_dict['opcao_a'],
              questao_dict['opcao_b'], questao_dict['opcao_c'], questao_dict['opcao_d'],
              questao_dict['opcao_e'], questao_dict['resposta_correta'], 
              questao_dict.get('explicacao', '')))
        conn.commit()
        return True
    except Exception as e:
        print(f"Erro ao salvar questão: {e}")
        return False
    finally:
        conn.close()

def buscar_questoes_bd(materia, quantidade=5):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT pergunta, opcao_a, opcao_b, opcao_c, opcao_d, opcao_e, 
            resposta_correta, explicacao
            FROM questoes WHERE materia=? ORDER BY RANDOM() LIMIT ?
        """, (materia, quantidade))
        
        questoes = []
        for row in cursor.fetchall():
            questoes.append({
                'pergunta': row[0],
                'opcoes': [f"A) {row[1]}", f"B) {row[2]}", f"C) {row[3]}", 
                          f"D) {row[4]}", f"E) {row[5]}"],
                'resposta_correta': row[6],
                'explicacao': row[7] if row[7] else "Sem explicação"
            })
        return questoes
    finally:
        conn.close()

def obter_questoes_padrao(materia):
    questoes = {
        "Matemática": [
            {"pergunta": "Um celular custava R$ 2.000,00 e teve um desconto de 15% na promoção. Qual é o novo preço?", 
             "opcoes": ["A) R$ 1.600,00", "B) R$ 1.700,00", "C) R$ 1.750,00", "D) R$ 1.800,00", "E) R$ 1.850,00"], 
             "resposta_correta": "B", "explicacao": "15% de 2000 = 300 → 2000 − 300 = 1700"},
            {"pergunta": "Se 5 impressoras imprimem 500 páginas em 2 horas, quantas páginas 3 impressoras imprimem no mesmo tempo?", 
             "opcoes": ["A) 200", "B) 250", "C) 300", "D) 350", "E) 400"], 
             "resposta_correta": "C", "explicacao": "Proporção direta: 3/5 × 500 = 300 páginas"},
            {"pergunta": "A média das idades de três irmãos é 20 anos. Dois deles têm 18 e 22 anos. Qual é a idade do terceiro?", 
             "opcoes": ["A) 18", "B) 20", "C) 22", "D) 24", "E) 26"], 
             "resposta_correta": "B", "explicacao": "(18 + 22 + x)/3 = 20 → x = 20"},
            {"pergunta": "O perímetro de um quadrado é 36 cm. Qual é a área desse quadrado?", 
             "opcoes": ["A) 64 cm²", "B) 72 cm²", "C) 81 cm²", "D) 90 cm²", "E) 100 cm²"], 
             "resposta_correta": "C", "explicacao": "Lado = 36/4 = 9 → Área = 9² = 81 cm²"},
            {"pergunta": "O custo de produção de uma camiseta é dado por C(x) = 20x + 500, e o preço de venda é 35x. O lucro será zero quando o número de camisetas vendidas for aproximadamente:", 
             "opcoes": ["A) 10", "B) 20", "C) 25", "D) 34", "E) 35"], 
             "resposta_correta": "D", "explicacao": "Lucro = 35x − (20x + 500) = 15x − 500 → 0 = 15x − 500 → x ≈ 33,3 ≈ 34"},
            {"pergunta": "Numa sequência aritmética, o primeiro termo é 12 e o oitavo termo é 33. Qual é a razão?", 
             "opcoes": ["A) 2", "B) 3", "C) 4", "D) 5", "E) 6"], 
             "resposta_correta": "B", "explicacao": "a₈ = 12 + 7r = 33 → 7r = 21 → r = 3"},
            {"pergunta": "Uma urna contém 4 bolas vermelhas e 6 azuis. Ao se retirar uma bola ao acaso, qual é a probabilidade de ela ser vermelha?", 
             "opcoes": ["A) 1/6", "B) 1/3", "C) 2/5", "D) 3/5", "E) 4/10"], 
             "resposta_correta": "C", "explicacao": "Total = 10 → vermelhas = 4 → 4/10 = 2/5"},
            {"pergunta": "Um caixote tem dimensões 40 cm × 30 cm × 25 cm. Qual é o seu volume em litros?", 
             "opcoes": ["A) 25 L", "B) 30 L", "C) 40 L", "D) 50 L", "E) 60 L"], 
             "resposta_correta": "B", "explicacao": "40×30×25 = 30.000 cm³ → 1 L = 1.000 cm³ → 30.000/1000 = 30 L"},
            {"pergunta": "O número de bactérias em uma cultura dobra a cada 3 horas. Inicialmente há 500 bactérias. Quantas haverá após 9 horas?", 
             "opcoes": ["A) 1000", "B) 2000", "C) 4000", "D) 5000", "E) 6000"], 
             "resposta_correta": "C", "explicacao": "9h = 3 períodos → N = 500 × 2³ = 4000"},
            {"pergunta": "A equação da reta que passa pelos pontos A(2, 3) e B(6, 7) é:", 
             "opcoes": ["A) y = x + 1", "B) y = x + 2", "C) y = x + 3", "D) y = 2x + 1", "E) y = ½x + 2"], 
             "resposta_correta": "A", "explicacao": "Inclinação = (7−3)/(6−2) = 1 → y = x + b → 3 = 2 + b → b = 1 → y = x + 1"}
        ],
        "Português": [
            {"pergunta": "Texto: 'No trânsito, somos todos responsáveis. Respeitar o pedestre é respeitar a vida.' O objetivo principal do texto é:", 
             "opcoes": ["A) Informar sobre o número de acidentes.", "B) Convencer o leitor a dirigir com mais prudência.", "C) Divulgar uma nova lei de trânsito.", "D) Relatar uma experiência pessoal.", "E) Ensinar como atravessar a rua."], 
             "resposta_correta": "B", "explicacao": "É um texto publicitário e persuasivo, que busca mudar comportamentos."},
            {"pergunta": "Assinale a alternativa em que todas as palavras estão escritas corretamente:", 
             "opcoes": ["A) Exceção – Beneficiente – Recem-nascido", "B) Exceção – Beneficente – Recém-nascido", "C) Excessão – Beneficente – Recém nascido", "D) Exceção – Beneficiente – Recém-nascido", "E) Excessão – Beneficente – Recém-nascido"], 
             "resposta_correta": "B", "explicacao": "Exceção – Beneficente – Recém-nascido estão corretas"},
            {"pergunta": "Na frase 'Ela sempre fala com calma', a expressão 'com calma' exerce a função de:", 
             "opcoes": ["A) Sujeito", "B) Objeto direto", "C) Objeto indireto", "D) Adjunto adverbial", "E) Predicativo"], 
             "resposta_correta": "D", "explicacao": "Indica o modo como a ação é realizada."},
            {"pergunta": "Na frase 'Ele é um leão quando defende seus filhos', há o uso de:", 
             "opcoes": ["A) Hipérbole", "B) Metáfora", "C) Ironia", "D) Eufemismo", "E) Comparação"], 
             "resposta_correta": "B", "explicacao": "Substitui uma ideia por outra com sentido figurado."},
            {"pergunta": "Texto: 'Mesmo após tantos avanços tecnológicos, ainda precisamos aprender a usar o tempo a nosso favor.' O texto sugere que:", 
             "opcoes": ["A) O tempo é um recurso infinito.", "B) A tecnologia resolve todos os problemas.", "C) O uso do tempo continua sendo um desafio.", "D) A tecnologia nos faz mais organizados.", "E) Devemos usar menos tecnologia."], 
             "resposta_correta": "C", "explicacao": "A frase expressa contraste entre progresso e dificuldade humana."},
            {"pergunta": "Assinale a frase em que a concordância está correta:", 
             "opcoes": ["A) Fazem três anos que ele viajou.", "B) Houveram muitas reclamações.", "C) Deve haver soluções rápidas.", "D) Devem haver soluções rápidas.", "E) Haviam muitas pessoas na festa."], 
             "resposta_correta": "C", "explicacao": "O verbo haver no sentido de existir é impessoal."},
            {"pergunta": "Assinale a alternativa em que o uso da crase está correto:", 
             "opcoes": ["A) Entregou o presente à ela.", "B) Chegou à noite cansado.", "C) Refere-se à aquele assunto.", "D) Voltou à casa dos pais.", "E) Assistiu à o filme."], 
             "resposta_correta": "B", "explicacao": "Usa-se crase antes de palavras femininas determinadas."},
            {"pergunta": "Na frase 'Ele tem um coração de pedra', o sentido da expressão é:", 
             "opcoes": ["A) Literal – ele possui um problema cardíaco.", "B) Denotativo – descreve uma característica física.", "C) Conotativo – indica frieza e falta de emoção.", "D) Conotativo – indica coragem e força.", "E) Denotativo – refere-se à rigidez do coração."], 
             "resposta_correta": "C", "explicacao": "Conotativo – indica frieza e falta de emoção."},
            {"pergunta": "Texto: 'Não perca esta oportunidade! Inscreva-se agora no curso e transforme sua carreira.' Predomina nesse texto a função:", 
             "opcoes": ["A) Poética", "B) Emotiva", "C) Referencial", "D) Conativa", "E) Metalinguística"], 
             "resposta_correta": "D", "explicacao": "Direciona-se ao leitor, com intenção de convencer e induzir ação."},
            {"pergunta": "Trecho: 'E o menino olhava o mar como quem olha um mistério que o chama, mas não se explica.' O trecho sugere principalmente:", 
             "opcoes": ["A) Curiosidade e contemplação.", "B) Medo e rejeição.", "C) Tristeza e solidão.", "D) Alegria e entusiasmo.", "E) Cansaço e indiferença."], 
             "resposta_correta": "A", "explicacao": "O olhar do menino expressa admiração e interesse, não ação nem medo"}
        ],
        "Biologia": [
            {"pergunta": "Durante a respiração celular, a glicose é degradada para obtenção de energia. Qual é o produto final da respiração aeróbica?", 
             "opcoes": ["A) Álcool etílico e CO₂", "B) Ácido lático", "C) CO₂ e H₂O", "D) ATP e ácido pirúvico", "E) Oxigênio e glicose"], 
             "resposta_correta": "C", "explicacao": "A respiração aeróbica produz CO₂ e H₂O como produtos finais"},
            {"pergunta": "Os cloroplastos são organelas encontradas apenas em células vegetais e têm como função principal:", 
             "opcoes": ["A) Produzir proteínas", "B) Realizar a fotossíntese", "C) Armazenar lipídios", "D) Promover a digestão celular", "E) Controlar o transporte de íons"], 
             "resposta_correta": "B", "explicacao": "Os cloroplastos realizam a fotossíntese nas células vegetais"},
            {"pergunta": "Qual das opções abaixo contém apenas reinos formados por organismos unicelulares?", 
             "opcoes": ["A) Fungi e Plantae", "B) Monera e Protista", "C) Animalia e Fungi", "D) Protista e Plantae", "E) Monera e Animalia"], 
             "resposta_correta": "B", "explicacao": "Monera e Protista são reinos com organismos predominantemente unicelulares"},
            {"pergunta": "O sistema circulatório humano é responsável por transportar diversas substâncias. O sangue arterial que sai do coração em direção ao corpo é rico em:", 
             "opcoes": ["A) Oxigênio", "B) Glicose", "C) Gás carbônico", "D) Plaquetas", "E) Linfócitos"], 
             "resposta_correta": "A", "explicacao": "O sangue arterial que sai do coração é rico em oxigênio"},
            {"pergunta": "O material genético de um vírus é formado por:", 
             "opcoes": ["A) Apenas DNA", "B) Apenas RNA", "C) DNA ou RNA", "D) DNA e RNA simultaneamente", "E) Nenhum material genético"], 
             "resposta_correta": "C", "explicacao": "Vírus podem ter DNA ou RNA como material genético, mas não ambos simultaneamente"},
            {"pergunta": "A digestão de proteínas se inicia no:", 
             "opcoes": ["A) Estômago", "B) Boca", "C) Esôfago", "D) Fígado", "E) Intestino grosso"], 
             "resposta_correta": "A", "explicacao": "A digestão de proteínas começa no estômago pela ação da pepsina"},
            {"pergunta": "Em um ecossistema, os decompositores são fundamentais porque:", 
             "opcoes": ["A) Controlam a reprodução das presas", "B) Reutilizam energia solar", "C) Devolvem nutrientes ao meio ambiente", "D) Produzem oxigênio para os animais", "E) Consomem os produtores"], 
             "resposta_correta": "C", "explicacao": "Decompositores devolvem nutrientes ao meio ambiente através da decomposição"},
            {"pergunta": "Durante a meiose, ocorre o fenômeno de crossing-over. Sua principal importância evolutiva é:", 
             "opcoes": ["A) Duplicar o número de cromossomos", "B) Aumentar a variabilidade genética", "C) Reduzir mutações gênicas", "D) Garantir a reprodução assexuada", "E) Eliminar genes recessivos"], 
             "resposta_correta": "B", "explicacao": "O crossing-over aumenta a variabilidade genética através da recombinação"},
            {"pergunta": "A fotossíntese e a respiração celular são processos complementares. A principal relação entre elas é que:", 
             "opcoes": ["A) Ambas consomem oxigênio e produzem CO₂", "B) Ambas produzem energia química e liberam calor", "C) Os produtos de uma são os reagentes da outra", "D) Ocorrem apenas em plantas", "E) Produzem a mesma quantidade de energia"], 
             "resposta_correta": "C", "explicacao": "Os produtos da fotossíntese são os reagentes da respiração e vice-versa"},
            {"pergunta": "Em uma população de insetos, o uso constante de inseticida levou ao surgimento de indivíduos resistentes. Esse fenômeno é um exemplo de:", 
             "opcoes": ["A) Mutação induzida pelo ambiente", "B) Seleção natural", "C) Deriva genética", "D) Adaptação voluntária", "E) Fluxo gênico"], 
             "resposta_correta": "B", "explicacao": "A seleção natural favorece indivíduos resistentes em ambientes com pressão seletiva"}
        ],
        "Inglês": [
            {"pergunta": "The word 'cheap' means:", 
             "opcoes": ["A) Expensive", "B) Large", "C) Inexpensive", "D) Beautiful", "E) Hard"], 
             "resposta_correta": "C", "explicacao": "Cheap significa barato, o oposto de expensive"},
            {"pergunta": "Text: 'Please, turn off your cell phone before the movie starts.' What is the purpose of the text?", 
             "opcoes": ["A) To advertise a movie", "B) To warn people not to use phones", "C) To teach how to use a phone", "D) To sell phone accessories", "E) To explain how movies are made"], 
             "resposta_correta": "B", "explicacao": "É um aviso de comportamento para não usar celular"},
            {"pergunta": "Choose the correct sentence:", 
             "opcoes": ["A) He are my friend", "B) They is students", "C) She am a teacher", "D) I am happy", "E) You is beautiful"], 
             "resposta_correta": "D", "explicacao": "I am happy é a forma correta do verbo to be"},
            {"pergunta": "Complete: 'This is my book, and that is _.'", 
             "opcoes": ["A) you", "B) your", "C) yours", "D) his", "E) her"], 
             "resposta_correta": "C", "explicacao": "Yours é o pronome possessivo correto"},
            {"pergunta": "Text: 'Regular exercise can improve your mood and help you sleep better.' According to the text, physical activity:", 
             "opcoes": ["A) Makes you tired all the time", "B) Is only good for losing weight", "C) Can make you feel happier and sleep better", "D) Has no effect on sleep", "E) Is harmful to mental health"], 
             "resposta_correta": "C", "explicacao": "O texto afirma que exercício melhora humor e sono"},
            {"pergunta": "Choose the correct sentence:", 
             "opcoes": ["A) She play the guitar now", "B) She is play the guitar now", "C) She are playing the guitar now", "D) She is playing the guitar now", "E) She playing the guitar now"], 
             "resposta_correta": "D", "explicacao": "She is playing é a forma correta do Present Continuous"},
            {"pergunta": "Sign: 'No food or drinks allowed inside the library.' What does this sign mean?", 
             "opcoes": ["A) You can eat and drink in the library", "B) You can only drink water inside", "C) Food and drinks are forbidden inside", "D) Only employees can eat there", "E) It's a restaurant"], 
             "resposta_correta": "C", "explicacao": "O aviso proíbe comida e bebida dentro da biblioteca"},
            {"pergunta": "Complete: 'She stayed home _ it was raining.'", 
             "opcoes": ["A) and", "B) because", "C) but", "D) or", "E) so"], 
             "resposta_correta": "B", "explicacao": "Because indica causa: ela ficou em casa porque estava chovendo"},
            {"pergunta": "Text: 'Success is not the key to happiness. Happiness is the key to success. If you love what you are doing, you will be successful.' What is the main idea?", 
             "opcoes": ["A) Happiness depends on success", "B) Money brings happiness", "C) Success only matters in work", "D) Loving what you do leads to success", "E) Happiness and success are not related"], 
             "resposta_correta": "D", "explicacao": "O texto diz que fazer o que ama leva ao sucesso"},
            {"pergunta": "Text: 'Social media can connect people across the world, but it can also make them feel more alone.' According to the text, social media:", 
             "opcoes": ["A) Has only positive effects", "B) Always causes loneliness", "C) Can have both positive and negative effects", "D) Is useless for communication", "E) Makes people happier"], 
             "resposta_correta": "C", "explicacao": "O texto mostra que redes sociais têm efeitos positivos e negativos"}
        ],
        "Geografia": [
            {"pergunta": "O movimento de rotação da Terra é responsável por:", 
             "opcoes": ["A) As estações do ano", "B) As marés", "C) A sucessão dos dias e das noites", "D) As fases da Lua", "E) O movimento das placas tectônicas"], 
             "resposta_correta": "C", "explicacao": "A rotação causa a sucessão dos dias e das noites"},
            {"pergunta": "O clima predominante na região Nordeste semiárida do Brasil é:", 
             "opcoes": ["A) Tropical úmido", "B) Subtropical", "C) Semiárido", "D) Equatorial", "E) Mediterrâneo"], 
             "resposta_correta": "C", "explicacao": "Clima semiárido predomina no sertão"},
            {"pergunta": "A Amazônia é importante para o equilíbrio ambiental do planeta porque:", 
             "opcoes": ["A) É a maior produtora mundial de petróleo", "B) Atua como reguladora do clima e armazena carbono", "C) É a principal região industrial do Brasil", "D) Está localizada em clima desértico", "E) Possui baixa biodiversidade"], 
             "resposta_correta": "B", "explicacao": "A Amazônia regula o clima e armazena carbono"},
            {"pergunta": "A globalização é um processo caracterizado por:", 
             "opcoes": ["A) Redução do comércio internacional", "B) Isolamento político e econômico dos países", "C) Integração econômica, cultural e tecnológica entre nações", "D) Aumento das barreiras alfandegárias", "E) Enfraquecimento das comunicações"], 
             "resposta_correta": "C", "explicacao": "Globalização integra países economicamente e culturalmente"},
            {"pergunta": "O agronegócio brasileiro é fortemente baseado:", 
             "opcoes": ["A) Na agricultura de subsistência", "B) No extrativismo vegetal", "C) Na produção mecanizada para exportação", "D) Na pecuária de pequeno porte", "E) Na agricultura familiar"], 
             "resposta_correta": "C", "explicacao": "Agronegócio foca na produção mecanizada para exportação"},
            {"pergunta": "As placas tectônicas são grandes blocos da crosta terrestre que se movem lentamente. Esse movimento é responsável por:", 
             "opcoes": ["A) Formação de desertos", "B) Vulcões e terremotos", "C) Mudanças climáticas", "D) Rotação da Terra", "E) Erosão fluvial"], 
             "resposta_correta": "B", "explicacao": "O movimento das placas causa vulcões e terremotos"},
            {"pergunta": "O termo urbanização refere-se:", 
             "opcoes": ["A) Ao aumento da população rural", "B) À migração do campo para a cidade", "C) Ao crescimento das áreas agrícolas", "D) À industrialização do campo", "E) À construção de áreas de lazer"], 
             "resposta_correta": "B", "explicacao": "Urbanização é a migração do campo para a cidade"},
            {"pergunta": "O desmatamento da Amazônia pode afetar diretamente o regime de chuvas no Brasil porque:", 
             "opcoes": ["A) A vegetação amazônica não interfere no ciclo da água", "B) As árvores absorvem oxigênio e liberam CO₂", "C) A floresta contribui para a umidade atmosférica e formação de chuvas", "D) As chuvas tropicais vêm apenas do oceano", "E) O desmatamento aumenta a evaporação"], 
             "resposta_correta": "C", "explicacao": "A floresta amazônica contribui para formação de chuvas"},
            {"pergunta": "A expressão países emergentes se refere a:", 
             "opcoes": ["A) Nações que dependem exclusivamente da agricultura", "B) Economias altamente industrializadas e estáveis", "C) Países em rápido crescimento econômico e industrial, mas com desigualdades sociais", "D) Regiões de baixo desenvolvimento econômico", "E) Países que não participam do comércio internacional"], 
             "resposta_correta": "C", "explicacao": "Países emergentes têm crescimento rápido mas com desigualdades"},
            {"pergunta": "O processo de desertificação ocorre principalmente devido a:", 
             "opcoes": ["A) Elevada umidade do solo", "B) Uso sustentável das terras", "C) Desmatamento e práticas agrícolas inadequadas", "D) Aumento das chuvas tropicais", "E) Reflorestamento em larga escala"], 
             "resposta_correta": "C", "explicacao": "Desertificação é causada por desmatamento e práticas inadequadas"}
        ],
        "Espanhol": [
            {"pergunta": "Leia: 'Mi casa está cerca del mar y todos los días escucho las olas.' A palavra 'cerca' significa:", 
             "opcoes": ["A) Longe", "B) Perto", "C) Dentro", "D) Embaixo", "E) Atrás"], 
             "resposta_correta": "B", "explicacao": "Cerca significa perto em espanhol"},
            {"pergunta": "Em espanhol, o verbo 'tener' significa:", 
             "opcoes": ["A) Comer", "B) Estar", "C) Ter", "D) Fazer", "E) Ir"], 
             "resposta_correta": "C", "explicacao": "Tener significa ter"},
            {"pergunta": "Qual das opções apresenta um falso cognato?", 
             "opcoes": ["A) Biblioteca - Biblioteca", "B) Ropa - Roupa", "C) Embarazada - Grávida", "D) Exito - Sucesso", "E) Actual - Atual"], 
             "resposta_correta": "C", "explicacao": "Embarazada significa grávida, não embaraçada (falso cognato)"},
            {"pergunta": "Leia: 'Si quieres cambiar el mundo, empieza por ti mismo.' A melhor tradução é:", 
             "opcoes": ["A) Se quiser mudar o mundo, comece por você mesmo", "B) Se quiser mudar o mundo, peça ajuda aos outros", "C) Quando mudar o mundo, pense em si mesmo", "D) Se mudar o mundo, mude os outros", "E) Se mudar o mundo, será melhor para todos"], 
             "resposta_correta": "A", "explicacao": "A tradução correta é: se quiser mudar o mundo, comece por você mesmo"},
            {"pergunta": "A forma verbal 'fui' em espanhol pode corresponder em português a:", 
             "opcoes": ["A) Eu fui / Eu era", "B) Eu ia", "C) Eu fui / Eu estive", "D) Eu estava", "E) Eu tinha ido"], 
             "resposta_correta": "C", "explicacao": "Fui pode significar eu fui ou eu estive"},
            {"pergunta": "Leia: 'No tengo nada que perder y mucho que ganar.' O autor quer dizer que:", 
             "opcoes": ["A) Ele está em dúvida sobre o que fazer", "B) Ele não quer arriscar nada", "C) Ele não tem riscos e pode obter vantagens", "D) Ele prefere não agir", "E) Ele teme perder tudo"], 
             "resposta_correta": "C", "explicacao": "Não tem nada a perder e muito a ganhar"},
            {"pergunta": "Em espanhol, '¿Qué hora es?' significa:", 
             "opcoes": ["A) Onde você está?", "B) Que dia é hoje?", "C) Que horas são?", "D) Como você está?", "E) Que tempo faz?"], 
             "resposta_correta": "C", "explicacao": "Qué hora es significa que horas são"},
            {"pergunta": "Leia: 'La educación no cambia el mundo, cambia a las personas que van a cambiar el mundo.' O sentido central é:", 
             "opcoes": ["A) A educação é inútil para mudar o mundo", "B) Somente os governos podem mudar o mundo", "C) A educação transforma as pessoas, que transformam o mundo", "D) As pessoas não mudam por meio da educação", "E) A mudança depende apenas de ações políticas"], 
             "resposta_correta": "C", "explicacao": "A educação transforma as pessoas que vão transformar o mundo"},
            {"pergunta": "No espanhol, o uso do pronome 'se' na frase 'Se vende casa' indica:", 
             "opcoes": ["A) Reflexão", "B) Passividade / impessoalidade", "C) Ênfase", "D) Repetição", "E) Condição"], 
             "resposta_correta": "B", "explicacao": "Se vende indica passividade ou impessoalidade"},
            {"pergunta": "Leia: 'Aunque el camino sea difícil, nunca dejes de avanzar.' O termo 'Aunque' tem o mesmo valor de:", 
             "opcoes": ["A) Quando", "B) Mesmo que", "C) Porque", "D) Logo que", "E) Já que"], 
             "resposta_correta": "B", "explicacao": "Aunque significa mesmo que ou embora"}
        ],
        "Filosofia": [
            {"pergunta": "Segundo Sócrates, o verdadeiro conhecimento nasce de:", 
             "opcoes": ["A) Experiências sensoriais", "B) Questionar a si mesmo e aos outros", "C) Aceitar a opinião da maioria", "D) Ler muitos livros", "E) Acreditar sem duvidar"], 
             "resposta_correta": "B", "explicacao": "Sócrates defendia o método dialético de questionar para alcançar conhecimento"},
            {"pergunta": "Para Platão, o mundo sensível (aquele que percebemos pelos sentidos):", 
             "opcoes": ["A) É a verdadeira realidade", "B) É uma ilusão imperfeita do mundo das ideias", "C) É mais importante que o mundo das ideias", "D) Deve ser negado totalmente", "E) É idêntico ao mundo inteligível"], 
             "resposta_correta": "B", "explicacao": "Platão acreditava que o mundo sensível é uma cópia imperfeita do mundo das ideias"},
            {"pergunta": "Aristóteles acreditava que a felicidade humana está relacionada:", 
             "opcoes": ["A) À riqueza e poder", "B) À satisfação dos desejos", "C) À prática da virtude e equilíbrio racional", "D) Ao isolamento da sociedade", "E) À contemplação da natureza apenas"], 
             "resposta_correta": "C", "explicacao": "Para Aristóteles, a felicidade vem da prática da virtude e do meio-termo"},
            {"pergunta": "Maquiavel rompe com a filosofia moral tradicional ao defender que:", 
             "opcoes": ["A) A política deve seguir princípios religiosos", "B) O governante deve agir sempre de forma justa", "C) Os fins podem justificar os meios para manter o poder", "D) O povo deve ser governado por filósofos", "E) A moral é superior à política"], 
             "resposta_correta": "C", "explicacao": "Maquiavel separou política de moral, defendendo pragmatismo no poder"},
            {"pergunta": "Para René Descartes, o ponto de partida do conhecimento é:", 
             "opcoes": ["A) A fé", "B) A dúvida metódica", "C) A tradição", "D) A experiência coletiva", "E) A emoção"], 
             "resposta_correta": "B", "explicacao": "Descartes usou a dúvida metódica como fundamento do conhecimento"},
            {"pergunta": "Kant afirmava que uma ação só tem valor moral se for:", 
             "opcoes": ["A) Motivada por interesses pessoais", "B) Resultado da busca pela felicidade", "C) Realizada por dever e conforme a razão", "D) Inspirada por emoções", "E) Aprovada pela sociedade"], 
             "resposta_correta": "C", "explicacao": "Kant defendia o imperativo categórico: agir por dever racional"},
            {"pergunta": "Nietzsche criticava a moral tradicional porque:", 
             "opcoes": ["A) Ela fortalecia o homem criador", "B) Reprimia os instintos e a vontade de poder", "C) Era baseada em leis científicas", "D) Promovia a liberdade total", "E) Valorizava o corpo e os sentidos"], 
             "resposta_correta": "B", "explicacao": "Nietzsche via a moral tradicional como repressora dos instintos vitais"},
            {"pergunta": "Karl Marx considera que a alienação do trabalhador ocorre quando:", 
             "opcoes": ["A) Ele domina os meios de produção", "B) Ele se identifica com o produto de seu trabalho", "C) O trabalho é separado do sentido humano e vira mercadoria", "D) Ele trabalha de forma autônoma", "E) A divisão do trabalho é abolida"], 
             "resposta_correta": "C", "explicacao": "Marx via a alienação no capitalismo onde o trabalho perde sentido humano"},
            {"pergunta": "Hannah Arendt entende que o 'mal banal' ocorre quando:", 
             "opcoes": ["A) Há ódio e crueldade intencionais", "B) As pessoas agem sem pensar criticamente sobre seus atos", "C) A violência é justificada pela religião", "D) O Estado é democrático", "E) O indivíduo busca o bem comum"], 
             "resposta_correta": "B", "explicacao": "O mal banal é a ausência de pensamento crítico sobre as próprias ações"},
            {"pergunta": "Para Jean-Paul Sartre, a liberdade humana é:", 
             "opcoes": ["A) Determinada por Deus", "B) Uma ilusão causada pela sociedade", "C) Total, e o homem é responsável por suas escolhas", "D) Limitada pela biologia", "E) Algo que depende do destino"], 
             "resposta_correta": "C", "explicacao": "Sartre defendia a liberdade total e a responsabilidade existencial"}
        ],
        "Sociologia": [
            {"pergunta": "Sociologia é a ciência que estuda:", 
             "opcoes": ["A) O comportamento individual", "B) As relações sociais e a organização da sociedade", "C) Os fenômenos naturais", "D) A mente humana", "E) A linguagem"], 
             "resposta_correta": "B", "explicacao": "Sociologia estuda as relações sociais e a estrutura da sociedade"},
            {"pergunta": "Segundo Émile Durkheim, o 'fato social' é:", 
             "opcoes": ["A) Uma ação individual", "B) Uma conduta livre de regras", "C) Algo coletivo, coercitivo e externo ao indivíduo", "D) Um fenômeno psicológico", "E) Um comportamento biológico"], 
             "resposta_correta": "C", "explicacao": "Fato social para Durkheim é coletivo, coercitivo e externo ao indivíduo"},
            {"pergunta": "Para Karl Marx, a história da humanidade é marcada pela:", 
             "opcoes": ["A) Cooperação entre as classes", "B) Luta de classes", "C) Igualdade social", "D) Concorrência livre", "E) Harmonia entre capital e trabalho"], 
             "resposta_correta": "B", "explicacao": "Marx via a luta de classes como motor da história"},
            {"pergunta": "Max Weber explica que o capitalismo moderno foi influenciado pela:", 
             "opcoes": ["A) Ética protestante do trabalho e da disciplina", "B) Moral cristã da pobreza", "C) Economia socialista", "D) Cultura oriental", "E) Filosofia aristotélica"], 
             "resposta_correta": "A", "explicacao": "Weber relacionou capitalismo à ética protestante do trabalho"},
            {"pergunta": "A estratificação social pode ser definida como:", 
             "opcoes": ["A) A igualdade de renda entre os grupos", "B) A divisão da sociedade em camadas com diferentes níveis de poder e prestígio", "C) A falta de mobilidade social", "D) O desaparecimento das classes", "E) A anarquia social"], 
             "resposta_correta": "B", "explicacao": "Estratificação é a divisão da sociedade em camadas hierárquicas"},
            {"pergunta": "A cultura de massa é produzida principalmente por:", 
             "opcoes": ["A) Comunidades tradicionais", "B) Instituições religiosas", "C) Indústrias culturais e meios de comunicação", "D) Movimentos indígenas", "E) Centros acadêmicos"], 
             "resposta_correta": "C", "explicacao": "Cultura de massa é produzida pela indústria cultural e mídia"},
            {"pergunta": "O processo de socialização tem como objetivo:", 
             "opcoes": ["A) Ensinar o indivíduo a viver isolado", "B) Inserir o indivíduo nas normas e valores da sociedade", "C) Reforçar o individualismo", "D) Eliminar as diferenças culturais", "E) Impedir a comunicação"], 
             "resposta_correta": "B", "explicacao": "Socialização insere o indivíduo nas normas e valores sociais"},
            {"pergunta": "Segundo Pierre Bourdieu, o habitus é:", 
             "opcoes": ["A) A soma das leis do Estado", "B) O conjunto de disposições e comportamentos aprendidos pela vivência social", "C) A força física de um grupo", "D) O instinto biológico de sobrevivência", "E) A ideologia de classe dominante"], 
             "resposta_correta": "B", "explicacao": "Habitus são disposições e comportamentos internalizados socialmente"},
            {"pergunta": "Michel Foucault analisou que o poder moderno se exerce principalmente através:", 
             "opcoes": ["A) Da repressão direta", "B) Da vigilância e do controle dos corpos", "C) Da violência física", "D) Da religião", "E) Da censura estatal"], 
             "resposta_correta": "B", "explicacao": "Foucault estudou o poder disciplinar através da vigilância e controle"},
            {"pergunta": "O conceito de anomia, em Durkheim, refere-se a:", 
             "opcoes": ["A) Ordem social estável", "B) Falta de normas e desorganização social", "C) Solidariedade mecânica", "D) Autoritarismo político", "E) Cooperação moral"], 
             "resposta_correta": "B", "explicacao": "Anomia é a ausência de normas e desorganização social"}
        ],
        "História": [
            {"pergunta": "O evento que marcou o fim da Idade Média e o início da Idade Moderna foi:", 
             "opcoes": ["A) A Revolução Francesa", "B) A Queda de Constantinopla (1453)", "C) A Descoberta da América", "D) A Reforma Protestante", "E) A Guerra dos Cem Anos"], 
             "resposta_correta": "B", "explicacao": "A Queda de Constantinopla em 1453 marca o fim da Idade Média"},
            {"pergunta": "O Iluminismo foi um movimento que defendia:", 
             "opcoes": ["A) O poder absoluto dos reis", "B) A fé como base do conhecimento", "C) A razão, a liberdade e o progresso humano", "D) A censura e o controle da Igreja", "E) O feudalismo"], 
             "resposta_correta": "C", "explicacao": "O Iluminismo valorizava a razão, liberdade e progresso"},
            {"pergunta": "A Independência do Brasil (1822) foi proclamada por:", 
             "opcoes": ["A) D. Pedro II", "B) D. Pedro I", "C) José Bonifácio", "D) Tiradentes", "E) Marechal Deodoro"], 
             "resposta_correta": "B", "explicacao": "D. Pedro I proclamou a Independência às margens do Ipiranga"},
            {"pergunta": "O mercantilismo praticado pelas monarquias europeias tinha como principal objetivo:", 
             "opcoes": ["A) Estimular o livre comércio", "B) Aumentar o poder do Estado e o acúmulo de metais preciosos", "C) Garantir igualdade entre as colônias", "D) Reduzir impostos internos", "E) Impedir o tráfico marítimo"], 
             "resposta_correta": "B", "explicacao": "Mercantilismo visava acumular riquezas e fortalecer o Estado"},
            {"pergunta": "A Revolução Industrial começou na Inglaterra no século XVIII e foi marcada por:", 
             "opcoes": ["A) A substituição do trabalho artesanal pela produção mecanizada", "B) A volta ao campo", "C) O aumento do poder da nobreza", "D) O uso do vapor apenas em transportes", "E) A criação de sindicatos rurais"], 
             "resposta_correta": "A", "explicacao": "A Revolução Industrial trouxe a mecanização da produção"},
            {"pergunta": "O Período Vargas (1930-1945) no Brasil foi caracterizado por:", 
             "opcoes": ["A) Governo liberal e descentralizado", "B) Foco em reformas agrárias", "C) Centralização política e incentivo à industrialização", "D) Domínio das oligarquias rurais", "E) Abertura total à economia estrangeira"], 
             "resposta_correta": "C", "explicacao": "Era Vargas foi marcada por centralização e industrialização"},
            {"pergunta": "Durante a Ditadura Militar (1964-1985), uma das principais formas de resistência foi:", 
             "opcoes": ["A) O retorno da monarquia", "B) A censura à imprensa", "C) A criação de movimentos estudantis e artísticos", "D) A repressão política", "E) O Ato Institucional nº 5"], 
             "resposta_correta": "C", "explicacao": "Movimentos estudantis e artísticos resistiram à ditadura"},
            {"pergunta": "A Revolução Francesa (1789) marcou o fim do Antigo Regime e teve como lema:", 
             "opcoes": ["A) Fé, Família e Tradição", "B) Liberdade, Igualdade e Fraternidade", "C) Ordem e Progresso", "D) Deus, Pátria e Rei", "E) Paz e Trabalho"], 
             "resposta_correta": "B", "explicacao": "Liberdade, Igualdade e Fraternidade foi o lema da Revolução Francesa"},
            {"pergunta": "O movimento da Revolta dos Malês (1835), ocorrido na Bahia, foi liderado por:", 
             "opcoes": ["A) Escravizados de origem islâmica", "B) Comerciantes europeus", "C) Fazendeiros locais", "D) Militares brasileiros", "E) Estudantes da elite"], 
             "resposta_correta": "A", "explicacao": "A Revolta dos Malês foi liderada por escravizados muçulmanos"},
            {"pergunta": "A Guerra Fria (1947-1991) foi um período de:", 
             "opcoes": ["A) Conflito direto entre EUA e URSS", "B) Competição ideológica, política e tecnológica entre EUA e URSS", "C) Aliança militar entre as duas potências", "D) Expansão colonial conjunta", "E) Guerra nuclear declarada"], 
             "resposta_correta": "B", "explicacao": "Guerra Fria foi marcada por disputa ideológica sem conflito direto"}
        ],
        "Física": [
            {"pergunta": "A unidade de medida da força no Sistema Internacional é:", 
             "opcoes": ["A) Watt (W)", "B) Newton (N)", "C) Joule (J)", "D) Ampère (A)", "E) Pascal (Pa)"], 
             "resposta_correta": "B", "explicacao": "Newton (N) é a unidade de força no SI"},
            {"pergunta": "A Lei da Inércia, de Newton, afirma que:", 
             "opcoes": ["A) Todo corpo em repouso tende a permanecer em repouso, e em movimento, em movimento", "B) A força é proporcional à massa e à aceleração", "C) Para toda ação há uma reação de mesma intensidade e sentido oposto", "D) A energia nunca se conserva", "E) O atrito é desprezível"], 
             "resposta_correta": "A", "explicacao": "A Primeira Lei de Newton é a Lei da Inércia"},
            {"pergunta": "A energia potencial gravitacional de um corpo depende de:", 
             "opcoes": ["A) Massa e temperatura", "B) Massa e altura", "C) Altura e tempo", "D) Velocidade e aceleração", "E) Massa e volume"], 
             "resposta_correta": "B", "explicacao": "Energia potencial gravitacional depende de massa e altura"},
            {"pergunta": "Um corpo de massa 2 kg se move com velocidade constante de 3 m/s. Qual é sua energia cinética? (E = ½mv²)", 
             "opcoes": ["A) 3 J", "B) 9 J", "C) 6 J", "D) 12 J", "E) 18 J"], 
             "resposta_correta": "B", "explicacao": "E = ½ × 2 × 3² = ½ × 2 × 9 = 9 J"},
            {"pergunta": "A potência elétrica é calculada pela expressão:", 
             "opcoes": ["A) P = V × I", "B) P = R / I", "C) P = V / R", "D) P = I² / R", "E) P = 1 / V"], 
             "resposta_correta": "A", "explicacao": "Potência elétrica é P = V × I (tensão vezes corrente)"},
            {"pergunta": "Um circuito possui uma resistência de 10 Ω e é percorrido por uma corrente de 2 A. Qual é a tensão aplicada?", 
             "opcoes": ["A) 5 V", "B) 10 V", "C) 15 V", "D) 20 V", "E) 25 V"], 
             "resposta_correta": "D", "explicacao": "Pela Lei de Ohm: V = R × I = 10 × 2 = 20 V"},
            {"pergunta": "Quando um corpo é lançado verticalmente para cima, no ponto mais alto sua:", 
             "opcoes": ["A) Energia cinética é máxima", "B) Aceleração é zero", "C) Energia potencial é máxima", "D) Velocidade é máxima", "E) Energia total é mínima"], 
             "resposta_correta": "C", "explicacao": "No ponto mais alto, a energia potencial é máxima"},
            {"pergunta": "Um carro parte do repouso e atinge 20 m/s em 5 s. Qual é sua aceleração média?", 
             "opcoes": ["A) 2 m/s²", "B) 3 m/s²", "C) 4 m/s²", "D) 5 m/s²", "E) 10 m/s²"], 
             "resposta_correta": "C", "explicacao": "a = Δv/Δt = 20/5 = 4 m/s²"},
            {"pergunta": "No fenômeno da reflexão da luz, o ângulo de incidência é:", 
             "opcoes": ["A) Sempre menor que o de reflexão", "B) Sempre maior que o de reflexão", "C) Igual ao ângulo de reflexão", "D) Nulo", "E) Aleatório"], 
             "resposta_correta": "C", "explicacao": "Na reflexão, ângulo de incidência = ângulo de reflexão"},
            {"pergunta": "Um transformador ideal tem 100 espiras no primário e 200 no secundário. Se a tensão de entrada é 110 V, a de saída será:", 
             "opcoes": ["A) 55 V", "B) 110 V", "C) 220 V", "D) 330 V", "E) 440 V"], 
             "resposta_correta": "C", "explicacao": "V₂/V₁ = N₂/N₁ → V₂ = 110 × (200/100) = 220 V"}
        ]
    }
    return questoes.get(materia, [])

def aplicar_simulado_gui(root, aluno_id, materia, callback_voltar):
    """Aplica simulado com interface gráfica"""
    
    questoes = buscar_questoes_bd(materia, 5)
    
    if not questoes:
        questoes = obter_questoes_padrao(materia)
    
    if not questoes:
        messagebox.showerror("Erro", f"Nenhuma questão disponível para {materia}")
        callback_voltar()
        return
    
    for widget in root.winfo_children():
        widget.destroy()
    
    questao_atual = [0]
    respostas = []
    
    main_frame = ttk.Frame(root)
    main_frame.pack(expand=True, fill='both', padx=30, pady=30)
    
    titulo_label = ttk.Label(main_frame, text=f"📝 Simulado de {materia}", 
                            font=('Arial', 20, 'bold'), foreground='#e94560')
    titulo_label.pack(pady=20)
    
    progress_label = ttk.Label(main_frame, text="", font=('Arial', 12))
    progress_label.pack(pady=10)
    
    questao_frame = ttk.Frame(main_frame, padding=20)
    questao_frame.pack(fill='both', expand=True)
    
    pergunta_label = ttk.Label(questao_frame, text="", font=('Arial', 13), 
                               wraplength=800, justify='left')
    pergunta_label.pack(pady=20)
    
    opcoes_frame = ttk.Frame(questao_frame)
    opcoes_frame.pack(pady=20)
    
    var_resposta = tk.StringVar()
    
    def mostrar_questao():
        if questao_atual[0] < len(questoes):
            q = questoes[questao_atual[0]]
            progress_label.config(text=f"Questão {questao_atual[0] + 1} de {len(questoes)}")
            pergunta_label.config(text=q['pergunta'])
            
            for widget in opcoes_frame.winfo_children():
                widget.destroy()
            
            var_resposta.set("")
            
            for opcao in q['opcoes']:
                letra = opcao[0]
                ttk.Radiobutton(opcoes_frame, text=opcao, variable=var_resposta, 
                               value=letra, style='TRadiobutton').pack(anchor='w', pady=5)
        else:
            finalizar_simulado()
    
    def proxima_questao():
        resposta = var_resposta.get()
        
        if not resposta:
            messagebox.showwarning("Atenção", "Selecione uma resposta!")
            return
        
        respostas.append(resposta)
        questao_atual[0] += 1
        mostrar_questao()
    
    def finalizar_simulado():
        acertos = 0
        
        for i, resposta in enumerate(respostas):
            if resposta == questoes[i]['resposta_correta']:
                acertos += 1
        
        total = len(questoes)
        porcentagem = (acertos / total) * 100
        
        conn = conectar()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                INSERT INTO desempenho (aluno_id, materia, acertos, total, porcentagem)
                VALUES (?, ?, ?, ?, ?)
            """, (aluno_id, materia, acertos, total, porcentagem))
            conn.commit()
        except Exception as e:
            print(f"Erro ao salvar desempenho: {e}")
        finally:
            conn.close()
        
        for widget in root.winfo_children():
            widget.destroy()
        
        result_frame = ttk.Frame(root)
        result_frame.pack(expand=True, fill='both', padx=30, pady=30)
        
        ttk.Label(result_frame, text="🎯 Resultado do Simulado", 
                 font=('Arial', 24, 'bold'), foreground='#e94560').pack(pady=20)
        
        resumo_card = ttk.Frame(result_frame, padding=20)
        resumo_card.pack(pady=10)
        
        ttk.Label(resumo_card, text=f"Matéria: {materia}", font=('Arial', 14)).pack(pady=5)
        ttk.Label(resumo_card, text=f"Acertos: {acertos}/{total}", font=('Arial', 14)).pack(pady=5)
        ttk.Label(resumo_card, text=f"Nota: {porcentagem:.1f}%", 
                 font=('Arial', 18, 'bold'), foreground='#e94560').pack(pady=15)
        
        msg = "🎉 Excelente!" if porcentagem >= 70 else "👍 Bom trabalho!" if porcentagem >= 50 else "💪 Continue estudando!"
        ttk.Label(resumo_card, text=msg, font=('Arial', 12)).pack(pady=10)
        
        ttk.Label(result_frame, text="📋 Detalhamento das Questões", 
                 font=('Arial', 16, 'bold')).pack(pady=20)
        
        canvas = tk.Canvas(result_frame, bg="#1a1a2e", highlightthickness=0, height=300)
        scrollbar = ttk.Scrollbar(result_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        for i, questao in enumerate(questoes):
            resposta_aluno = respostas[i]
            resposta_correta = questao['resposta_correta']
            acertou = resposta_aluno == resposta_correta
            
            questao_card = ttk.Frame(scrollable_frame, padding=10, relief='solid')
            questao_card.pack(fill='x', pady=5, padx=10)
            
            status = "✅ CORRETO" if acertou else "❌ ERRADO"
            cor = "#00C851" if acertou else "#ff4444"
            
            ttk.Label(questao_card, text=f"Questão {i+1}: {status}", 
                     font=('Arial', 12, 'bold'), foreground=cor).pack(anchor='w')
            
            ttk.Label(questao_card, text=f"Pergunta: {questao['pergunta'][:100]}...", 
                     font=('Arial', 10)).pack(anchor='w', pady=5)
            
            ttk.Label(questao_card, text=f"Sua resposta: {resposta_aluno}", 
                     font=('Arial', 10)).pack(anchor='w')
            
            ttk.Label(questao_card, text=f"Resposta correta: {resposta_correta}", 
                     font=('Arial', 10, 'bold'), foreground='#00C851').pack(anchor='w')
            
            if 'explicacao' in questao and questao['explicacao']:
                ttk.Label(questao_card, text=f"💡 {questao['explicacao']}", 
                         font=('Arial', 9), wraplength=700).pack(anchor='w', pady=5)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        ttk.Button(result_frame, text="✅ Voltar ao Menu", 
                  command=callback_voltar).pack(pady=20)
    
    btn_frame = ttk.Frame(main_frame)
    btn_frame.pack(pady=20)
    
    ttk.Button(btn_frame, text="➡️ Próxima", command=proxima_questao).pack(side='left', padx=5)
    ttk.Button(btn_frame, text="❌ Cancelar", command=callback_voltar).pack(side='left', padx=5)
    
    mostrar_questao()

def listar_desempenho(aluno_id):
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute("""
            SELECT materia, acertos, total, porcentagem, data
            FROM desempenho WHERE aluno_id=? ORDER BY data DESC
        """, (aluno_id,))
        return [{'materia': r[0], 'acertos': r[1], 'total': r[2], 
                'porcentagem': r[3], 'data': r[4]} for r in cursor.fetchall()]
    finally:
        conn.close()