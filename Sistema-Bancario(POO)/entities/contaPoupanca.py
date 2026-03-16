from .conta import Conta
from datetime import datetime
from exceptions.exceptions import SaldoInsuficienteError

class ContaPoupanca(Conta):
    def __init__(self, numero, cliente):
        super().__init__(numero, cliente)

    def sacar(self, valor:float):
        if valor > self._saldo:

            print("Saldo insuficiente")
            raise SaldoInsuficienteError
            return
        
        self._saldo -= valor
        self._historico.append((datetime.now(), f"Retirada de R${valor:.2f}"))
        print(f"Retirada de R${valor} realizada com sucesso")