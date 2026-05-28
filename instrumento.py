class Instrumento:
    def __init__(self, tipo, material, afinacion):
        self.tipo = tipo
        self.material = material
        self.afinacion = afinacion

    def afinar(self):
        print(f"Ajustando las notas a afinación {self.afinacion}.")

    def limpiar(self):
        print(f"Limpiando el cuerpo de {self.material} del instrumento.")

class Guitarra(Instrumento):
    def __init__(self, tipo, material, afinacion, num_cuerdas):
        super().__init__(tipo, material, afinacion)
        self.num_cuerdas = num_cuerdas

    def tocar_solo(self):
        print(f"Tocando un solo en la guitarra de {self.num_cuerdas} cuerdas.")

guitarra1 = Guitarra("Cuerda", "Madera", "Estándar E", 6)
guitarra1.afinar()  
guitarra1.limpiar()  
guitarra1.tocar_solo()   