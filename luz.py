class Iluminacion:
    def __init__(self, tipo, consumo, ubicacion):
        self.tipo = tipo
        self.consumo= consumo
        self.ubicacion = ubicacion

    def encender(self):
        print(f"Luz encendida en {self.ubicacion}.")

    def apagar(self):
        print(f"Luz apagada en {self.ubicacion}.")

class LamparaInteligente(Iluminacion):
    def __init__(self, tipo, consumo, ubicacion, compatible):
        super().__init__(tipo, consumo, ubicacion)
        self.compatible_con = compatible

    def cambiar_color(self, nuevo_color):
        print(f"Cambiando color a {nuevo_color} mediante {self.compatible_con}.")

# --- INSTANCIA ---
foco_sala = LamparaInteligente("E27", 9, "Dormitorio", "Alexa")
foco_sala.encender()      
foco_sala.apagar()             
foco_sala.cambiar_color("rosa") 