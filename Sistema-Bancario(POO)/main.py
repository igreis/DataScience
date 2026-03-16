from operations.banco import Banco
from exceptions.exceptions import (ContaInexistente, SaldoInsuficienteError)

def menu_principal():
    print("\n--- Sistem Bancario Digital ---\n")
    print("1. Adicionar Cliente")
    print("2. Criar Conta")
    print("3. Acessar Conta")
    print("4. Sair")

    return input("Escolha uma opcao")

def menu_banco(banco):
    try:
        num_conta = int(input("Digite o numero da conta"))
        conta = banco.search_conta(num_conta)
        
        while True:
            print(f"\n--- Operacoes para Conta numero {num_conta} ---\n")
            print(f"Cliente: {conta._cliente.name} | Saldo: R${conta.saldo}")
            print("1. Depositar")
            print("2. Sacar")
            print("3. Ver extrato")
            print("4. Voltar ao Menu Principal")

            opcao = int(input("Escolha uma opcao"))

            if opcao == 1:
                valor = int(input("Digite o valor para depositar"))
                conta.deposito(valor)

            if opcao == 2:
                valor = int(input("Digite o valor para sacar"))
                try:
                    conta.sacar(valor)
                except SaldoInsuficienteError as e:
                    print(f"Error: {e}")


    except ContaInexistente as e:
        print(f'Erro: {e}')

def main():
    banco = Banco('Frsistemas')

    while True:
        opcao = int(menu_principal())

        if opcao == 1:
            name = input("Digite o nome")
            cpf = input("Digite o CPF")

            new_client = banco.add_clients(name, cpf)
            print((f"Cliente {new_client.name} adicionado") if new_client else "Cliente nao adicionado")

        if opcao == 2:
            cpf = input('Digite o CPF do cliente para vincular conta.')
            cliente = banco._clients.get(cpf)
            if cliente:
                tipo = input("Digite o tipo da conta(corrente/poupanca)")
                conta = banco.add_conta(cliente=cliente, tipo=tipo)
                if not conta:
                    print("Erro ao criar conta")
                    return
                print("Conta criada com sucesso")
            else:
                print("CPF invalido")
            
        elif opcao == 3:
            menu_banco(banco)

        if opcao == 4:
            break

if __name__ == "__main__":
    main()