class Tarefa:

    def __init__(self, id, titulo, descricao, prioridade="Média"):

        self.id = id
        self.titulo = titulo
        self.descricao = descricao
        self.prioridade = prioridade

    def exibir(self):

        return f"{self.id} - {self.titulo} ({self.prioridade})"