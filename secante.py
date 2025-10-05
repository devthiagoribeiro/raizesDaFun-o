def secante(f, x0, x1, tolerancia=1e-6, max_iter=100):
    """
    Encontra o zero de uma função usando o método da secante
    
    Parâmetros:
    f: função matemática
    x0: primeira aproximação
    x1: segunda aproximação
    tolerancia: critério de parada (erro máximo aceitável)
    max_iter: número máximo de iterações
    
    Retorna:
    x: aproximação da raiz
    iter: número de iterações realizadas
    """
    
    iter = 0
    while iter < max_iter:
        fx0 = f(x0)
        fx1 = f(x1)

        # Evita divisão por zero
        if abs(fx1 - fx0) < 1e-10:
            raise ValueError("Divisão por zero: f(x1) - f(x0) muito próximo de zero")
        
        # Calcula a próxima aproximação usando a fórmula da secante
        x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
        
        # Verifica se atingiu a tolerância desejada
        if abs(f(x2)) < tolerancia:
            return x2, iter
        
        # Atualiza os pontos para a próxima iteração
        x0 = x1
        x1 = x2
        
        iter += 1
    
    raise RuntimeError(f"Método não convergiu após {max_iter} iterações")