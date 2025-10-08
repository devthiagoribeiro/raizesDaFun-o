import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
from logica import CalculadoraRaizes

class RootFinderGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de Raízes")
        self.root.geometry("800x600")
        
        # Instanciar calculadora
        self.calculadora = CalculadoraRaizes()
        
        # Variáveis para armazenar os resultados
        self.roots = {}
        self.f = None
        self.f_prime = None
        
        # Frame principal
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Entradas
        ttk.Label(main_frame, text="Função f(x):").grid(row=0, column=0, sticky=tk.W)
        self.func_entry = ttk.Entry(main_frame, width=50)
        self.func_entry.grid(row=0, column=1, columnspan=2, pady=5)
        self.func_entry.bind('<FocusOut>', self.suggest_interval)  # Adicionar evento focus out
        
        ttk.Label(main_frame, text="Tolerância:").grid(row=1, column=0, sticky=tk.W)
        self.tol_entry = ttk.Entry(main_frame)
        self.tol_entry.insert(0, "1e-6")
        self.tol_entry.grid(row=1, column=1, pady=5)
        
        ttk.Label(main_frame, text="Máximo de iterações:").grid(row=2, column=0, sticky=tk.W)
        self.max_iter_entry = ttk.Entry(main_frame)
        self.max_iter_entry.insert(0, "100")
        self.max_iter_entry.grid(row=2, column=1, pady=5)
        
        # Frame para intervalos
        interval_frame = ttk.LabelFrame(main_frame, text="Intervalo [a, b]", padding="5")
        interval_frame.grid(row=3, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        ttk.Label(interval_frame, text="a:").grid(row=0, column=0)
        self.a_entry = ttk.Entry(interval_frame, width=10)
        self.a_entry.grid(row=0, column=1)
        
        ttk.Label(interval_frame, text="b:").grid(row=0, column=2)
        self.b_entry = ttk.Entry(interval_frame, width=10)
        self.b_entry.grid(row=0, column=3)
        
        # Frame para estimativas
        estimate_frame = ttk.LabelFrame(main_frame, text="Estimativas Iniciais", padding="5")
        estimate_frame.grid(row=4, column=0, columnspan=3, pady=10, sticky=(tk.W, tk.E))
        
        ttk.Label(estimate_frame, text="Newton-Raphson x0:").grid(row=0, column=0)
        self.x0_newton_entry = ttk.Entry(estimate_frame, width=10)
        self.x0_newton_entry.grid(row=0, column=1)
        
        ttk.Label(estimate_frame, text="Secante x0:").grid(row=1, column=0)
        self.x0_secante_entry = ttk.Entry(estimate_frame, width=10)
        self.x0_secante_entry.grid(row=1, column=1)
        
        ttk.Label(estimate_frame, text="Secante x1:").grid(row=1, column=2)
        self.x1_secante_entry = ttk.Entry(estimate_frame, width=10)
        self.x1_secante_entry.grid(row=1, column=3)
        
        # Botão Calcular
        ttk.Button(main_frame, text="Calcular", command=self.calculate).grid(row=5, column=0, columnspan=3, pady=10)
        
        # Tabela de resultados
        self.result_table = ttk.Treeview(main_frame, columns=("Método", "Raiz", "Iterações", "Tempo (ms)", "|f(raiz)|"), 
                                       show="headings", height=4)
        self.result_table.grid(row=6, column=0, columnspan=3, pady=10)
        
        # Configurar cabeçalhos da tabela
        for col in self.result_table["columns"]:
            self.result_table.heading(col, text=col, anchor="center")
            self.result_table.column(col, width=150, anchor="center")
        
        # Botão Ver Gráfico
        self.plot_button = ttk.Button(main_frame, text="Ver Gráfico", command=self.show_plot)
        self.plot_button.grid(row=7, column=0, columnspan=3, pady=10)
        self.plot_button.state(['disabled'])  # Inicialmente desabilitado
        
    def calculate(self):
        try:
            # Limpar tabela
            for item in self.result_table.get_children():
                self.result_table.delete(item)
            
            # Preparar função e derivada
            self.calculadora.prepare_function(self.func_entry.get())
            
            # Preparar parâmetros
            params = {
                'tol': float(self.tol_entry.get()),
                'max_iter': int(self.max_iter_entry.get()),
                'a': float(self.a_entry.get()),
                'b': float(self.b_entry.get()),
                'x0_newton': float(self.x0_newton_entry.get()),
                'x0_secante': float(self.x0_secante_entry.get()),
                'x1_secante': float(self.x1_secante_entry.get())
            }
            
            # Calcular raízes
            results = self.calculadora.calculate_roots(params)
            
            # Atualizar tabela
            for result in results:
                self.result_table.insert("", "end", values=(
                    result['method'],
                    result['root'],
                    result['iterations'],
                    result['time'],
                    result['precision']
                ))
            
            # Habilitar botão do gráfico se houver resultados
            if self.calculadora.roots:
                self.plot_button.state(['!disabled'])
            
        except Exception as e:
            messagebox.showerror("Erro", str(e))
    
    def show_plot(self):
        if not self.calculadora.roots or not self.calculadora.f:
            return
        
        # Criar nova janela para o gráfico
        plot_window = tk.Toplevel(self.root)
        plot_window.title("Gráfico da Função")
        plot_window.geometry("800x600")
        
        # Criar figura
        fig = Figure(figsize=(8, 6))
        ax = fig.add_subplot(111)
        
        # Determinar limites do gráfico
        all_x = [float(self.a_entry.get()), float(self.b_entry.get())] + list(self.calculadora.roots.values())
        x_min, x_max = min(all_x) - 1, max(all_x) + 1
        
        # Plotar função
        x = np.linspace(x_min, x_max, 1000)
        y = [self.calculadora.f(xi) for xi in x]
        ax.plot(x, y, 'b-', label='f(x)')
        
        # Plotar raízes
        colors = {'Bissecção': 'red', 'Falsa Posição': 'green', 
                 'Newton-Raphson': 'purple', 'Secante': 'orange'}
        
        for method, root in self.calculadora.roots.items():
            if isinstance(root, (int, float)):
                ax.plot(root, self.calculadora.f(root), '*', 
                       color=colors.get(method, 'black'),
                       label=f'Raiz {method}', markersize=10)
        
        # Configurar gráfico
        ax.axhline(y=0, color='k', linestyle='-', alpha=0.3)
        ax.axvline(x=0, color='k', linestyle='-', alpha=0.3)
        ax.grid(True, alpha=0.3)
        ax.set_title('Gráfico da Função com Raízes Encontradas por Cada Método')
        ax.set_xlabel('x')
        ax.set_ylabel('f(x)')
        ax.legend()
        
        # Adicionar canvas à janela
        canvas = FigureCanvasTkAgg(fig, master=plot_window)
        canvas.draw()
        
        # Adicionar barra de navegação
        toolbar = NavigationToolbar2Tk(canvas, plot_window)
        toolbar.update()
        
        # Empacotar widgets
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        toolbar.pack()
    
    def find_interval(self, f, search_range=10):
        """
        Encontra um intervalo [a,b] onde f(a) e f(b) têm sinais opostos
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

    def suggest_interval(self, event=None):
        """
        Calcula e sugere um intervalo quando o usuário termina de digitar a função
        """
        try:
            self.calculadora.prepare_function(self.func_entry.get())
            interval = self.calculadora.find_interval()
            
            if interval:
                self.a_entry.delete(0, tk.END)
                self.b_entry.delete(0, tk.END)
                self.a_entry.insert(0, str(interval[0]))
                self.b_entry.insert(0, str(interval[1]))
                
        except Exception as e:
            if self.func_entry.get().strip():
                messagebox.showerror("Erro", f"Erro ao avaliar função: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = RootFinderGUI(root)
    root.mainloop()