class Aluno:
    def __init__(self, nome):
        self.nome = nome

    def estudar(self):
        print(f"{self.nome} está estudando!")


# Criando objeto
a1 = Aluno("Carlos")

# Chamando o método
a1.estudar()