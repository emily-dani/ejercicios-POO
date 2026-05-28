class UtensilioCocina:
    def __init__(self, material, tipo, tamaño):
        self.material = material
        self.tipo = tipo
        self.tamaño = tamaño

    def lavar(self):
        print(f"Lavando el utensilio de {self.material} con esponja suave.")

    def guardar(self):
        print("Guardando el utensilio el mueble.")

class Sarten(UtensilioCocina):
    def __init__(self, material, tipo, tamaño, capas_teflon):
        super().__init__(material, tipo, tamaño)
        self.capas_teflon = capas_teflon

    def freir_huevo(self):
        print(f"Friendo un huevo en el sartén de {self.tamaño}cm sin que se pegue gracias al teflón.")

mi_sarten = Sarten("Aluminio", "Baquelita", 28, 3)
mi_sarten.lavar()   
mi_sarten.guardar()      
mi_sarten.freir_huevo()  