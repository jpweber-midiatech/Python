import flet as ft
import uuid
from datetime import date

class Cliente:
    def __init__(self, nome, telefone, email):
        self.id = str(uuid.uuid4())[:8]
        self.nome = nome
        self.telefone = telefone
        self.email = email


class Quarto:
    def __init__(self, numero, tipo, preco):
        self.numero = numero
        self.tipo = tipo
        self.preco = preco
        self.disponivel = True


class Reserva:
    def __init__(self, cliente, quarto, checkin, checkout):
        self.cliente = cliente
        self.quarto = quarto
        self.checkin = checkin
        self.checkout = checkout
        self.status = "Ativa"


class GerenciadorDeReservas:
    def __init__(self):
        self.clientes = []
        self.quartos = []
        self.reservas = []

    def adicionar_cliente(self, cliente):
        self.clientes.append(cliente)

    def adicionar_quarto(self, quarto):
        self.quartos.append(quarto)

    def quartos_disponiveis(self):
        return [q for q in self.quartos if q.disponivel]

    def criar_reserva(self, cliente, quarto, checkin, checkout):
        if quarto.disponivel:
            reserva = Reserva(cliente, quarto, checkin, checkout)
            quarto.disponivel = False
            self.reservas.append(reserva)
            return reserva

    def cancelar_reserva(self, reserva):
        reserva.status = "Cancelada"
        reserva.quarto.disponivel = True



def main(page: ft.Page):
    page.title = "Refúgio dos Sonhos"
    page.padding = 20

    gerenciador = GerenciadorDeReservas()

    gerenciador.adicionar_quarto(Quarto(101, "Single", 250))
    gerenciador.adicionar_quarto(Quarto(102, "Double", 350))
    gerenciador.adicionar_quarto(Quarto(201, "Suite", 600))

    gerenciador.adicionar_cliente(Cliente("Ana Souza", "119999999", "ana@email.com"))
    gerenciador.adicionar_cliente(Cliente("Carlos Lima", "118888888", "carlos@email.com"))

    container = ft.Container()


    def tela_quartos():
        lista = ft.Column()
        for q in gerenciador.quartos:
            status = "Disponível" if q.disponivel else "Ocupado"
            lista.controls.append(
                ft.Text(f"Quarto {q.numero} | {q.tipo} | R$ {q.preco} | {status}")
            )

        return ft.Column([
            ft.Text("🏨 Quartos", size=22, weight="bold"),
            lista,
            ft.Row([
                ft.ElevatedButton("Nova Reserva", on_click=lambda e: mostrar(tela_reserva)),
                ft.ElevatedButton("Reservas", on_click=lambda e: mostrar(tela_reservas)),
                ft.ElevatedButton("Clientes", on_click=lambda e: mostrar(tela_clientes)),
            ])
        ], spacing=15)

    def tela_reservas():
        lista = ft.Column()
        for r in gerenciador.reservas:
            lista.controls.append(
                ft.Row([
                    ft.Text(f"{r.cliente.nome} | Quarto {r.quarto.numero} | {r.status}"),
                    ft.ElevatedButton(
                        "Cancelar",
                        on_click=lambda e, res=r: cancelar_reserva(res)
                    )
                ])
            )

        return ft.Column([
            ft.Text("📅 Reservas", size=22, weight="bold"),
            lista,
            ft.ElevatedButton("Voltar", on_click=lambda e: mostrar(tela_quartos))
        ])

    def tela_reserva():
        cliente_dd = ft.Dropdown(
            label="Cliente",
            options=[ft.dropdown.Option(c.nome) for c in gerenciador.clientes]
        )

        quarto_dd = ft.Dropdown(
            label="Quarto",
            options=[ft.dropdown.Option(str(q.numero)) for q in gerenciador.quartos_disponiveis()]
        )

        def confirmar(e):
            cliente = next(c for c in gerenciador.clientes if c.nome == cliente_dd.value)
            quarto = next(q for q in gerenciador.quartos if str(q.numero) == quarto_dd.value)
            gerenciador.criar_reserva(cliente, quarto, date.today(), date.today())
            mostrar(tela_reservas)

        return ft.Column([
            ft.Text("📝 Nova Reserva", size=22, weight="bold"),
            cliente_dd,
            quarto_dd,
            ft.ElevatedButton("Confirmar", on_click=confirmar),
            ft.ElevatedButton("Voltar", on_click=lambda e: mostrar(tela_quartos))
        ], spacing=15)

    def tela_clientes():
        lista = ft.Column()
        for c in gerenciador.clientes:
            lista.controls.append(
                ft.Text(f"{c.nome} | {c.telefone} | {c.email}")
            )

        nome = ft.TextField(label="Nome")
        telefone = ft.TextField(label="Telefone")
        email = ft.TextField(label="Email")

        def adicionar(e):
            gerenciador.adicionar_cliente(Cliente(nome.value, telefone.value, email.value))
            mostrar(tela_clientes)

        return ft.Column([
            ft.Text("👤 Clientes", size=22, weight="bold"),
            lista,
            ft.Text("Adicionar Cliente", weight="bold"),
            nome, telefone, email,
            ft.ElevatedButton("Adicionar", on_click=adicionar),
            ft.ElevatedButton("Voltar", on_click=lambda e: mostrar(tela_quartos))
        ], spacing=10)


    def cancelar_reserva(reserva):
        gerenciador.cancelar_reserva(reserva)
        mostrar(tela_reservas)

    def mostrar(tela):
        container.content = tela()
        page.update()

    page.add(container)
    mostrar(tela_quartos)

ft.app(target=main)
