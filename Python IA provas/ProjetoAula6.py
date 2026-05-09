tarefas = []

def adicionar_tarefa(descricao, prioridade, categoria):
    """Adiciona uma nova tarefa à lista"""
    tarefa = {
        "descricao": descricao,
        "prioridade": prioridade,
        "categoria": categoria
    }
    tarefas.append(tarefa)

def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
        return
    for i, t in enumerate(tarefas, 1):
        print(f"{i}. {t['descricao']} | Prioridade: {t['prioridade']} | Categoria: {t['categoria']}")

def remover_tarefa(indice):
    if 0 <= indice < len(tarefas):
        tarefas.pop(indice)
        print("Tarefa removida com sucesso!")
    else:
        print("Índice inválido.")

def menu():
    print("\n===== GERENCIADOR DE TAREFAS =====")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Remover tarefa")
    print("4 - Categorias existentes")
    print("0 - Sair")

def main():
    categorias = set() 
    prioridades = ("alta", "media", "baixa") 

    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            descricao = input("Descrição da tarefa: ")
            prioridade = input("Prioridade (alta/media/baixa): ").lower()
            if prioridade not in prioridades:
                print("Prioridade inválida. Use alta, media ou baixa.")
                continue
            categoria = input("Categoria: ")
            categorias.add(categoria) 
            adicionar_tarefa(descricao, prioridade, categoria)

        elif opcao == "2":
            listar_tarefas()

        elif opcao == "3":
            listar_tarefas()
            if tarefas:
                try:
                    indice = int(input("Digite o número da tarefa que deseja remover: ")) - 1
                    remover_tarefa(indice)
                except ValueError:
                    print("Entrada inválida. Digite apenas números.")

        elif opcao == "4":
            if categorias:
                print("Categorias cadastradas:", ", ".join(categorias))
            else:
                print("Nenhuma categoria cadastrada.")

        elif opcao == "0":
            print("Saindo... Até logo!")
            break
        else:
            print("Opção inválida, tente novamente.")

if __name__ == "__main__":
    main()
