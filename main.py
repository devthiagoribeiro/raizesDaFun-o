from sympy import symbols, sympify
import numpy as np
import matplotlib.pyplot as plt
from prettytable import PrettyTable
import time

# Importando os métodos dos outros arquivos
from bisseccao import bisseccao
from falsaPosicao import falsa_posicao
from newton_raphson import newton_raphson
from secante import secante

def plot_all_roots(f, roots_dict, x_min, x_max):
    """
    Plota o gráfico da função com todas as raízes encontradas
    
    Parâmetros:
    f: função matemática
    roots_dict: dicionário com os métodos e suas raízes
    x_min, x_max: limites do intervalo para plotagem
    """
    x = np.linspace(x_min, x_max, 1000)
    y = [f(xi) for xi in x]
    
    plt.figure(figsize=(12, 8))
    plt.plot(x, y, 'b-', label='f(x)')
    
    # Cores diferentes para cada método
    colors = {'Bissecção': 'red', 'Falsa Posição': 'green', 
             'Newton-Raphson': 'purple', 'Secante': 'orange'}
    
    # Plota cada raiz com cor diferente
    for method, root in roots_dict.items():
        plt.plot(root, f(root), '*', color=colors[method], 
                label=f'Raiz {method}', markersize=10)
    
    plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
    plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)
    plt.grid(True, alpha=0.3)
    plt.title('Gráfico da Função com Raízes Encontradas por Cada Método')
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.legend()
    plt.show()

def find_interval(f, search_range=10):
    """
    Encontra um intervalo [a,b] onde f(a) e f(b) têm sinais opostos
    
    Parâmetros:
    f: função matemática
    search_range: range de busca (-search_range até +search_range)
    
    Retorna:
    tuple (a,b) ou None se não encontrar
    """
    for a in range(-search_range, search_range):
        for b in range(a + 1, search_range + 1):
            try:
                fa = f(a)
                fb = f(b)
                if fa * fb < 0:
                    return a, b
            except:
                continue
    return None

def main():
    print("=== Encontrando Raízes por Diferentes Métodos ===")
    print("\nDigite a função matemática (use 'x' como variável):")
    print("Exemplo: x**3 - x - 1")
    funcao_str = input("f(x) = ")
    
    try:
        # Preparando a função e sua derivada
        x = symbols('x')
        expr = sympify(funcao_str)
        expr_prime = expr.diff(x)
        
        f = lambda x_val: float(expr.subs(x, x_val))
        f_prime = lambda x_val: float(expr_prime.subs(x, x_val))

        # Parâmetros comuns
        tol = input("\nDigite a tolerância (padrão: 1e-6): ")
        if tol == '':
            tol = 1e-6
        else:
            tol = float(tol)
        max_iter = input("Digite o número máximo de iterações: ")
        if max_iter == '':
            max_iter = 100
        else:
            max_iter = int(max_iter)
        
        # Parâmetros para métodos do intervalo
        print("\nPara Bissecção e Falsa Posição:")
        # Busca por um intervalo válido
        interval = find_interval(f)
        if interval:
            print(f"Sugestão de intervalo: [{interval[0]}, {interval[1]}]\n")
        else:
            print("Não foi possível encontrar um intervalo adequado automaticamente.\n")
            print("Por favor, forneça o intervalo manualmente.")
        a = float(input("Digite o limite inferior do intervalo (a): "))
        b = float(input("Digite o limite superior do intervalo (b): "))
        
        # Parâmetros para Newton-Raphson
        print("\nPara Newton-Raphson:")
        x0_newton = float(input("Digite a estimativa inicial (x0): "))
        
        # Parâmetros para Secante
        print("\nPara o método da Secante:")
        x0_secante = float(input("Digite a primeira estimativa (x0): "))
        x1_secante = float(input("Digite a segunda estimativa (x1): "))
        
        # Tabela para resultados
        table = PrettyTable()
        table.field_names = ["Método", "Raiz", "Iterações", 
                           "Tempo (ms)", "|f(raiz)|"]
        
        # Dicionário para armazenar as raízes
        roots = {}
        
        # Execução dos métodos
        methods = [
            ("Bissecção", lambda: bisseccao(f, a, b, tol, max_iter)),
            ("Falsa Posição", lambda: falsa_posicao(f, a, b, tol, max_iter)),
            ("Newton-Raphson", lambda: newton_raphson(f, f_prime, x0_newton, tol, max_iter)),
            ("Secante", lambda: secante(f, x0_secante, x1_secante, tol, max_iter))
        ]
        
        for method_name, method_func in methods:
            try:
                start_time = time.perf_counter()
                root, iterations = method_func()
                end_time = time.perf_counter()
                
                exec_time = (end_time - start_time) * 1000  # conversão para ms
                precision = abs(f(root))
                
                table.add_row([
                    method_name,
                    f"{root:.6f}",
                    iterations,
                    f"{exec_time:.3f}",
                    f"{precision:.2e}"
                ])
                
                roots[method_name] = root
                
            except Exception as e:
                table.add_row([method_name, "Falhou", str(e), "-", "-"])
        
        print("\nResultados:")
        print(table)
        
        input("\nPressione Enter para ver o gráfico com todas as raízes...")
        
        # Plotagem do gráfico com todas as raízes
        x_min = min(a, b) - 1
        x_max = max(a, b) + 1
        plot_all_roots(f, roots, x_min, x_max)
        
    except Exception as e:
        print(f"\nErro ao executar o programa: {e}")

if __name__ == "__main__":
    main()
