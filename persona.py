class Persona:
    def __init__(self, nombre, edad, dni):
        self.nombre = nombre
        self.edad = edad
        self.dni = dni

    def caminar(self):
        print(f"{self.nombre} está caminando.")

    def hablar(self):
        print(f"{self.nombre} dice: ¡Hola!")

class Empleado(Persona):
    def __init__(self, nombre, edad, dni, salario):
        super().__init__(nombre, edad, dni)
        self.salario = salario

    def trabajar(self):
        print(f"{self.nombre} está trabajando para ganar su sueldo de ${self.salario}.")

# --- INSTANCIAS ---
empleado1 = Empleado("Ana", 30, "12345678A", 2500)
empleado1.hablar()   
empleado1.caminar() 
empleado1.trabajar()  