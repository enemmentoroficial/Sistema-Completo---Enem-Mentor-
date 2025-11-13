import subprocess
import os
import platform
import math

class CalculadoraC:
    def __init__(self):
        self.usar_c = False
        if platform.system() == "Windows":
            self.executavel = "calculadora.exe"
        else:
            self.executavel = "./calculadora"
        
        if os.path.exists(self.executavel):
            self.usar_c = True
        else:
            try:
                self._compilar()
                self.usar_c = True
            except:
                self.usar_c = False
    
    def _compilar(self):
        try:
            gcc_paths = [
                "gcc",
                r"C:\MinGW2\bin\gcc.exe",
                r"C:\MinGW\bin\gcc.exe",
                r"C:\Program Files (x86)\Dev-Cpp\MinGW64\bin\gcc.exe",
                r"C:\msys64\mingw64\bin\gcc.exe"
            ]
            
            gcc_cmd = None
            for gcc in gcc_paths:
                try:
                    subprocess.run([gcc, "--version"], capture_output=True, check=True)
                    gcc_cmd = gcc
                    break
                except:
                    continue
            
            if not gcc_cmd:
                raise FileNotFoundError("GCC não encontrado")
            
            if platform.system() == "Windows":
                cmd = [gcc_cmd, "calculadora.c", "-o", "calculadora.exe", "-lm"]
            else:
                cmd = [gcc_cmd, "calculadora.c", "-o", "calculadora", "-lm"]
            subprocess.run(cmd, check=True, capture_output=True)
        except:
            raise FileNotFoundError("GCC não encontrado ou erro na compilação")
    
    def _executar(self, *args):
        if self.usar_c:
            try:
                comando = [self.executavel] + [str(arg) for arg in args]
                resultado = subprocess.run(comando, capture_output=True, text=True, check=True)
                return float(resultado.stdout.strip())
            except:
                raise ValueError("Erro na operação")
        else:
            return self._executar_python(*args)
    
    def somar(self, a, b):
        return self._executar("soma", a, b)
    
    def subtrair(self, a, b):
        return self._executar("subtracao", a, b)
    
    def multiplicar(self, a, b):
        return self._executar("multiplicacao", a, b)
    
    def dividir(self, a, b):
        return self._executar("divisao", a, b)
    
    def potencia(self, base, exp):
        return self._executar("potencia", base, exp)
    
    def raiz_quadrada(self, num):
        return self._executar("raiz", num)
    
    def porcentagem(self, valor, percent):
        return self._executar("porcentagem", valor, percent)
    
    def fatorial(self, n):
        return int(self._executar("fatorial", int(n)))
    
    def seno(self, angulo):
        return self._executar("seno", angulo)
    
    def cosseno(self, angulo):
        return self._executar("cosseno", angulo)
    
    def tangente(self, angulo):
        return self._executar("tangente", angulo)
    
    def logaritmo(self, num):
        return self._executar("log", num)
    
    def logaritmo_base10(self, num):
        return int(self._executar("log10", int(num)))
    
    def _executar_python(self, operacao, *args):
        if operacao == "soma":
            return float(args[0]) + float(args[1])
        elif operacao == "subtracao":
            return float(args[0]) - float(args[1])
        elif operacao == "multiplicacao":
            return float(args[0]) * float(args[1])
        elif operacao == "divisao":
            if float(args[1]) == 0:
                raise ValueError("Divisão por zero")
            return float(args[0]) / float(args[1])
        elif operacao == "potencia":
            return math.pow(float(args[0]), float(args[1]))
        elif operacao == "raiz":
            if float(args[0]) < 0:
                raise ValueError("Raiz de número negativo")
            return math.sqrt(float(args[0]))
        elif operacao == "porcentagem":
            return (float(args[0]) * float(args[1])) / 100.0
        elif operacao == "fatorial":
            return float(math.factorial(int(args[0])))
        elif operacao == "seno":
            return math.sin(math.radians(float(args[0])))
        elif operacao == "cosseno":
            return math.cos(math.radians(float(args[0])))
        elif operacao == "tangente":
            return math.tan(math.radians(float(args[0])))
        elif operacao == "log":
            if float(args[0]) <= 0:
                raise ValueError("Logaritmo de número negativo ou zero")
            return math.log(float(args[0]))
        elif operacao == "log10":
            if float(args[0]) <= 0:
                raise ValueError("Logaritmo de número negativo ou zero")
            return math.log10(float(args[0]))

if __name__ == "__main__":
    calc = CalculadoraC()
    print(f"10 + 5 = {calc.somar(10, 5)}")
    print(f"2^3 = {calc.potencia(2, 3)}")
    print(f"√16 = {calc.raiz_quadrada(16)}")
    print(f"5! = {calc.fatorial(5)}")