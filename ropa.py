class Ropa:
    def __init__(self, talla, material, color):
        self.talla = talla
        self.material = material
        self.color = color

    def ensuciar(self):
        print(f"La prenda {self.color} se ha manchado.")

    def lavar(self):
        print(f"Lavando la prenda de {self.material} cuidadosamente.")

class Chompa(Ropa):
    def __init__(self, talla, material, color, tiene_capucha):
        super().__init__(talla, material, color)
        self.tiene_capucha = tiene_capucha

    def abrigar(self):
        print(f"Te pones la chompa de color {self.color} para cubrirte del frio.")

# --- INSTANCIAS ---
abrigo1 = Chompa("L", "Cuero", "Negro", False)
abrigo1.ensuciar()  
abrigo1.lavar()
abrigo1.abrigar()   