class Veiculo:
    def __init__(self, nome): #__init__ é um construtor usado pra criar um novo objeto a partir de uma classe
        self.nome = nome
#self é para atribuir valores a classe
    def __str__(self):
        return f"{self.nome} (Veículo)"


class VeiculoSemMotor(Veiculo):
    def __init__(self, nome):
        super().__init__(nome)

    def __str__(self):
        return f"{self.nome} (Veículo sem motor)"


class VeiculoMotorizado(Veiculo):
    def __init__(self, nome, potencia):
        super().__init__(nome)
        self.potencia = potencia

    def __str__(self):
        return f"{self.nome} (Motorizado, {self.potencia}cv)"

#classificação por numero de rodas
class VeiculoDuasRodas:
    rodas = 2


class VeiculoQuatroRodas:
    rodas = 4


class VeiculoMaisDeQuatroRodas:
    rodas = 6  # exemplo

#veiculos sem motor

class Bicicleta(VeiculoSemMotor, VeiculoDuasRodas):
    def __init__(self, nome):
        super().__init__(nome)

    def __str__(self):
        return f"{self.nome} (Bicicleta, {self.rodas} rodas, sem motor)"


class Moto(VeiculoMotorizado, VeiculoDuasRodas):
    def __init__(self, nome, potencia):
        VeiculoMotorizado.__init__(self, nome, potencia)

    def __str__(self):
        return f"{self.nome} (Moto, {self.rodas} rodas, {self.potencia}cv)"


class Carro(VeiculoMotorizado, VeiculoQuatroRodas):
    def __init__(self, nome, potencia):
        VeiculoMotorizado.__init__(self, nome, potencia)

    def __str__(self):
        return f"{self.nome} (Carro, {self.rodas} rodas, {self.potencia}cv)"


class Camionete(VeiculoMotorizado, VeiculoQuatroRodas):
    def __init__(self, nome, potencia):
        VeiculoMotorizado.__init__(self, nome, potencia)

    def __str__(self):
        return f"{self.nome} (Camionete, {self.rodas} rodas, {self.potencia}cv)"


class Caminhao(VeiculoMotorizado, VeiculoMaisDeQuatroRodas):
    def __init__(self, nome, potencia):
        VeiculoMotorizado.__init__(self, nome, potencia)

    def __str__(self):
        return f"{self.nome} (Caminhão, {self.rodas}+ rodas, {self.potencia}cv)"
