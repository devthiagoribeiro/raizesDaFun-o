import flet as ft
from logica import CalculadoraRaizes
import numpy as np
import matplotlib.pyplot as plt

class RootFinderApp:
    def __init__(self):
        self.calculadora = CalculadoraRaizes()
        # Inicializar as referências
        self.a_input = ft.Ref[ft.TextField]()
        self.b_input = ft.Ref[ft.TextField]()
        self.x0_newton = ft.Ref[ft.TextField]()
        self.x0_secante = ft.Ref[ft.TextField]()
        self.x1_secante = ft.Ref[ft.TextField]()

    def main(self, page: ft.Page):
        # Configurações da página
        page.title = "Calculadora de Raízes"
        page.theme_mode = ft.ThemeMode.DARK
        page.padding = 20
        page.bgcolor = "#1a1a1a"
        page.window.width = 900        
        page.window.height = 1000       
        page.window.resizable = False 
        page.update()        
        # Estilo dos campos de texto
        field_style = {
            "bgcolor": "#2d2d2d",
            "color": "#ffffff",
            "border_color": "#4CAF50",
            "cursor_color": "#4CAF50",
            "focused_border_color": "#69F0AE",
            "focused_bgcolor": "#333333"
        }

        # Campos de entrada
        self.func_input = ft.TextField(
            label="Função f(x)",
            hint_text="Ex: x**3 - x - 1",
            width=600,
            on_blur=self.suggest_interval,  # Adicionar evento on_blur
            **field_style
        )
        
        self.tol_input = ft.TextField(
            label="Tolerância",
            value="1e-6",
            width=290,
            **field_style
        )
        
        self.max_iter_input = ft.TextField(
            label="Máximo de Iterações",
            value="100",
            width=290,
            **field_style
        )
        
        # Container para intervalos
        interval_container = ft.Container(
            content=ft.Column([
                ft.Text("Intervalo [a, b]", size=16, color="#4CAF50", text_align=ft.TextAlign.CENTER),
                ft.Row(
                    [
                        ft.TextField(label="a", width=150, ref=self.a_input, **field_style),
                        ft.TextField(label="b", width=150, ref=self.b_input, **field_style)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20
                )
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=10,
            border=ft.border.all(1, "#4CAF50"),
            border_radius=10,
            width=600
        )
        
        # Container para estimativas iniciais
        estimates_container = ft.Container(
            content=ft.Column([
                ft.Text("Estimativas Iniciais", size=16, color="#4CAF50", text_align=ft.TextAlign.CENTER),
                ft.Row(
                    [
                        ft.TextField(label="Newton-Raphson x0", width=150, ref=self.x0_newton, **field_style),
                        ft.TextField(label="Secante x0", width=150, ref=self.x0_secante, **field_style),
                        ft.TextField(label="Secante x1", width=150, ref=self.x1_secante, **field_style)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20
                )
            ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
            padding=10,
            border=ft.border.all(1, "#4CAF50"),
            border_radius=10,
            width=600
        )

        # Tabela de resultados
        self.results_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Método", size=14)),
                ft.DataColumn(ft.Text("Raiz", size=14)),
                ft.DataColumn(ft.Text("Iterações", size=14)),
                ft.DataColumn(ft.Text("Tempo (ms)", size=14)),
                ft.DataColumn(ft.Text("|f(raiz)|", size=14))
            ],
            bgcolor="#2d2d2d",
            border=ft.border.all(1, "#000000"),
            border_radius=10,
            heading_row_color="#333333"
        )

        # Envolver a tabela em um container
        results_container = ft.Container(
            content=self.results_table,
            width=800,  # Largura desejada
            padding=10,
            border=ft.border.all(1, "#4CAF50"),
            border_radius=10,
        )

        # Botões
        calculate_btn = ft.ElevatedButton(
            "Calcular",
            on_click=self.calculate,
            style=ft.ButtonStyle(
                color="#ffffff",
                bgcolor="#4CAF50",
                shadow_color="#69F0AE"
            )
        )

        self.plot_btn = ft.ElevatedButton(
            "Ver Gráfico",
            on_click=self.show_plot,
            disabled=True,
            style=ft.ButtonStyle(
                color="#ffffff",
                bgcolor="#4CAF50",
                shadow_color="#69F0AE"
            )
        )

        # Layout principal
        page.add(
            ft.Column([
                ft.Text("Calculadora de Raízes", size=30, color="#4CAF50", text_align=ft.TextAlign.CENTER),
                self.func_input,
                ft.Row(
                    [self.tol_input, self.max_iter_input],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20
                ),
                interval_container,
                estimates_container,
                ft.Row(
                    [calculate_btn, self.plot_btn],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20
                ),
                results_container  # Usar o container ao invés da tabela direta
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=20,
            expand=True
            )
        )

    def calculate(self, e):
        try:
            # Limpar tabela
            self.results_table.rows.clear()
            
            # Preparar função
            self.calculadora.prepare_function(self.func_input.value)
            
            # Preparar parâmetros
            params = {
                'tol': float(self.tol_input.value),
                'max_iter': int(self.max_iter_input.value),
                'a': float(self.a_input.current.value),
                'b': float(self.b_input.current.value),
                'x0_newton': float(self.x0_newton.current.value),
                'x0_secante': float(self.x0_secante.current.value),
                'x1_secante': float(self.x1_secante.current.value)
            }
            
            # Calcular raízes
            results = self.calculadora.calculate_roots(params)
            
            # Atualizar tabela
            for result in results:
                self.results_table.rows.append(
                    ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(result['method'])),
                            ft.DataCell(ft.Text(result['root'])),
                            ft.DataCell(ft.Text(str(result['iterations']))),
                            ft.DataCell(ft.Text(result['time'])),
                            ft.DataCell(ft.Text(result['precision']))
                        ]
                    )
                )
            
            # Habilitar botão do gráfico
            self.plot_btn.disabled = False
            e.page.update()  # Usar e.page em vez de page
            
        except Exception as error:
            e.page.dialog = ft.AlertDialog(
                title=ft.Text("Erro"),
                content=ft.Text(str(error))
            )
            e.page.dialog.open = True
            e.page.update()

    def show_plot(self, e):
        if not self.calculadora.roots or not self.calculadora.f:
            return
            
        # Criar figura do matplotlib
        plt.figure(figsize=(10, 8))
        
        # Plotar função
        x_min = float(self.a_input.current.value) - 1
        x_max = float(self.b_input.current.value) + 1
        x = np.linspace(x_min, x_max, 1000)
        y = [self.calculadora.f(xi) for xi in x]
        plt.plot(x, y, '-', color='#4CAF50', label='f(x)', linewidth=2)
        
        # Plotar raízes
        colors = {
            'Bissecção': '#FF5252',
            'Falsa Posição': '#69F0AE',
            'Newton-Raphson': '#FF9800',
            'Secante': '#2196F3'
        }
        
        for method, root in self.calculadora.roots.items():
            if isinstance(root, (int, float)):
                plt.plot(root, self.calculadora.f(root), '*', 
                        color=colors.get(method, '#ffffff'),
                        label=f'Raiz {method}', markersize=15)
        
        # Configurar gráfico
        plt.grid(True, alpha=0.3)
        plt.title('Gráfico da Função com Raízes', pad=20, fontsize=14)
        plt.xlabel('x', fontsize=12)
        plt.ylabel('f(x)', fontsize=12)
        
        # Adicionar linhas de origem em azul
        plt.axhline(y=0, color='blue', linestyle='-', alpha=0.3)
        plt.axvline(x=0, color='blue', linestyle='-', alpha=0.3)
        
        # Ajustar legenda
        plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        
        # Ajustar layout
        plt.tight_layout()
        
        # Mostrar gráfico
        plt.show()
        
        # Atualizar a página do Flet
        e.page.update()

    def suggest_interval(self, e):
        """Sugere um intervalo quando o usuário sai do campo de função"""
        try:
            if self.func_input.value:  # Verifica se há uma função digitada
                # Preparar função
                self.calculadora.prepare_function(self.func_input.value)
                
                # Buscar intervalo
                interval = self.calculadora.find_interval()
                
                if interval:
                    # Atualizar os campos de intervalo
                    self.a_input.current.value = str(interval[0])
                    self.b_input.current.value = str(interval[1])
                    
                    # Mostrar mensagem de sucesso
                    e.page.show_snack_bar(
                        ft.SnackBar(
                            content=ft.Text(
                                f"Intervalo sugerido: [{interval[0]}, {interval[1]}]\n"
                                f"f({interval[0]}) = {self.calculadora.f(interval[0]):.6f}\n"
                                f"f({interval[1]}) = {self.calculadora.f(interval[1]):.6f}"
                            ),
                            bgcolor="#4CAF50"
                        )
                    )
                    
                    e.page.update()
                    
        except Exception as error:
            if self.func_input.value.strip():  # Só mostra erro se houver algo digitado
                e.page.dialog = ft.AlertDialog(
                    title=ft.Text("Erro"),
                    content=ft.Text(f"Erro ao avaliar função: {str(error)}")
                )
                e.page.dialog.open = True
                e.page.update()

def main():
    app = RootFinderApp()
    ft.app(target=app.main)

if __name__ == "__main__":
    main()