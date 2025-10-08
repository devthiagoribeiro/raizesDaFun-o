def bisseccao(f, a, b, tolerancia=1e-6, max_iter=100):
    """
    Encontra o zero de uma função usando o método da bissecção

    Parâmetros:
    f: função matemática
    a: limite inferior do intervalo
    b: limite superior do intervalo
    tolerancia: critério de parada (erro máximo aceitável)
    max_iter: número máximo de iterações

    Retorna:
    x: aproximação da raiz (ponto médio)
    iter: número de iterações realizadas
    """
    fa = f(a)
    fb = f(b)

    # Verifica se extremos já são raízes
    if abs(fa) < 0:
        return a, 0
    if abs(fb) < 0:
        return b, 0

    # Verifica condição necessária para bissecção (sinal oposto)
    if fa * fb > 0:
        raise ValueError("Os valores f(a) e f(b) devem ter sinais opostos (fa * fb < 0).")
    
    iter = 0
    while iter < max_iter:
        m = (a + b) / 2.0
        fm = f(m)

        # Critério de parada: valor da função próximo de zero ou intervalo suficientemente pequeno
        if abs(fm) < tolerancia or (b - a) / 2.0 < tolerancia:
            return m, iter

        # Decide em qual subintervalo a raiz está (sinal oposto)
        if fa * fm < 0:
            b = m
            fb = fm
        else:
            a = m
            fa = fm

        iter += 1

    raise RuntimeError(f"Método não convergiu após {max_iter} iterações")