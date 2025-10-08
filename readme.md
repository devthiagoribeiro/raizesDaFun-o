# Métodos Numéricos para Encontrar Raízes

Este repositório apresenta **3 exemplos práticos de cálculo de raízes de funções**, aplicando **quatro métodos numéricos** para comparação de resultados:

* **Bisseção**
* **Falsa Posição**
* **Newton-Raphson**
* **Secante**

Cada função possui:

* Intervalo sugerido (para Bisseção e Falsa Posição)
* Estimativas iniciais (para Newton-Raphson e Secante)
* Tolerância e limite de iterações padronizados

Um dos exemplos é **aplicado à engenharia**.

---

## 🧮 Exemplo 1 — Função Polinomial

**Função:**
f(x) = x³ - x - 2

**Derivada:**
f'(x) = 3x² - 1

**Raiz esperada (aproximada):** x ≈ 1,521

**Parâmetros sugeridos:**

| Método         | Parâmetros       |
| -------------- | ---------------- |
| Bisseção       | Intervalo [1, 2] |
| Falsa Posição  | Intervalo [1, 2] |
| Newton-Raphson | x₀ = 1.5         |
| Secante        | x₀ = 1, x₁ = 2   |

---

## ⚙️ Exemplo 2 — Função Transcendental

**Função:**
f(x) = e^(-x) - x

**Derivada:**
f'(x) = -e^(-x) - 1

**Raiz esperada (aproximada):** x ≈ 0,5671

**Parâmetros sugeridos:**

| Método         | Parâmetros       |
| -------------- | ---------------- |
| Bisseção       | Intervalo [0, 1] |
| Falsa Posição  | Intervalo [0, 1] |
| Newton-Raphson | x₀ = 0,5         |
| Secante        | x₀ = 0, x₁ = 1   |

---

## 🧱 Exemplo 3 — Problema Aplicado à Engenharia

**Situação:**
Em um sistema mecânico amortecido, o deslocamento **y(t)** é dado por:

> y(t) = 10 * e^(-0.5t) * cos(2t)

Queremos determinar o instante **t** em que o deslocamento cai para **metade do valor inicial**:
y(t) = 5

**Função:**
f(t) = 10 * e^(-0.5t) * cos(2t) - 5

**Derivada:**
f'(t) = 10 * e^(-0.5t) * [-0.5 * cos(2t) - 2 * sin(2t)]

**Raiz esperada (aproximada):** t ≈ 0,35 s

**Parâmetros sugeridos:**

| Método         | Parâmetros         |
| -------------- | ------------------ |
| Bisseção       | Intervalo [0, 1]   |
| Falsa Posição  | Intervalo [0, 1]   |
| Newton-Raphson | t₀ = 0,3           |
| Secante        | t₀ = 0,2, t₁ = 0,5 |

---

## 🚀 Como Executar

1. Clone o repositório:

   ```bash
   git clone https://github.com/usuario/metodos-numericos-raizes.git
   cd metodos-numericos-raizes
   ```

2. Execute um dos exemplos:

   ```bash
   python3 comparacao_resultados.py
   ```

---

## 📚 Referências

* Chapra, S. C., & Canale, R. P. *Métodos Numéricos para Engenheiros*, 7ª edição.
* Burden, R. L., & Faires, J. D. *Análise Numérica*, 10ª edição.
