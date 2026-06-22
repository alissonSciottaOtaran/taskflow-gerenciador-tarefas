from src.tarefa import Tarefa

def test_criar_tarefa():

    tarefa = Tarefa(
        1,
        "Estudar Engenharia de Software",
        "Revisar conteúdo",
        "Alta"
    )

    assert tarefa.titulo == "Estudar Engenharia de Software"
    assert tarefa.prioridade == "Alta"