class Carro:

    def __init__(self, marca, modelo, ano, horsepower):
        self.marca = marca;
        self.modelo = modelo;
        self.ano = ano;
        self._velocidade = 0; # atributo protegido _
        self.__horsepower = horsepower; # atribuito privado __
        self.ligado = False;
    
    # metoo getter para acessar o atributo protegido _velocidade
    def get_velocidade(self):
        return self._velocidade;

    def get_horsepower(self):
        return self.__horsepower;

    # metedo setter para alterar o atributo protegido _velocidade
    def acelerar(self, incremento):
        if self.ligado:
            self._velocidade += incremento;
            print(f"{self.modelo} acelerou para {self._velocidade} km/h.");
        else:
            print(f"{self.modelo} está desligado. Ligue o carro para acelerar.");

    def ligar(self):
        if not self.ligado:
            self.ligado = True;
            print(f"{self.modelo} ligado.");
        else:
            print(f"{self.modelo} já está ligado.");

    def desligar(self):
        if self.ligado:
            self.ligado = False;
            print(f"{self.modelo} desligado.");
        else:
            print(f"{self.modelo} já está desligado.");

    # polimorfismo: método exibir_infos pode ser sobrescrito por classes filhas para exibir informações específicas
    # utiliza-se polimorfismo para ser modular e reutilizar código, permitindo que cada classe filha tenha sua própria implementação.
    # usar um unico nome de metodo
    def exibir_infos(self):
        print(f'Marca: {self.marca} Modelo: {self.modelo} Ano: {self.ano} {self.ligado} Status: {"Ligado" if self.ligado else "Desligado"}');

