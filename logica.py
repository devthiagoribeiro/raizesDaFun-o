from sympy import symbols, sympify # Para manipulação simbólica
import time # Para medir o tempo de execução
# Importar os métodos numéricos
from methods.bisseccao import bisseccao 
from methods.falsaPosicao import falsa_posicao
from methods.newton_raphson import newton_raphson
from methods.secante import secante

# Classe principal para calcular raízes
class CalculadoraRaizes:
    def __init__(self):
        self.f = None # Função
        self.f_prime = None # Derivada da função
        self.roots = {} # Dicionário para armazenar raízes por método

    def prepare_function(self, func_str):
        """Prepara a função e sua derivada"""
        x = symbols('x') # Definir a variável simbólica
        expr = sympify(func_str) # Converter string para expressão simbólica
        expr_prime = expr.diff(x) # Derivar a expressão
        
        self.f = lambda x_val: float(expr.subs(x, x_val)) # Função numérica
        self.f_prime = lambda x_val: float(expr_prime.subs(x, x_val)) # Derivada numérica
        
        return self.f, self.f_prime # Retornar as funções para verificação

    def calculate_roots(self, params):
        """
        Calcula as raízes usando todos os métodos
        
        params: dicionário com os parâmetros necessários
        returns: lista de resultados por método
        """
        results = [] # Lista para armazenar resultados
        self.roots.clear() # Limpar raízes anteriores
        
        # Lista de métodos
        # função lambda para encapsular chamadas de função com parâmetros diferentes
        methods = [
            ("Bissecção", lambda: bisseccao(self.f, params['a'], params['b'], 
                                          params['tol'], params['max_iter'])),
            ("Falsa Posição", lambda: falsa_posicao(self.f, params['a'], params['b'], 
                                                   params['tol'], params['max_iter'])),
            ("Newton-Raphson", lambda: newton_raphson(self.f, self.f_prime, 
                                                    params['x0_newton'], params['tol'], 
                                                    params['max_iter'])),
            ("Secante", lambda: secante(self.f, params['x0_secante'], 
                                      params['x1_secante'], params['tol'], 
                                      params['max_iter']))
        ]
        
        # Executar métodos
        for method_name, method_func in methods:
            try:
                start_time = time.perf_counter() # Início do tempo
                root, iterations = method_func() # Chamar o método
                end_time = time.perf_counter() # Fim do tempo
                
                exec_time = (end_time - start_time) * 1000 # Tempo em ms
                precision = abs(self.f(root)) # Precisão da raiz
                
                # Armazenar resultado do método em um dicionário para usar na tabela
                result = {
                    'method': method_name,
                    'root': f"{root:.6f}",
                    'iterations': iterations,
                    'time': f"{exec_time:.3f}",
                    'precision': f"{precision:.2e}",
                    'success': True
                }
                
                self.roots[method_name] = root # Armazenar a raiz encontrada para plotagem posterior

            # Capturar erros e armazenar falhas    
            except Exception as e:
                result = {
                    'method': method_name,
                    'root': "Falhou",
                    'iterations': str(e),
                    'time': "-",
                    'precision': "-",
                    'success': False
                }
            
            results.append(result) # Adicionar resultado à lista
        
        return results

    def find_interval(self, search_range=10):
        """Encontra um intervalo [a,b] onde f(a) e f(b) têm sinais opostos"""
        if not self.f:
            return None

        # Buscar intervalos dentro do range especificado    
        for a in range(-search_range, search_range): 
            for b in range(a + 1, search_range + 1):
                try:
                    fa = self.f(a)
                    fb = self.f(b)
                    if fa * fb < 0:
                        return a, b
                except:
                    continue
        return None