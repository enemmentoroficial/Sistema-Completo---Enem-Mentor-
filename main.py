import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from usuarios import cadastrar_gui, login_gui
from simulados import aplicar_simulado_gui, listar_desempenho, salvar_questao_bd
from ia_service import gerar_questoes, corrigir_redacao, chatbot_duvidas, gerar_dica_personalizada, gerar_plano_estudos
from config import salvar_api_key, carregar_api_key, testar_conexao_openai
from utils.conexao import conectar
from boletim import gerar_boletim, calcular_situacao, formatar_boletim_texto
from PIL import Image, ImageTk
import os

try:
    from calculadora import CalculadoraC
    CALC_DISPONIVEL = True
except:
    CALC_DISPONIVEL = False

MATERIAS = ["Matemática", "Português", "Biologia", "Inglês", "Geografia", "Espanhol", "Filosofia", "Sociologia", "História", "Física"]

class EnemMentorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("ENEM Mentor - ENEM MENTOR: MAIS QUE UM SISTEMA, UMA INOVAÇÃO PARA ESTUDOS E PARA AUMENTAR SEUS CONHECIMENTOS.")
        self.root.geometry("1200x800")
        self.root.minsize(1000, 700)
        self.root.configure(bg="#1a1a2e")
        
        self.usuario_logado = None
        self.tipo_usuario = None
        self.chat_historico = []
        
        self.configurar_estilo()
        self.mostrar_tela_login()
    
    def configurar_estilo(self):
        style = ttk.Style()
        style.theme_use('clam')
        
        bg_escuro = "#1a1a2e"
        bg_medio = "#16213e"
        
        style.configure('TFrame', background=bg_escuro)
        style.configure('Card.TFrame', background=bg_medio, relief='raised')
        style.configure('TLabel', background=bg_escuro, foreground="#ffffff", font=('Arial', 11))
        style.configure('Title.TLabel', font=('Arial', 24, 'bold'), foreground="#e94560")
        style.configure('Subtitle.TLabel', font=('Arial', 14), foreground="#ffffff")
    
    def limpar_tela(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def mostrar_tela_login(self):
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=50, pady=50)
        
        try:
            icon_path = os.path.join(os.path.dirname(__file__), "images", "icon-enem-mentor.jpeg")
            if os.path.exists(icon_path):
                img = Image.open(icon_path)
                img = img.resize((120, 120), Image.Resampling.LANCZOS)
                self.logo_img = ImageTk.PhotoImage(img)
                logo_label = tk.Label(main_frame, image=self.logo_img, bg="#1a1a2e")
                logo_label.pack(pady=(0, 15))
        except:
            pass
        
        ttk.Label(main_frame, text="🎓 ENEM MENTOR", style='Title.TLabel').pack(pady=(0, 10))
        ttk.Label(main_frame, text="Sistema com IA Groq - Matemática, Português, Biologia, Inglês, Geografia, Espanhol, Filosofia, Sociologia, História, Física", 
                 style='Subtitle.TLabel').pack(pady=(0, 40))
        
        card_frame = ttk.Frame(main_frame, style='Card.TFrame', padding=30)
        card_frame.pack()
        
        ttk.Label(card_frame, text="Email:", font=('Arial', 12)).grid(row=0, column=0, sticky='w', pady=5)
        self.entry_email = ttk.Entry(card_frame, width=30, font=('Arial', 12))
        self.entry_email.grid(row=0, column=1, pady=5, padx=10)
        
        ttk.Label(card_frame, text="Senha:", font=('Arial', 12)).grid(row=1, column=0, sticky='w', pady=5)
        self.entry_senha = ttk.Entry(card_frame, width=30, show="*", font=('Arial', 12))
        self.entry_senha.grid(row=1, column=1, pady=5, padx=10)
        
        btn_frame = ttk.Frame(card_frame)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=20)
        
        ttk.Button(btn_frame, text="Login Aluno", 
                  command=lambda: self.fazer_login("aluno")).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="Login Professor", 
                  command=lambda: self.fazer_login("professor")).pack(side='left', padx=5)
        
        ttk.Label(card_frame, text="Não tem conta?", font=('Arial', 10)).grid(row=3, column=0, columnspan=2, pady=(10, 5))
        
        btn_cadastro = ttk.Frame(card_frame)
        btn_cadastro.grid(row=4, column=0, columnspan=2)
        
        ttk.Button(btn_cadastro, text="Cadastrar Aluno", 
                  command=lambda: self.mostrar_cadastro("aluno")).pack(side='left', padx=5)
        ttk.Button(btn_cadastro, text="Cadastrar Professor", 
                  command=lambda: self.mostrar_cadastro("professor")).pack(side='left', padx=5)
        
        ttk.Button(main_frame, text="⚙️ Configurar API Groq", 
                  command=self.configurar_api).pack(pady=20)
    
    def fazer_login(self, tipo):
        email = self.entry_email.get()
        senha = self.entry_senha.get()
        
        usuario = login_gui(email, senha, tipo)
        
        if usuario:
            self.usuario_logado = usuario
            self.tipo_usuario = tipo
            if tipo == "aluno":
                self.mostrar_menu_aluno()
            else:
                self.mostrar_menu_professor()           
    
    def mostrar_cadastro(self, tipo):
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=50, pady=50)
        
        ttk.Label(main_frame, text=f"Cadastro de {tipo.capitalize()}", 
                 style='Title.TLabel').pack(pady=20)
        
        card_frame = ttk.Frame(main_frame, style='Card.TFrame', padding=30)
        card_frame.pack()
        
        ttk.Label(card_frame, text="Nome:", font=('Arial', 12)).grid(row=0, column=0, sticky='w', pady=5)
        entry_nome = ttk.Entry(card_frame, width=30, font=('Arial', 12))
        entry_nome.grid(row=0, column=1, pady=5, padx=10)
        
        ttk.Label(card_frame, text="Email:", font=('Arial', 12)).grid(row=1, column=0, sticky='w', pady=5)
        entry_email = ttk.Entry(card_frame, width=30, font=('Arial', 12))
        entry_email.grid(row=1, column=1, pady=5, padx=10)
        
        ttk.Label(card_frame, text="Senha:", font=('Arial', 12)).grid(row=2, column=0, sticky='w', pady=5)
        entry_senha = ttk.Entry(card_frame, width=30, show="*", font=('Arial', 12))
        entry_senha.grid(row=2, column=1, pady=5, padx=10)
        
        def realizar_cadastro():
            if cadastrar_gui(entry_nome.get(), entry_email.get(), entry_senha.get(), tipo):
                self.mostrar_tela_login()
        
        ttk.Button(card_frame, text="Cadastrar", command=realizar_cadastro).grid(row=3, column=0, columnspan=2, pady=20)
        ttk.Button(card_frame, text="Voltar", command=self.mostrar_tela_login).grid(row=4, column=0, columnspan=2)
    
    def configurar_api(self):
        config_window = tk.Toplevel(self.root)
        config_window.title("Configurar API Groq")
        config_window.geometry("600x350")
        config_window.configure(bg="#1a1a2e")
        
        frame = ttk.Frame(config_window, padding=20)
        frame.pack(expand=True, fill='both')
        
        ttk.Label(frame, text="🔑 Configurar API Groq (GRÁTIS)", 
                 font=('Arial', 16, 'bold'), foreground='#e94560').pack(pady=10)
        
        ttk.Label(frame, text="Cole sua chave aqui:", font=('Arial', 12)).pack(pady=10)
        
        api_key_atual = carregar_api_key()
        entry_api = ttk.Entry(frame, width=60, font=('Arial', 10))
        entry_api.pack(pady=10)
        if api_key_atual:
            entry_api.insert(0, api_key_atual)
        
        def salvar():
            api_key = entry_api.get().strip()
            if api_key:
                if salvar_api_key(api_key):
                    sucesso, msg = testar_conexao_openai()
                    if sucesso:
                        messagebox.showinfo("✅ Sucesso", "API Groq configurada!")
                        config_window.destroy()
                    else:
                        messagebox.showerror("❌ Erro", f"Erro:\n{msg}")
                else:
                    messagebox.showerror("Erro", "Erro ao salvar")
            else:
                messagebox.showwarning("Atenção", "Digite uma chave API")
        
        ttk.Button(frame, text="💾 Salvar e Testar", command=salvar).pack(pady=15)
        
        info_frame = ttk.Frame(frame, style='Card.TFrame', padding=10)
        info_frame.pack(pady=10, fill='x')
        
        ttk.Label(info_frame, text="📌 Como obter chave GRÁTIS:", font=('Arial', 11, 'bold')).pack()
        ttk.Label(info_frame, text="1. https://console.groq.com/", font=('Arial', 9)).pack()
        ttk.Label(info_frame, text="2. Crie conta grátis", font=('Arial', 9)).pack()
        ttk.Label(info_frame, text="3. Keys → Create API Key", font=('Arial', 9)).pack()
        ttk.Label(info_frame, text="4. Copie a chave (começa com gsk_)", font=('Arial', 9)).pack()
    
    def mostrar_menu_aluno(self):
        self.limpar_tela()
        
        container = ttk.Frame(self.root)
        container.pack(expand=True, fill='both')
        
        canvas = tk.Canvas(container, bg="#1a1a2e", highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        
        main_frame = ttk.Frame(canvas)
        main_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        canvas.create_window((0, 0), window=main_frame, anchor="nw", width=canvas.winfo_reqwidth())
        canvas.configure(yscrollcommand=scrollbar.set)
        
        def _on_canvas_configure(event):
            canvas.itemconfig(canvas.find_withtag("all")[0], width=event.width)
        canvas.bind("<Configure>", _on_canvas_configure)
        
        inner_frame = ttk.Frame(main_frame)
        inner_frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        header = ttk.Frame(inner_frame)
        header.pack(fill='x', pady=(0, 20))
        
        try:
            icon_path = os.path.join(os.path.dirname(__file__), "images", "icon-enem-mentor.jpeg")
            if os.path.exists(icon_path):
                img = Image.open(icon_path)
                img = img.resize((50, 50), Image.Resampling.LANCZOS)
                self.menu_logo_img = ImageTk.PhotoImage(img)
                logo_label = tk.Label(header, image=self.menu_logo_img, bg="#1a1a2e")
                logo_label.pack(side='left', padx=(0, 15))
        except:
            pass
        
        ttk.Label(header, text=f"Bem-vindo, {self.usuario_logado['nome']}!", 
                 style='Title.TLabel').pack(side='left')
        ttk.Button(header, text="🚪 Sair", command=self.mostrar_tela_login).pack(side='right')
        
        options_frame = ttk.Frame(inner_frame)
        options_frame.pack(expand=True, fill='both')
        
        row1 = ttk.Frame(options_frame)
        row1.pack(fill='x', pady=10)
        
        self.criar_card_opcao(row1, "📝 Simulado", "Pratique questões", 
                              self.tela_simulado).pack(side='left', padx=10, expand=True, fill='both')
        
        self.criar_card_opcao(row1, "✨ Gerar Questões IA", "Questões personalizadas", 
                              self.tela_gerar_questoes).pack(side='left', padx=10, expand=True, fill='both')
        
        row2 = ttk.Frame(options_frame)
        row2.pack(fill='x', pady=10)
        
        self.criar_card_opcao(row2, "📄 Redação", "Correção IA", 
                              self.tela_redacao).pack(side='left', padx=10, expand=True, fill='both')
        
        self.criar_card_opcao(row2, "💬 Chatbot", "Tire dúvidas", 
                              self.tela_chatbot).pack(side='left', padx=10, expand=True, fill='both')
        
        row3 = ttk.Frame(options_frame)
        row3.pack(fill='x', pady=10)
        
        self.criar_card_opcao(row3, "📊 Desempenho", "Estatísticas", 
                              self.tela_desempenho).pack(side='left', padx=10, expand=True, fill='both')
        
        self.criar_card_opcao(row3, "📋 Boletim", "Boletim completo", 
                              self.tela_boletim).pack(side='left', padx=10, expand=True, fill='both')
        row4 = ttk.Frame(options_frame)
        row4.pack(fill='x', pady=10)
        
        self.criar_card_opcao(row4, "🔢 Calculadora C", "Calculadora científica", 
                              self.tela_calculadora_simples).pack(side='left', padx=10, expand=True, fill='both')
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def tela_plano_estudos(self):
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=30, pady=30)
        
        ttk.Label(main_frame, text="📚 Plano de Estudos", style='Title.TLabel').pack(pady=20)
        
        if not carregar_api_key():
            ttk.Label(main_frame, text="⚠️ Configure a API Groq primeiro!", 
                     font=('Arial', 14), foreground='#ff4444').pack(pady=20)
            ttk.Button(main_frame, text="◀️ Voltar", command=self.mostrar_menu_aluno).pack(pady=20)
            return
        
        form_frame = ttk.Frame(main_frame, style='Card.TFrame', padding=20)
        form_frame.pack(fill='x', pady=10)
        
        ttk.Label(form_frame, text="Tempo disponível (horas/dia):", font=('Arial', 12)).pack(anchor='w', pady=5)
        entry_tempo = ttk.Entry(form_frame, width=10, font=('Arial', 12))
        entry_tempo.pack(anchor='w', pady=5)
        entry_tempo.insert(0, "3")
        
        ttk.Label(form_frame, text="Matérias de maior dificuldade:", font=('Arial', 12)).pack(anchor='w', pady=5)
        var_materias = {}
        materias_frame = ttk.Frame(form_frame)
        materias_frame.pack(anchor='w', pady=5)
        
        for materia in MATERIAS:
            var_materias[materia] = tk.BooleanVar()
            ttk.Checkbutton(materias_frame, text=materia, variable=var_materias[materia]).pack(anchor='w')
        
        resultado_frame = ttk.Frame(main_frame, style='Card.TFrame', padding=20)
        resultado_frame.pack(fill='both', expand=True, pady=10)
        
        resultado_text = scrolledtext.ScrolledText(resultado_frame, width=80, height=15, 
                                                   font=('Arial', 10), wrap=tk.WORD)
        resultado_text.pack(fill='both', expand=True)
        
        def gerar_plano():
            tempo = entry_tempo.get()
            materias_dificeis = [m for m, var in var_materias.items() if var.get()]
            
            if not tempo or not materias_dificeis:
                messagebox.showwarning("Atenção", "Preencha todos os campos!")
                return
            
            resultado_text.delete('1.0', tk.END)
            resultado_text.insert('1.0', "🤖 Gerando plano personalizado...\n\n")
            self.root.update()
            
            plano = gerar_plano_estudos(tempo, materias_dificeis)
            if plano:
                resultado_text.delete('1.0', tk.END)
                resultado_text.insert('1.0', plano)
            else:
                resultado_text.insert(tk.END, "❌ Erro. Verifique API.")
        
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="🤖 Gerar Plano", command=gerar_plano).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="◀️ Voltar", command=self.mostrar_menu_aluno).pack(side='left', padx=5)
    
    def tela_calculadora_simples(self):
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=30, pady=30)
        
        ttk.Label(main_frame, text="🔢 Calculadora Científica", style='Title.TLabel').pack(pady=20)
        
        try:
            from calculadora import CalculadoraC
            calc = CalculadoraC()
            
            input_frame = ttk.Frame(main_frame, style='Card.TFrame', padding=20)
            input_frame.pack(fill='x', pady=10)
            
            ttk.Label(input_frame, text="Operação:", font=('Arial', 12)).grid(row=0, column=0, sticky='w', pady=5)
            
            var_operacao = tk.StringVar(value="Soma")
            operacoes = ["Soma", "Subtração", "Multiplicação", "Divisão", "Potência", "Raiz Quadrada", 
                        "Porcentagem", "Fatorial", "Seno", "Cosseno", "Tangente", "Logaritmo Natural", "Logaritmo Base 10"]
            ttk.Combobox(input_frame, textvariable=var_operacao, values=operacoes, 
                        state='readonly', width=20).grid(row=0, column=1, pady=5, padx=10)
            
            ttk.Label(input_frame, text="Número 1:", font=('Arial', 12)).grid(row=1, column=0, sticky='w', pady=5)
            entry_num1 = ttk.Entry(input_frame, width=15, font=('Arial', 12))
            entry_num1.grid(row=1, column=1, pady=5, padx=10)
            
            label_num2 = ttk.Label(input_frame, text="Número 2:", font=('Arial', 12))
            label_num2.grid(row=2, column=0, sticky='w', pady=5)
            entry_num2 = ttk.Entry(input_frame, width=15, font=('Arial', 12))
            entry_num2.grid(row=2, column=1, pady=5, padx=10)
            
            def atualizar_campos():
                op = var_operacao.get()
                if op in ["Raiz Quadrada", "Fatorial", "Seno", "Cosseno", "Tangente", "Logaritmo Natural", "Logaritmo Base 10"]:
                    label_num2.grid_remove()
                    entry_num2.grid_remove()
                else:
                    label_num2.grid()
                    entry_num2.grid()
            
            var_operacao.trace('w', lambda *args: atualizar_campos())
            atualizar_campos()
            
            resultado_frame = ttk.Frame(main_frame, style='Card.TFrame', padding=20)
            resultado_frame.pack(fill='x', pady=10)
            
            resultado_label = ttk.Label(resultado_frame, text="Resultado: ", 
                                      font=('Arial', 16, 'bold'), foreground='#e94560')
            resultado_label.pack()
            
            def calcular():
                try:
                    num1 = float(entry_num1.get()) if entry_num1.get() else 0
                    num2 = float(entry_num2.get()) if entry_num2.get() else 0
                    op = var_operacao.get()
                    
                    if op == "Soma":
                        result = calc.somar(num1, num2)
                    elif op == "Subtração":
                        result = calc.subtrair(num1, num2)
                    elif op == "Multiplicação":
                        result = calc.multiplicar(num1, num2)
                    elif op == "Divisão":
                        result = calc.dividir(num1, num2)
                    elif op == "Potência":
                        result = calc.potencia(num1, num2)
                    elif op == "Raiz Quadrada":
                        result = calc.raiz_quadrada(num1)
                    elif op == "Porcentagem":
                        result = calc.porcentagem(num1, num2)
                    elif op == "Fatorial":
                        result = calc.fatorial(int(num1))
                    elif op == "Seno":
                        result = calc.seno(num1)
                    elif op == "Cosseno":
                        result = calc.cosseno(num1)
                    elif op == "Tangente":
                        result = calc.tangente(num1)
                    elif op == "Logaritmo Natural":
                        result = calc.logaritmo(num1)
                    elif op == "Logaritmo Base 10":
                        result = calc.logaritmo_base10(num1)
                    
                    if op in ["Fatorial"]:
                        resultado_label.config(text=f"Resultado: {int(result)}")
                    elif result == int(result):
                        resultado_label.config(text=f"Resultado: {int(result)}")
                    else:
                        resultado_label.config(text=f"Resultado: {result:.4f}")
                except Exception as e:
                    resultado_label.config(text=f"Erro: {str(e)}")
            
            ttk.Button(input_frame, text="Calcular", command=calcular).grid(row=3, column=0, columnspan=2, pady=20)
            
        except Exception as e:
            ttk.Label(main_frame, text="⚠️ Erro na calculadora!", 
                     font=('Arial', 14), foreground='#ff4444').pack(pady=20)
            ttk.Label(main_frame, text=str(e), font=('Arial', 10)).pack(pady=10)
        
        ttk.Button(main_frame, text="◀️ Voltar", command=self.mostrar_menu_aluno).pack(pady=20)
    
    def criar_card_opcao(self, parent, titulo, descricao, comando):
        card = ttk.Frame(parent, style='Card.TFrame', padding=20)
        
        ttk.Label(card, text=titulo, font=('Arial', 14, 'bold'), 
                 foreground='#e94560').pack(pady=(0, 10))
        ttk.Label(card, text=descricao, font=('Arial', 10)).pack()
        ttk.Button(card, text="Acessar", command=comando).pack(pady=(15, 0))
        
        return card
    def tela_simulado(self):
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=50, pady=50)
        
        ttk.Label(main_frame, text="📝 Fazer Simulado", style='Title.TLabel').pack(pady=20)
        
        card = ttk.Frame(main_frame, style='Card.TFrame', padding=30)
        card.pack()
        
        ttk.Label(card, text="Escolha a matéria:", font=('Arial', 12)).pack(pady=10)
        
        var_materia = tk.StringVar(value=MATERIAS[0])
        combo_materia = ttk.Combobox(card, textvariable=var_materia, 
                                     values=MATERIAS, state='readonly', 
                                     font=('Arial', 12), width=25)
        combo_materia.pack(pady=10)
        
        def iniciar():
            aplicar_simulado_gui(self.root, self.usuario_logado['id'], 
                               var_materia.get(), self.mostrar_menu_aluno)
        
        ttk.Button(card, text="🚀 Iniciar", command=iniciar).pack(pady=20)
        ttk.Button(card, text="◀️ Voltar", command=self.mostrar_menu_aluno).pack()
    
    def tela_gerar_questoes(self):
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=30, pady=30)
        
        ttk.Label(main_frame, text="✨ Gerar Questões IA", style='Title.TLabel').pack(pady=20)
        
        form_frame = ttk.Frame(main_frame, style='Card.TFrame', padding=20)
        form_frame.pack(pady=20)
        
        ttk.Label(form_frame, text="Matéria:", font=('Arial', 12)).grid(row=0, column=0, sticky='w', pady=5)
        var_materia = tk.StringVar(value=MATERIAS[0])
        ttk.Combobox(form_frame, textvariable=var_materia, values=MATERIAS, 
                    state='readonly', width=25).grid(row=0, column=1, pady=5, padx=10)
        
        ttk.Label(form_frame, text="Dificuldade:", font=('Arial', 12)).grid(row=1, column=0, sticky='w', pady=5)
        var_dificuldade = tk.StringVar(value="Média")
        ttk.Combobox(form_frame, textvariable=var_dificuldade, 
                    values=["Fácil", "Média", "Difícil"], 
                    state='readonly', width=25).grid(row=1, column=1, pady=5, padx=10)
        
        ttk.Label(form_frame, text="Quantidade:", font=('Arial', 12)).grid(row=2, column=0, sticky='w', pady=5)
        var_qtd = tk.IntVar(value=3)
        ttk.Spinbox(form_frame, from_=1, to=5, textvariable=var_qtd, 
                   width=24).grid(row=2, column=1, pady=5, padx=10)
        
        resultado_text = scrolledtext.ScrolledText(main_frame, width=80, height=15, 
                                                  font=('Arial', 10), wrap=tk.WORD)
        resultado_text.pack(pady=20)
        
        def gerar():
            if not carregar_api_key():
                messagebox.showerror("Erro", "Configure a API Groq primeiro!")
                return
            
            resultado_text.delete('1.0', tk.END)
            resultado_text.insert('1.0', "🤖 Gerando questões com IA...\n\n")
            self.root.update()
            
            questoes = gerar_questoes(var_materia.get(), var_dificuldade.get(), var_qtd.get())
            
            if questoes:
                resultado_text.delete('1.0', tk.END)
                for i, q in enumerate(questoes, 1):
                    texto = f"QUESTÃO {i}:\n{q['pergunta']}\n\n"
                    texto += f"A) {q['opcao_a']}\nB) {q['opcao_b']}\nC) {q['opcao_c']}\n"
                    texto += f"D) {q['opcao_d']}\nE) {q['opcao_e']}\n\n"
                    texto += f"✅ Resposta: {q['resposta_correta']}\n"
                    texto += f"💡 {q['explicacao']}\n" + "="*80 + "\n\n"
                    resultado_text.insert(tk.END, texto)
                    
                    salvar_questao_bd(var_materia.get(), var_dificuldade.get(), q)
                
                messagebox.showinfo("Sucesso", f"{len(questoes)} questões geradas!")
            else:
                resultado_text.insert(tk.END, "❌ Erro. Verifique API key.")
        
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="🤖 Gerar", command=gerar).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="◀️ Voltar", command=self.mostrar_menu_aluno).pack(side='left', padx=5)
    
    def tela_redacao(self):
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=30, pady=30)
        
        ttk.Label(main_frame, text="📄 Corretor de Redação", style='Title.TLabel').pack(pady=20)
        
        input_frame = ttk.Frame(main_frame, style='Card.TFrame', padding=20)
        input_frame.pack(fill='both', expand=True, pady=10)
        
        ttk.Label(input_frame, text="Tema:", font=('Arial', 12)).pack(anchor='w', pady=5)
        entry_tema = ttk.Entry(input_frame, width=80, font=('Arial', 11))
        entry_tema.pack(fill='x', pady=5)
        entry_tema.insert(0, "Os desafios da educação no Brasil")
        
        ttk.Label(input_frame, text="Texto:", font=('Arial', 12)).pack(anchor='w', pady=5)
        texto_redacao = scrolledtext.ScrolledText(input_frame, width=80, height=8, 
                                                  font=('Arial', 11), wrap=tk.WORD)
        texto_redacao.pack(fill='both', expand=True, pady=5)
        
        resultado_frame = ttk.Frame(main_frame, style='Card.TFrame', padding=20)
        resultado_frame.pack(fill='both', expand=True, pady=10)
        
        resultado_text = scrolledtext.ScrolledText(resultado_frame, width=80, height=6, 
                                                   font=('Arial', 10), wrap=tk.WORD)
        resultado_text.pack(fill='both', expand=True)
        
        def corrigir():
            if not carregar_api_key():
                messagebox.showerror("Erro", "Configure API Groq primeiro!")
                return
            
            tema = entry_tema.get()
            texto = texto_redacao.get('1.0', tk.END).strip()
            
            if not texto or len(texto) < 100:
                messagebox.showwarning("Atenção", "Escreva mais (mínimo 100 caracteres)")
                return
            
            resultado_text.delete('1.0', tk.END)
            resultado_text.insert('1.0', "🤖 Corrigindo redação...\n\n")
            self.root.update()
            
            resultado = corrigir_redacao(tema, texto)
            
            if resultado:
                resultado_text.delete('1.0', tk.END)
                
                analise = f"📊 RESULTADO DA CORREÇÃO\n\n"
                analise += f"C1 (Norma): {resultado['competencia1']}/200\n"
                analise += f"C2 (Compreensão): {resultado['competencia2']}/200\n"
                analise += f"C3 (Argumentação): {resultado['competencia3']}/200\n"
                analise += f"C4 (Coesão): {resultado['competencia4']}/200\n"
                analise += f"C5 (Proposta): {resultado['competencia5']}/200\n\n"
                analise += f"🎯 NOTA TOTAL: {resultado['nota_total']}/1000\n\n"
                analise += f"💬 FEEDBACK:\n{resultado['feedback']}\n"
                
                resultado_text.insert('1.0', analise)
                
                conn = conectar()
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO redacoes (aluno_id, tema, texto, nota, feedback,
                    competencia1, competencia2, competencia3, competencia4, competencia5)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (self.usuario_logado['id'], tema, texto, resultado['nota_total'], 
                      resultado['feedback'], resultado['competencia1'], resultado['competencia2'],
                      resultado['competencia3'], resultado['competencia4'], resultado['competencia5']))
                conn.commit()
                conn.close()
                
                messagebox.showinfo("Sucesso", f"Nota: {resultado['nota_total']}/1000")
            else:
                resultado_text.insert(tk.END, "❌ Erro. Verifique API.")
        
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="✅ Corrigir", command=corrigir).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="◀️ Voltar", command=self.mostrar_menu_aluno).pack(side='left', padx=5)
    
    def tela_chatbot(self):
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=30, pady=30)
        
        ttk.Label(main_frame, text="💬 Chatbot - Tire Dúvidas", style='Title.TLabel').pack(pady=20)
        
        chat_frame = ttk.Frame(main_frame, style='Card.TFrame', padding=20)
        chat_frame.pack(fill='both', expand=True)
        
        chat_display = scrolledtext.ScrolledText(chat_frame, width=90, height=20, 
                                                 font=('Arial', 10), wrap=tk.WORD, state='disabled')
        chat_display.pack(fill='both', expand=True, pady=(0, 10))
        
        input_frame = ttk.Frame(chat_frame)
        input_frame.pack(fill='x')
        
        entry_mensagem = ttk.Entry(input_frame, font=('Arial', 11))
        entry_mensagem.pack(side='left', fill='x', expand=True, padx=(0, 10))
        
        def enviar():
            if not carregar_api_key():
                messagebox.showerror("Erro", "Configure API Groq primeiro!")
                return
            
            mensagem = entry_mensagem.get().strip()
            if not mensagem:
                return
            
            chat_display.configure(state='normal')
            chat_display.insert(tk.END, f"\n🧑 VOCÊ: {mensagem}\n")
            chat_display.configure(state='disabled')
            chat_display.see(tk.END)
            entry_mensagem.delete(0, tk.END)
            self.root.update()
            
            resposta = chatbot_duvidas(mensagem, self.chat_historico)
            
            chat_display.configure(state='normal')
            chat_display.insert(tk.END, f"🤖 MENTOR: {resposta}\n")
            chat_display.configure(state='disabled')
            chat_display.see(tk.END)
            
            self.chat_historico.append({'mensagem': mensagem, 'resposta': resposta})
            
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO chat_historico (aluno_id, mensagem, resposta)
                VALUES (?, ?, ?)
            """, (self.usuario_logado['id'], mensagem, resposta))
            conn.commit()
            conn.close()
        
        def enviar_enter(event):
            enviar()
        
        entry_mensagem.bind('<Return>', enviar_enter)
        
        ttk.Button(input_frame, text="📤 Enviar", command=enviar).pack(side='left')
        
        ttk.Button(main_frame, text="◀️ Voltar", command=self.mostrar_menu_aluno).pack(pady=10)
        
        chat_display.configure(state='normal')
        chat_display.insert('1.0', "🤖 MENTOR: Olá! Tire suas dúvidas sobre o ENEM!\n")
        chat_display.configure(state='disabled')
    
    def tela_desempenho(self):
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=30, pady=30)
        
        ttk.Label(main_frame, text="📊 Meu Desempenho", style='Title.TLabel').pack(pady=20)
        
        desempenhos = listar_desempenho(self.usuario_logado['id'])
        
        if not desempenhos:
            ttk.Label(main_frame, text="Você ainda não fez simulados.", 
                     font=('Arial', 12)).pack(pady=20)
            ttk.Button(main_frame, text="◀️ Voltar", command=self.mostrar_menu_aluno).pack()
            return
        
        cards_frame = ttk.Frame(main_frame)
        cards_frame.pack(fill='both', expand=True, pady=20)
        
        materias_dict = {}
        for d in desempenhos:
            if d['materia'] not in materias_dict:
                materias_dict[d['materia']] = {'total_acertos': 0, 'total_questoes': 0, 'tentativas': 0}
            materias_dict[d['materia']]['total_acertos'] += d['acertos']
            materias_dict[d['materia']]['total_questoes'] += d['total']
            materias_dict[d['materia']]['tentativas'] += 1
        
        row = 0
        col = 0
        for materia, dados in materias_dict.items():
            percentual = (dados['total_acertos'] / dados['total_questoes']) * 100
            
            card = ttk.Frame(cards_frame, style='Card.TFrame', padding=20)
            card.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
            
            ttk.Label(card, text=materia, font=('Arial', 14, 'bold'), 
                     foreground='#e94560').pack()
            ttk.Label(card, text=f"Acertos: {dados['total_acertos']}/{dados['total_questoes']}", 
                     font=('Arial', 11)).pack(pady=5)
            ttk.Label(card, text=f"Média: {percentual:.1f}%", 
                     font=('Arial', 11, 'bold')).pack()
            ttk.Label(card, text=f"Simulados: {dados['tentativas']}", 
                     font=('Arial', 10)).pack()
            
            if carregar_api_key():
                def mostrar_dica(m=materia, d=dados):
                    dica = gerar_dica_personalizada(m, {'acertos': d['total_acertos'], 'total': d['total_questoes']})
                    messagebox.showinfo(f"💡 Dica - {m}", dica)

                ttk.Button(card, text="💡 Dica IA", command=mostrar_dica).pack(pady=10)
            
            col += 1
            if col > 2:
                col = 0
                row += 1
        
        ttk.Button(main_frame, text="◀️ Voltar", command=self.mostrar_menu_aluno).pack(pady=10)
    
    def tela_boletim(self):
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=30, pady=30)
        
        ttk.Label(main_frame, text="📋 Boletim Virtual", style='Title.TLabel').pack(pady=20)
        
        boletim = gerar_boletim(self.usuario_logado['id'])
        
        if not boletim:
            ttk.Label(main_frame, text="Erro ao gerar boletim", font=('Arial', 12)).pack()
            ttk.Button(main_frame, text="◀️ Voltar", command=self.mostrar_menu_aluno).pack(pady=20)
            return
        
        canvas = tk.Canvas(main_frame, bg="#1a1a2e", highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        info_card = ttk.Frame(scrollable_frame, style='Card.TFrame', padding=20)
        info_card.pack(fill='x', pady=10, padx=20)
        
        ttk.Label(info_card, text=f"👤 {boletim['aluno']['nome']}", 
                 font=('Arial', 14, 'bold')).pack(anchor='w')
        ttk.Label(info_card, text=f"📧 {boletim['aluno']['email']}", 
                 font=('Arial', 11)).pack(anchor='w')
        
        resumo_card = ttk.Frame(scrollable_frame, style='Card.TFrame', padding=20)
        resumo_card.pack(fill='x', pady=10, padx=20)
        
        ttk.Label(resumo_card, text="📊 RESUMO GERAL", 
                 font=('Arial', 14, 'bold'), foreground='#e94560').pack(pady=(0, 10))
        
        situacao, cor = calcular_situacao(boletim['resumo']['media_geral'])
        
        ttk.Label(resumo_card, text=f"🎯 Média: {boletim['resumo']['media_geral']:.1f}%", 
                 font=('Arial', 12)).pack(anchor='w')
        ttk.Label(resumo_card, text=f"🏆 Situação: {situacao}", 
                 font=('Arial', 12, 'bold'), foreground=cor).pack(anchor='w')
        ttk.Label(resumo_card, text=f"📚 Simulados: {boletim['resumo']['total_simulados']}", 
                 font=('Arial', 11)).pack(anchor='w')
        ttk.Label(resumo_card, text=f"✍️ Redações: {boletim['resumo']['total_redacoes']}", 
                 font=('Arial', 11)).pack(anchor='w')
        
        if boletim['resumo']['total_redacoes'] > 0:
            ttk.Label(resumo_card, text=f"📝 Média Redações: {boletim['resumo']['media_redacoes']:.0f}/1000", 
                     font=('Arial', 11)).pack(anchor='w')
        
        if boletim['materias']:
            materias_card = ttk.Frame(scrollable_frame, style='Card.TFrame', padding=20)
            materias_card.pack(fill='x', pady=10, padx=20)
            
            ttk.Label(materias_card, text="📝 POR MATÉRIA", 
                     font=('Arial', 14, 'bold'), foreground='#e94560').pack(pady=(0, 10))
            
            for materia, dados in boletim['materias'].items():
                media = (dados['total_acertos'] / dados['total_questoes']) * 100
                situacao_mat, cor_mat = calcular_situacao(media)
                
                mat_frame = ttk.Frame(materias_card)
                mat_frame.pack(fill='x', pady=5)
                
                ttk.Label(mat_frame, text=f"📚 {materia}:", 
                         font=('Arial', 11, 'bold')).pack(side='left')
                ttk.Label(mat_frame, text=f"{dados['total_acertos']}/{dados['total_questoes']} ({media:.1f}%)", 
                         font=('Arial', 11)).pack(side='left', padx=10)
                ttk.Label(mat_frame, text=situacao_mat, 
                         font=('Arial', 10), foreground=cor_mat).pack(side='left')
        
        if boletim['redacoes']:
            redacoes_card = ttk.Frame(scrollable_frame, style='Card.TFrame', padding=20)
            redacoes_card.pack(fill='x', pady=10, padx=20)
            
            ttk.Label(redacoes_card, text="📄 REDAÇÕES", 
                     font=('Arial', 14, 'bold'), foreground='#e94560').pack(pady=(0, 10))
            
            for i, red in enumerate(boletim['redacoes'][:5], 1):
                red_frame = ttk.Frame(redacoes_card)
                red_frame.pack(fill='x', pady=5)
                
                ttk.Label(red_frame, text=f"✍️ {red['tema'][:50]}...", 
                         font=('Arial', 10)).pack(anchor='w')
                ttk.Label(red_frame, text=f"Nota: {red['nota']}/1000 | C1={red['competencias']['c1']} C2={red['competencias']['c2']} C3={red['competencias']['c3']} C4={red['competencias']['c4']} C5={red['competencias']['c5']}", 
                         font=('Arial', 9)).pack(anchor='w', padx=20)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        btn_frame = ttk.Frame(main_frame)
        btn_frame.pack(pady=10)
        
        def exportar_boletim():
            texto = formatar_boletim_texto(boletim)
            nome_arquivo = f"boletim_{self.usuario_logado['nome'].replace(' ', '_')}.txt"
            with open(nome_arquivo, "w", encoding="utf-8") as f:
                f.write(texto)
            messagebox.showinfo("Sucesso", f"Boletim exportado: {nome_arquivo}")
        
        ttk.Button(btn_frame, text="💾 Exportar", command=exportar_boletim).pack(side='left', padx=5)
        ttk.Button(btn_frame, text="◀️ Voltar", command=self.mostrar_menu_aluno).pack(side='left', padx=5)
    
    def mostrar_menu_professor(self):
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=20, pady=20)
        
        header = ttk.Frame(main_frame)
        header.pack(fill='x', pady=(0, 20))
        
        try:
            icon_path = os.path.join(os.path.dirname(__file__), "images", "proficon.jpeg")
            if os.path.exists(icon_path):
                img = Image.open(icon_path)
                img = img.resize((50, 50), Image.Resampling.LANCZOS)
                self.prof_logo_img = ImageTk.PhotoImage(img)
                logo_label = tk.Label(header, image=self.prof_logo_img, bg="#1a1a2e")
                logo_label.pack(side='left', padx=(0, 10))
        except:
            pass
        
        ttk.Label(header, text=f"👨‍🏫 Área do Professor - {self.usuario_logado['nome']}", 
                 style='Title.TLabel').pack(side='left')
        ttk.Button(header, text="🚪 Sair", command=self.mostrar_tela_login).pack(side='right')
        
        options_frame = ttk.Frame(main_frame)
        options_frame.pack(expand=True, fill='both')
        
        row1 = ttk.Frame(options_frame)
        row1.pack(fill='x', pady=10)
        
        self.criar_card_opcao(row1, "👥 Gerenciar Alunos", "Visualizar e editar alunos", 
                              self.tela_gerenciar_alunos).pack(side='left', padx=10, expand=True, fill='both')
        
        self.criar_card_opcao(row1, "📊 Estatísticas", "Visão geral do sistema", 
                              self.tela_estatisticas_professor).pack(side='left', padx=10, expand=True, fill='both')
    
    def tela_gerenciar_alunos(self):
        """Tela para gerenciar alunos"""
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=30, pady=30)
        
        ttk.Label(main_frame, text="👥 Gerenciar Alunos", style='Title.TLabel').pack(pady=20)
        
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("SELECT id, nome, email FROM alunos ORDER BY nome")
        alunos = cursor.fetchall()
        conn.close()
        
        if not alunos:
            ttk.Label(main_frame, text="Nenhum aluno cadastrado", font=('Arial', 12)).pack(pady=20)
            ttk.Button(main_frame, text="◀️ Voltar", command=self.mostrar_menu_professor).pack()
            return
        
        lista_frame = ttk.Frame(main_frame)
        lista_frame.pack(fill='both', expand=True, pady=20)
        
        canvas = tk.Canvas(lista_frame, bg="#1a1a2e", highlightthickness=0)
        scrollbar = ttk.Scrollbar(lista_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        for aluno in alunos:
            aluno_id, nome, email = aluno
            
            card = ttk.Frame(scrollable_frame, style='Card.TFrame', padding=15)
            card.pack(fill='x', pady=5, padx=10)
            
            ttk.Label(card, text=f"👤 {nome}", font=('Arial', 12, 'bold')).pack(anchor='w')
            ttk.Label(card, text=f"📧 {email}", font=('Arial', 10)).pack(anchor='w')
            
            btn_frame = ttk.Frame(card)
            btn_frame.pack(anchor='w', pady=10)
            
            ttk.Button(btn_frame, text="📊 Ver Desempenho", 
                      command=lambda aid=aluno_id, nm=nome: self.ver_desempenho_aluno(aid, nm)).pack(side='left', padx=5)
            ttk.Button(btn_frame, text="📝 Registrar Falta", 
                      command=lambda aid=aluno_id, nm=nome: self.registrar_falta(aid, nm)).pack(side='left', padx=5)
            ttk.Button(btn_frame, text="✏️ Editar Nota", 
                      command=lambda aid=aluno_id, nm=nome: self.editar_nota_aluno(aid, nm)).pack(side='left', padx=5)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        ttk.Button(main_frame, text="◀️ Voltar", command=self.mostrar_menu_professor).pack(pady=10)
    
    def ver_desempenho_aluno(self, aluno_id, nome_aluno):
        """Visualiza desempenho detalhado do aluno"""
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=30, pady=30)
        
        ttk.Label(main_frame, text=f"📊 Desempenho de {nome_aluno}", 
                 style='Title.TLabel').pack(pady=20)
        
        conn = conectar()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT materia, acertos, total, porcentagem, data
            FROM desempenho WHERE aluno_id=? ORDER BY data DESC
        """, (aluno_id,))
        simulados = cursor.fetchall()
        
        cursor.execute("""
            SELECT data, quantidade, observacao
            FROM faltas WHERE aluno_id=? ORDER BY data DESC
        """, (aluno_id,))
        faltas = cursor.fetchall()
        
        conn.close()
        
        resumo_card = ttk.Frame(main_frame, style='Card.TFrame', padding=20)
        resumo_card.pack(fill='x', pady=10)
        
        total_simulados = len(simulados)
        total_faltas = sum([f[1] for f in faltas])
        
        ttk.Label(resumo_card, text=f"📚 Total de Simulados: {total_simulados}", 
                 font=('Arial', 12)).pack(anchor='w', pady=5)
        ttk.Label(resumo_card, text=f"❌ Total de Faltas: {total_faltas}", 
                 font=('Arial', 12), foreground='#ff4444').pack(anchor='w', pady=5)
        
        if simulados:
            ttk.Label(main_frame, text="📝 Histórico de Simulados", 
                     font=('Arial', 14, 'bold')).pack(pady=10)
            
            for sim in simulados[:10]:
                materia, acertos, total, porcentagem, data = sim
                
                sim_card = ttk.Frame(main_frame, padding=10)
                sim_card.pack(fill='x', pady=2)
                
                cor = '#00C851' if porcentagem >= 70 else '#ffbb33' if porcentagem >= 50 else '#ff4444'
                
                ttk.Label(sim_card, text=f"{materia}: {acertos}/{total} ({porcentagem:.1f}%) - {data}", 
                         font=('Arial', 10), foreground=cor).pack(anchor='w')
        
        if faltas:
            ttk.Label(main_frame, text="❌ Histórico de Faltas", 
                     font=('Arial', 14, 'bold')).pack(pady=10)
            
            for falta in faltas:
                data, qtd, obs = falta
                
                falta_card = ttk.Frame(main_frame, padding=10)
                falta_card.pack(fill='x', pady=2)
                
                texto = f"{data}: {qtd} falta(s)"
                if obs:
                    texto += f" - {obs}"
                
                ttk.Label(falta_card, text=texto, font=('Arial', 10)).pack(anchor='w')
        
        ttk.Button(main_frame, text="◀️ Voltar", command=self.tela_gerenciar_alunos).pack(pady=20)
    
    def registrar_falta(self, aluno_id, nome_aluno):
        """Registra falta de um aluno"""
        janela = tk.Toplevel(self.root)
        janela.title("Registrar Falta")
        janela.geometry("400x300")
        janela.configure(bg="#1a1a2e")
        
        frame = ttk.Frame(janela, padding=20)
        frame.pack(expand=True, fill='both')
        
        ttk.Label(frame, text=f"Registrar Falta - {nome_aluno}", 
                 font=('Arial', 14, 'bold'), foreground='#e94560').pack(pady=10)
        
        ttk.Label(frame, text="Quantidade de faltas:", font=('Arial', 11)).pack(pady=5)
        var_qtd = tk.IntVar(value=1)
        ttk.Spinbox(frame, from_=1, to=10, textvariable=var_qtd, width=20).pack(pady=5)
        
        ttk.Label(frame, text="Observação (opcional):", font=('Arial', 11)).pack(pady=5)
        entry_obs = ttk.Entry(frame, width=40)
        entry_obs.pack(pady=5)
        
        def salvar_falta():
            conn = conectar()
            cursor = conn.cursor()
            try:
                cursor.execute("""
                    INSERT INTO faltas (aluno_id, quantidade, observacao)
                    VALUES (?, ?, ?)
                """, (aluno_id, var_qtd.get(), entry_obs.get()))
                conn.commit()
                messagebox.showinfo("Sucesso", f"{var_qtd.get()} falta(s) registrada(s)!")
                janela.destroy()
            except Exception as e:
                messagebox.showerror("Erro", str(e))
            finally:
                conn.close()
        
        ttk.Button(frame, text="💾 Salvar Falta", command=salvar_falta).pack(pady=20)
        ttk.Button(frame, text="Cancelar", command=janela.destroy).pack()
    
    def editar_nota_aluno(self, aluno_id, nome_aluno):
        """Edita nota de um simulado do aluno"""
        conn = conectar()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, materia, acertos, total, porcentagem, data
            FROM desempenho WHERE aluno_id=? ORDER BY data DESC
        """, (aluno_id,))
        simulados = cursor.fetchall()
        conn.close()
        
        if not simulados:
            messagebox.showinfo("Info", "Este aluno não fez nenhum simulado ainda.")
            return
        
        janela = tk.Toplevel(self.root)
        janela.title("Editar Nota")
        janela.geometry("500x400")
        janela.configure(bg="#1a1a2e")
        
        frame = ttk.Frame(janela, padding=20)
        frame.pack(expand=True, fill='both')
        
        ttk.Label(frame, text=f"Editar Nota - {nome_aluno}", 
                 font=('Arial', 14, 'bold'), foreground='#e94560').pack(pady=10)
        
        ttk.Label(frame, text="Selecione o simulado:", font=('Arial', 11)).pack(pady=5)
        
        lista_frame = ttk.Frame(frame)
        lista_frame.pack(fill='both', expand=True, pady=10)
        
        var_simulado = tk.IntVar()
        
        for sim in simulados:
            sim_id, materia, acertos, total, porcentagem, data = sim
            texto = f"{materia} - {acertos}/{total} ({porcentagem:.1f}%) - {data}"
            ttk.Radiobutton(lista_frame, text=texto, variable=var_simulado, 
                           value=sim_id).pack(anchor='w', pady=2)
        
        ttk.Label(frame, text="Nova quantidade de acertos:", font=('Arial', 11)).pack(pady=5)
        var_novos_acertos = tk.IntVar(value=0)
        ttk.Spinbox(frame, from_=0, to=100, textvariable=var_novos_acertos, width=20).pack(pady=5)
        
        def salvar_edicao():
            simulado_id = var_simulado.get()
            if not simulado_id:
                messagebox.showwarning("Atenção", "Selecione um simulado!")
                return
            
            novos_acertos = var_novos_acertos.get()
            
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute("SELECT total FROM desempenho WHERE id=?", (simulado_id,))
            total = cursor.fetchone()[0]
            
            nova_porcentagem = (novos_acertos / total) * 100
            
            cursor.execute("""
                UPDATE desempenho 
                SET acertos=?, porcentagem=?
                WHERE id=?
            """, (novos_acertos, nova_porcentagem, simulado_id))
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Sucesso", f"Nota atualizada para {novos_acertos}/{total}!")
            janela.destroy()
        
        ttk.Button(frame, text="💾 Salvar Alteração", command=salvar_edicao).pack(pady=20)
        ttk.Button(frame, text="Cancelar", command=janela.destroy).pack()
    
    def tela_estatisticas_professor(self):
        """Estatísticas gerais do sistema"""
        self.limpar_tela()
        
        main_frame = ttk.Frame(self.root)
        main_frame.pack(expand=True, fill='both', padx=30, pady=20)
        
        ttk.Label(main_frame, text="📊 Estatísticas do Sistema", 
                 style='Title.TLabel').pack(pady=10)
        
        card = ttk.Frame(main_frame, style='Card.TFrame', padding=30)
        card.pack(pady=10)
        
        conn = conectar()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM alunos")
        total_alunos = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM desempenho")
        total_simulados = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM redacoes")
        total_redacoes = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM questoes WHERE gerado_ia=1")
        total_questoes_ia = cursor.fetchone()[0]
        
        cursor.execute("SELECT SUM(quantidade) FROM faltas")
        total_faltas = cursor.fetchone()[0] or 0
        
        conn.close()
        
        ttk.Label(card, text=f"👥 Total de Alunos: {total_alunos}", 
                 font=('Arial', 13)).pack(pady=5)
        ttk.Label(card, text=f"📝 Simulados Realizados: {total_simulados}", 
                 font=('Arial', 13)).pack(pady=5)
        ttk.Label(card, text=f"📄 Redações Corrigidas: {total_redacoes}", 
                 font=('Arial', 13)).pack(pady=5)
        ttk.Label(card, text=f"✨ Questões Geradas por IA: {total_questoes_ia}", 
                 font=('Arial', 13)).pack(pady=5)
        ttk.Label(card, text=f"❌ Total de Faltas Registradas: {total_faltas}", 
                 font=('Arial', 13)).pack(pady=5)
        
        ttk.Button(main_frame, text="◀️ Voltar", command=self.mostrar_menu_professor).pack(pady=15)

if __name__ == "__main__":
    root = tk.Tk()
    app = EnemMentorApp(root)
    root.mainloop()