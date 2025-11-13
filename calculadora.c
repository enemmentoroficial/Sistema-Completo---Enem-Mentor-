#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

double somar(double a, double b) { 
    return a + b; 
}

double subtrair(double a, double b) { 
    return a - b; 
}

double multiplicar(double a, double b) { 
    return a * b; 
}

double dividir(double a, double b) {
    if (b == 0) {
        printf("ERRO: Divisao por zero!\n");
        return 0;
    }
    return a / b;
}

double potencia(double base, double exp) { 
    return pow(base, exp); 
}

double raiz_quadrada(double num) {
    if (num < 0) {
        printf("ERRO: Raiz de numero negativo!\n");
        return 0;
    }
    return sqrt(num);
}

double porcentagem(double valor, double percent) { 
    return (valor * percent) / 100.0; 
}

double seno(double angulo) {
    return sin(angulo * M_PI / 180.0);
}

double cosseno(double angulo) {
    return cos(angulo * M_PI / 180.0);
}

double tangente(double angulo) {
    return tan(angulo * M_PI / 180.0);
}

double logaritmo(double num) {
    if (num <= 0) {
        printf("ERRO: Logaritmo de numero negativo ou zero!\n");
        return 0;
    }
    return log(num);
}

double logaritmo_base10(double num) {
    if (num <= 0) {
        printf("ERRO: Logaritmo de numero negativo ou zero!\n");
        return 0;
    }
    return log10(num);
}

double fatorial(int n) {
    double resultado = 1;
    int i;
    
    if (n < 0) return 0;
    if (n == 0 || n == 1) return 1;
    
    for (i = 2; i <= n; i++) {
        resultado *= i;
    }
    return resultado;
}

int main(int argc, char *argv[]) {
    char *operacao;
    double resultado;
    
    if (argc < 2) {
        printf("USO: calculadora <operacao> [numeros]\n");
        printf("Operacoes: soma, subtracao, multiplicacao, divisao, potencia, raiz, porcentagem, fatorial, seno, cosseno, tangente, log, log10\n");
        return 1;
    }

    operacao = argv[1];
    resultado = 0;

    if (strcmp(operacao, "soma") == 0 && argc == 4) {
        resultado = somar(atof(argv[2]), atof(argv[3]));
        printf("%.2f\n", resultado);
    }
    else if (strcmp(operacao, "subtracao") == 0 && argc == 4) {
        resultado = subtrair(atof(argv[2]), atof(argv[3]));
        printf("%.2f\n", resultado);
    }
    else if (strcmp(operacao, "multiplicacao") == 0 && argc == 4) {
        resultado = multiplicar(atof(argv[2]), atof(argv[3]));
        printf("%.2f\n", resultado);
    }
    else if (strcmp(operacao, "divisao") == 0 && argc == 4) {
        resultado = dividir(atof(argv[2]), atof(argv[3]));
        printf("%.2f\n", resultado);
    }
    else if (strcmp(operacao, "potencia") == 0 && argc == 4) {
        resultado = potencia(atof(argv[2]), atof(argv[3]));
        printf("%.2f\n", resultado);
    }
    else if (strcmp(operacao, "raiz") == 0 && argc == 3) {
        resultado = raiz_quadrada(atof(argv[2]));
        printf("%.2f\n", resultado);
    }
    else if (strcmp(operacao, "porcentagem") == 0 && argc == 4) {
        resultado = porcentagem(atof(argv[2]), atof(argv[3]));
        printf("%.2f\n", resultado);
    }
    else if (strcmp(operacao, "fatorial") == 0 && argc == 3) {
        resultado = fatorial(atoi(argv[2]));
        printf("%.0f\n", resultado);
    }
    else if (strcmp(operacao, "seno") == 0 && argc == 3) {
        resultado = seno(atof(argv[2]));
        printf("%.6f\n", resultado);
    }
    else if (strcmp(operacao, "cosseno") == 0 && argc == 3) {
        resultado = cosseno(atof(argv[2]));
        printf("%.6f\n", resultado);
    }
    else if (strcmp(operacao, "tangente") == 0 && argc == 3) {
        resultado = tangente(atof(argv[2]));
        printf("%.6f\n", resultado);
    }
    else if (strcmp(operacao, "log") == 0 && argc == 3) {
        resultado = logaritmo(atof(argv[2]));
        printf("%.6f\n", resultado);
    }
    else if (strcmp(operacao, "log10") == 0 && argc == 3) {
        resultado = logaritmo_base10(atof(argv[2]));
        printf("%.6f\n", resultado);
    }
    else {
        printf("ERRO: Operacao invalida ou numero incorreto de argumentos!\n");
        return 1;
    }

    return 0;
}
