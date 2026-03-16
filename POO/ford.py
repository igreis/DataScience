from entities import Carro

class Ford(Carro):

    def __init__(self, marca, modelo, ano, horsepower):
        super().__init__(marca, modelo, ano, horsepower) # chama o construtor da classe pai(Carro)

    # polimorfismo: método exibir_infos pode ser sobrescrito por classes filhas para exibir informações específicas
    # utiliza-se polimorfismo para ser modular e reutilizar código, permitindo que cada classe filha tenha sua própria implementação.
    # usar um unico nome de metodo
    def exibir_infos(self):
        print(f"{self.marca} {self.modelo} {self.ano} {"Ligado" if self.ligado else "Desligado"} Possui o Horsepower: {self.get_horsepower()}");

fordLancer = Ford("Ford", "Lancer", 2020, 300)
fordLancer.ligar()
fordLancer.exibir_infos()