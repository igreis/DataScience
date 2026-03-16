from .conta import Conta
from datetime import datetime
from exceptions.exceptions import SaldoInsuficienteError

class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite: float = 500.0):
        super().__init__(numero, cliente)
        self.limite = limite

    def sacar(self, valor: float):

        saldo_disponivel = self._saldo + self.limite
        if saldo_disponivel < valor:
            print('Valor saque indisponivel')
            raise SaldoInsuficienteError(saldo_atual=saldo_disponivel, valor_saque=valor)            
            return
        
        self._saldo -= valor
        self._historico.append((datetime.now(), f"Retirada de R${valor:.2f}"))
        print(f"Retirada de R${valor} realizada com sucesso")