from abc import ABC, abstractmethod
from datetime import datetime


class Conta(ABC):

    _total_contas = 0

    def __init__(self, numero: int, cliente):
        self._numero = numero
        self._saldo = 0.0
        self._cliente = cliente
        self._historico = []
        Conta._total_contas += 1

    @property
    def saldo(self):
        return self._saldo
    
    @classmethod
    def get_total_contas(cls):
        return cls._total_contas
    
    def deposito(self, valor: float):
        if valor > 0:
            self._saldo += valor

            self._historico.append((datetime.now(), f'Deposito de R${valor:.2f}'))
            print(f"Deposito de R${valor} realizado com sucesso.")

        else:
            print("Valor de deposito invalido")

    @abstractmethod
    def sacar(self, valor:float):
        if valor <= 0:
            print("Saque indisponivel")
            return
        
        

