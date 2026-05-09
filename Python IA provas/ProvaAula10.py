import flet as ft

def main(page: ft.Page):
    page.title = "Formulário de Contato"
    page.padding = 20

    nome = ft.TextField(label="Nome", width=400)
    email = ft.TextField(label="Email", width=400)
    mensagem = ft.TextField(
        label="Mensagem",
        multiline=True,
        min_lines=3,
        max_lines=5,
        width=400
    )

    confirmacao = ft.Text(
        value="",
        color="green",
        weight=ft.FontWeight.BOLD
    )

    def enviar_formulario(e):
        print("Nome:", nome.value)
        print("Email:", email.value)
        print("Mensagem:", mensagem.value)

        confirmacao.value = "Formulário enviado com sucesso!"
        page.update()

    botao_enviar = ft.ElevatedButton(
        text="Enviar",
        on_click=enviar_formulario
    )

    page.add(
        ft.Column(
            controls=[
                nome,
                email,
                mensagem,
                botao_enviar,
                confirmacao
            ],
            spacing=15
        )
    )

ft.app(target=main)
