def newton_raphson(f, f_prime, x0, tolerancia=1e-6, max_iter=100):
    """
    Encontra o zero de uma função usando o método de Newton-Raphson

    Parâmetros:
    f: função matemática
    f_prime: derivada de f
    x0: aproximação inicial
    tolerancia: critério de parada (erro máximo aceitável)
    max_iter: número máximo de iterações

    Retorna:
    x: aproximação da raiz
    iter: número de iterações realizadas
    """
    iter = 0
    x = x0

    while iter < max_iter:
        fx = f(x)
        fpx = f_prime(x)

        # Evita divisão por zero (derivada muito próxima de zero)
        if abs(fpx) < 1e-10:
            raise ValueError("Derivada muito próxima de zero. Método de Newton-Raphson falhou.")

        # Atualiza a aproximação (fórmula de Newton)
        x_next = x - fx / fpx

        # Critério de parada: valor da função próximo de zero ou mudança pequena na raiz
        if abs(f(x_next)) < tolerancia or abs(x_next - x) < tolerancia:
            return x_next, iter

        x = x_next
        iter += 1

    raise RuntimeError(f"Método não convergiu após {max_iter} iterações")