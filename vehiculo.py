class Vehiculo:
    def __init__(self, marca, modelo, año):
        self.marca = marca
        self.modelo = modelo
        self.año = año

    def encender(self):
        print(f"El {self.marca} {self.modelo} ha encendido el motor.")

    def frenar(self):
        print(f"El vehículo {self.marca} está frenando.")

class Automovil(Vehiculo):
    def __init__(self, marca, modelo, año, puertas):
        super().__init__(marca, modelo, año)
        self.puertas = puertas

    def abrir_cajuela(self):
        print(f"La cajuela del {self.modelo} de {self.puertas} puertas está abierta.")

auto1 = Automovil("Toyota", "Corolla", 2024, 4)
auto1.encender()    
auto1.frenar()    
auto1.abrir_cajuela()  