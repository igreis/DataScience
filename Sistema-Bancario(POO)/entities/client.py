class Client:
    def __init__(self, name: str, cpf: str):
        self.name = name
        self.cpf = cpf
        self.contas = []

    def add_conta(self, conta):
        self.contas.append(conta)

    def __str__(self):
        return f"Client: {self.name}, CPF: {self.cpf}, Contas: {len(self.contas)}"