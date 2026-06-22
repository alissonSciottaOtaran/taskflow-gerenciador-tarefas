from tarefa import Tarefa

tarefas = []

while True:

    print("\n===== TASKFLOW =====")
    print("1 - Criar tarefa")
    print("2 - Listar tarefas")
    print("3 - Editar tarefa")
    print("4 - Excluir tarefa")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        titulo = input("Título: ")
        descricao = input("Descrição: ")
        prioridade = input("Prioridade (Alta, Média ou Baixa): ")

        tarefa = Tarefa(
            len(tarefas) + 1,
            titulo,
            descricao,
            prioridade
        )

        tarefas.append(tarefa)

        print("Tarefa criada com sucesso!")

    elif opcao == "2":

        print("\nLista de tarefas:")

        for tarefa in tarefas:

            print(tarefa.exibir())

    elif opcao == "3":

        id_tarefa = int(input("ID da tarefa: "))

        for tarefa in tarefas:

            if tarefa.id == id_tarefa:

                tarefa.titulo = input("Novo título: ")
                tarefa.descricao = input("Nova descrição: ")
                tarefa.prioridade = input("Nova prioridade: ")

                print("Tarefa atualizada!")

    elif opcao == "4":

        id_tarefa = int(input("ID da tarefa: "))

        tarefas = [
            tarefa
            for tarefa in tarefas
            if tarefa.id != id_tarefa
        ]

        print("Tarefa removida!")

    elif opcao == "5":

        break

    else:

        print("Opção inválida!")