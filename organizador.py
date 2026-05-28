class Organizador:
    def __init__(self, estantes, peso, material):
        self.estantes = estantes
        self.peso = peso
        self.material = material

    def organizar_objetos(self):
        print(f"Distribuyendo objetos en los {self.estantes} estantes de {self.material}.")

    def soporte(self):
        print(f"Verificando que no se superen los {self.peso}kg de límite.")

class AlacenaModular(Organizador):
    def __init__(self, estantes, peso, material, tipo_puerta):
        super().__init__(estantes, peso, material)
        self.tipo_puerta = tipo_puerta

    def cerrar_puertas(self):
        print(f"Cerrando las puertas de tipo '{self.tipo_puerta}' para ocultar la despensa.")

# --- INSTANCIA ---
mueble_cocina = AlacenaModular(5, 80, "Madera", "Corrediza")
mueble_cocina.organizar_objetos() 
mueble_cocina.soporte() 
mueble_cocina.cerrar_puertas()     