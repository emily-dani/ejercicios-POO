class Puerta:
    def __init__(self, material, color, grosor_compatible):
        self.material = material
        self.color = color
        self.grosor_compatible = grosor_compatible

    def instalar(self):
        print(f"{self.material} instalado en la puerta.")

    def aceitar(self):
        print("Mecanismo lubricado para evitar ruidos.")

class CerraduraElectronica(Puerta):
    def __init__(self, material, color, grosor_compatible, bateria):
        super().__init__(material, color, grosor_compatible)
        self.bateria = bateria

    def desbloquear_con_huella(self):
        print(f"Huella reconocida. Cerradura {self.color} desbloqueada.")

# --- INSTANCIA ---
mi_chapa = CerraduraElectronica("Acero", "rosa", "40mm", "Pilas AA")
mi_chapa.instalar() 
mi_chapa.aceitar()                 
mi_chapa.desbloquear_con_huella()  