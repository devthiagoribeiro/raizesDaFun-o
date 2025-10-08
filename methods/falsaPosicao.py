def falsa_posicao(f, a, b, tolerancia=1e-6, max_iter=100):
    """
    Encontra o zero de uma função usando o método da falsa posição
    
    Parâmetros:
    f: função matemática
    a: limite inferior do intervalo
    b: limite superior do intervalo
    tolerancia: critério de parada (erro máximo aceitável)
    max_iter: número máximo de iterações
    
    Retorna:
    x: aproximação da raiz
    iter: número de iterações realizadas
    """
    
    if f(a) * f(b) >= 0:
        raise ValueError("A função deve ter sinais opostos nos pontos a e b")
    
    iter = 0
    while iter < max_iter:
        # Calcula o ponto x usando a fórmula da falsa posição
        x = (a * f(b) - b * f(a)) / (f(b) - f(a))
        
        # Verifica se atingiu a tolerância desejada
        if abs(f(x)) < tolerancia:
            return x, iter
        
        # Atualiza o intervalo [a,b]
        if f(x) * f(a) < 0:
            b = x
        else:
            a = x
            
        iter += 1
    
    raise RuntimeError(f"Método não convergiu após {max_iter} iterações")
