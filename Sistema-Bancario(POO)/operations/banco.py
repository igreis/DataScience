# importando clients
from entities.client import Client
from entities.conta import Conta
from entities.contacorrente import ContaCorrente
from entities.contaPoupanca import ContaPoupanca
from exceptions.exceptions import ContaInexistente


class Banco:
    def __init__(self, nome: str) -> Client:
        self.nome = nome
        self._clients = {}
        self._contas = {}

    def add_clients(self, name, cpf):
    
        if cpf in self._clients:
            print("Cliente ja existe")
            return None
        
        new_client = Client(name, cpf)
        self._clients[cpf] = new_client

        return new_client
    
    def add_conta(self, cliente: Client, tipo: str) -> Conta:
        print(type(tipo))
        numero_conta = Conta.get_total_contas() + 1

        if tipo.lower() == 'corrente':
            print('entrei')
            nova_conta = ContaCorrente(numero_conta, cliente=cliente)
        elif tipo.lower() == 'poupanca':
            nova_conta = ContaPoupanca(numero_conta, cliente=cliente)
        else:
            print("Tipo de conta invalida")
            return None
        
        self._contas[numero_conta] = nova_conta

        cliente.add_conta(nova_conta)
        print(f"Conta {tipo} numero {numero_conta} criada para o cliente {cliente.name}.")

        return nova_conta
    
    def search_conta(self, numero_conta: int) -> Conta:
        conta = self._contas.get(numero_conta)

        if not conta:
            print('Conta inexistente')
            raise ContaInexistente
        return conta
