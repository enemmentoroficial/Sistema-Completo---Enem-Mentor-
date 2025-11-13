# Sistema-Completo---Enem-Mentor-
# 🧠 ENEM Mentor v2.0

<div align="center">

![ENEM Mentor Logo](https://img.shields.io/badge/ENEM-MENTOR-red?style=for-the-badge&logo=brain&logoColor=white)

**Sistema Inteligente de Preparação para o ENEM com Inteligência Artificial**

[![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![C](https://img.shields.io/badge/C-Standard-00599C?style=flat-square&logo=c&logoColor=white)](https://www.cprogramming.com/)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-yellow?style=flat-square)](https://docs.python.org/3/library/tkinter.html)
[![SQLite](https://img.shields.io/badge/Database-SQLite3-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

[Visão Geral](#-visão-geral) •
[Funcionalidades](#-funcionalidades) •
[Tecnologias](#-tecnologias) •
[Instalação](#-instalação) •
[Uso](#-como-usar) •
[Equipe](#-equipe)

</div>

---

## 📋 Visão Geral

O **ENEM Mentor** é um sistema desktop completo desenvolvido para auxiliar estudantes na preparação para o Exame Nacional do Ensino Médio (ENEM). Utilizando **Inteligência Artificial** através da API Groq, o sistema oferece uma experiência personalizada de estudos com simulados, correção de redações, geração de questões e acompanhamento de desempenho.

### 🎯 Objetivo

Fornecer uma plataforma completa e gratuita que une tecnologia de ponta com educação, permitindo que estudantes e professores tenham acesso a ferramentas modernas de preparação para o ENEM.

---

## ✨ Funcionalidades

### 👨‍🎓 Para Alunos

- **📝 Simulados Interativos**
  - 10 matérias disponíveis (Matemática, Português, Biologia, Geografia, Física, Química, Inglês, Espanhol, Filosofia, Sociologia)
  - Questões de múltipla escolha
  - Sistema de pontuação e feedback imediato

- **🤖 Gerador de Questões com IA**
  - Crie questões personalizadas por matéria
  - 3 níveis de dificuldade (Fácil, Média, Difícil)
  - Explicações detalhadas para cada resposta

- **📄 Corretor de Redações com IA**
  - Avaliação automática seguindo critérios do ENEM
  - Análise das 5 competências (0-200 pontos cada)
  - Feedback detalhado com pontos fortes e melhorias
  - Nota total de 0 a 1000 pontos

- **💬 Chatbot Inteligente**
  - Assistente virtual 24/7 para tirar dúvidas
  - Suporte para todas as matérias do ENEM
  - Respostas contextualizadas e didáticas

- **📊 Dashboard de Desempenho**
  - Visualização de estatísticas por matéria
  - Gráficos de evolução
  - Identificação de pontos fracos
  - Dicas personalizadas com IA

- **📋 Boletim Virtual**
  - Histórico completo de simulados e redações
  - Média geral e situação acadêmica
  - Exportação para arquivo TXT
  - Visualização de faltas (quando divulgadas)

### 👨‍🏫 Para Professores

- **📊 Gerenciamento de Alunos**
  - Visualização completa de todos os alunos cadastrados
  - Acesso individual ao desempenho de cada estudante

- **✏️ Controle de Notas**
  - Edição de notas de simulados
  - Adição de notas manuais (provas físicas, trabalhos)
  - Histórico completo de avaliações

- **📅 Controle de Presença**
  - Registro de faltas com data e observações
  - Divulgação controlada de faltas para alunos
  - Relatórios de frequência

- **📈 Estatísticas do Sistema**
  - Total de alunos cadastrados
  - Simulados realizados
  - Redações corrigidas
  - Questões geradas por IA

### 🧮 Calculadora Científica

- Implementada em **linguagem C**
- Operações: soma, subtração, multiplicação, divisão, potência, raiz quadrada, porcentagem e fatorial
- Interface via linha de comando

---

## 🛠️ Tecnologias

### Linguagens

- **Python 3.8+** - Linguagem principal do sistema
- **C** - Calculadora científica

### Bibliotecas Python

- **Tkinter** - Interface gráfica (GUI)
- **SQLite3** - Banco de dados local
- **Requests** - Comunicação com API Groq
- **JSON** - Manipulação de dados
- **DateTime** - Controle de datas e horários

### APIs Externas

- **Groq API** - Inteligência Artificial (gratuita)
  - Modelo: `llama-3.3-70b-versatile`
  - Geração de questões
  - Correção de redações
  - Chatbot inteligente

### Banco de Dados

- **SQLite3** - Banco de dados relacional local
  - Tabelas: usuários, simulados, questões, redações, notas, faltas
  - Armazenamento seguro e eficiente

---

## 📦 Instalação

### Requisitos do Sistema

- **Sistema Operacional:** Windows 10/11 (64 bits)
- **Memória RAM:** 4 GB mínimo
- **Espaço em Disco:** 200 MB livres
- **Internet:** Conexão ativa (para funcionalidades de IA)

### Opção 1: Executável (Recomendado)

1. Baixe o arquivo `ENEM_Mentor_v2.0.zip`
2. Extraia para uma pasta de sua preferência
3. Execute `ENEM_Mentor.exe`
4. **Pronto!** Não requer instalação de Python ou bibliotecas

### Opção 2: Código Fonte

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/enem-mentor.git
cd enem-mentor

# Instale as dependências
pip install -r requirements.txt

# Execute o sistema
python main.py
```

### Compilando a Calculadora (C)

```bash
# No diretório da calculadora
gcc calculadora.c -o calculadora.exe -lm
```

---

## 🚀 Como Usar

### 1. Primeiro Acesso

1. Execute o sistema
2. Clique em **"Cadastrar Aluno"** ou **"Cadastrar Professor"**
3. Preencha seus dados (nome, email, senha)
4. Retorne à tela de login

### 2. Configurar API Groq (Obrigatório para IA)

1. Acesse [console.groq.com](https://console.groq.com/)
2. Crie uma conta gratuita
3. Gere uma API Key
4. No sistema, clique em **"⚙️ Configurar API Groq"**
5. Cole sua chave e teste a conexão

### 3. Fazer Login

1. Digite seu email e senha
2. Clique em **"Login Aluno"** ou **"Login Professor"**
3. Acesse o menu principal

### 4. Começar a Estudar (Alunos)

- **Simulados:** Escolha uma matéria e pratique
- **Questões IA:** Gere questões personalizadas
- **Redação:** Escreva e receba correção automática
- **Chatbot:** Tire dúvidas em tempo real
- **Desempenho:** Acompanhe sua evolução
- **Boletim:** Visualize seu histórico completo

### 5. Gerenciar Alunos (Professores)

- **Acessar alunos:** Visualize a lista completa
- **Editar notas:** Modifique notas de simulados
- **Adicionar notas:** Registre avaliações manuais
- **Registrar faltas:** Controle de presença
- **Estatísticas:** Visão geral do sistema

---

## 📂 Estrutura do Projeto

```
enem-mentor/
├── main.py                 # Arquivo principal do sistema
├── calculadora.c           # Calculadora científica em C
├── calculadora.exe         # Calculadora compilada
├── enem_mentor.db         # Banco de dados (criado automaticamente)
├── api_config.txt         # Configuração da API Groq
├── requirements.txt       # Dependências Python
├── README.md             # Este arquivo
├── Manual_Usuario.pdf    # Manual completo do usuário
└── screenshots/          # Capturas de tela do sistema
    ├── login.png
    ├── menu_aluno.png
    ├── simulado.png
    └── dashboard.png
```

---

## 👥 Equipe

Projeto desenvolvido por estudantes para a disciplina de Sistemas de Informação:

| Nome | RA |
|------|-----|
| **Gustavo Alves O. de Oliveira** | R4651I9 |
| **João Pedro Ramos de Souza** | G82IGH9 |
| **Kauê Brendo Martins Santos** | H7212L |
| **Matheus Severiano Alves** | H597CE3 |

---

## 📸 Screenshots

<div align="center">

### Tela de Login
![Login](screenshots/login.png)

### Menu Principal do Aluno
![Menu Aluno](screenshots/menu_aluno.png)

### Simulado em Andamento
![Simulado](screenshots/simulado.png)

### Dashboard de Desempenho
![Dashboard](screenshots/dashboard.png)

</div>

---

## 🐛 Problemas Conhecidos

- O executável pode ser bloqueado pelo Windows Defender (falso positivo)
  - **Solução:** Clique em "Mais informações" → "Executar assim mesmo"

- Erro ao gerar questões com IA
  - **Solução:** Verifique se a API Groq está configurada corretamente

---

## 🔮 Próximas Atualizações

- [ ] Modo escuro/claro
- [ ] Sistema de ranking entre alunos
- [ ] Exportação de relatórios em PDF
- [ ] Gráficos mais detalhados de evolução
- [ ] Suporte para múltiplas turmas
- [ ] Aplicativo mobile (Android/iOS)

---

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 📞 Suporte

Para dúvidas, sugestões ou problemas:

- 📧 Email: suporte@enemmentor.com
- 📖 [Manual do Usuário](Manual_Usuario.pdf)
- 🐛 [Reportar Bug](https://github.com/seu-usuario/enem-mentor/issues)

---

## 🙏 Agradecimentos

- **Groq** - Por disponibilizar API gratuita de IA
- **Python Software Foundation** - Pela linguagem Python
- **SQLite** - Pelo banco de dados leve e eficiente
- **Tkinter** - Pela biblioteca de interface gráfica

---

<div align="center">

**🎓 Desenvolvido com 💙 para ajudar estudantes a alcançarem seus objetivos no ENEM!**

[![GitHub Stars](https://img.shields.io/github/stars/seu-usuario/enem-mentor?style=social)](https://github.com/seu-usuario/enem-mentor/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/seu-usuario/enem-mentor?style=social)](https://github.com/seu-usuario/enem-mentor/network/members)

**[⬆ Voltar ao topo](#-enem-mentor-v20)**

</div>
