import flet as ft

def main(page: ft.Page):
    page.title = "Minha Lista de Tarefas"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER 
    nova_tarefa = ft.TextField(hint_text="O que precisa ser feito?", expand=True)
    lista_tarefas = ft.Column()

    def adicionar_clique(e):
        if nova_tarefa.value != "": 
            lista_tarefas.controls.append(ft.Checkbox(label=nova_tarefa.value))
            nova_tarefa.value = ""
            page.update()

    botao_adicionar = ft.ElevatedButton("Adicionar", on_click=adicionar_clique)
    page.add(
        ft.Text("Lista de Tarefas", size=30, weight=ft.FontWeight.BOLD),
        ft.Row([nova_tarefa, botao_adicionar]),
        lista_tarefas
    )

ft.app(target=main)