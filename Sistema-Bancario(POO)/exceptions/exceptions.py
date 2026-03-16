class SaldoInsuficienteError(Exception):
    def __init__(self, saldo_atual, valor_saque, msg="Saldo insuficiente para realizar o saque"):
        self.saldo_atual = saldo_atual
        self.valor_saque = valor_saque
        self.msg = f"{msg} Saldo atual: R${saldo_atual}, Tentativa de saque: R${valor_saque}"
        super().__init__(self.msg)

class ContaInexistente(Exception):
    def __init__(self, numero_conta, msg="A conta especifica nao foi encontrada"):
        self.numero_conta = numero_conta
        self.msg = f"{self.msg} Numero da conta {self.numero_conta}"
        super().__init__(self.msg)

        