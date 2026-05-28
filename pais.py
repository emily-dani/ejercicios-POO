class Pais:
    def __init__(self, nombre, poblacion, idioma_oficial):
        self.nombre = nombre
        self.poblacion = poblacion
        self.idioma_oficial = idioma_oficial

    def celebrar_fiesta_nacional(self):
        print(f"Los {self.poblacion} habitantes de {self.nombre} celebran su cultura.")

    def emitir_pasaporte(self):
        print(f"Pasaporte oficial impreso en idioma {self.idioma_oficial}.")

class PaisMegadiverso(Pais):
    def __init__(self, nombre, poblacion, idioma_oficial, porcentaje_biodiversidad):
        super().__init__(nombre, poblacion, idioma_oficial)
        self.porcentaje_biodiversidad = porcentaje_biodiversidad

    def proteger_reserva_natural(self):
        print(f"{self.nombre} resguarda el {self.porcentaje_biodiversidad}% de las especies del planeta.")

pais1 = PaisMegadiverso("Colombia", "51 millones", "Español", 10)
pais1.celebrar_fiesta_nacional() 
pais1.emitir_pasaporte()  
pais1.proteger_reserva_natural()  