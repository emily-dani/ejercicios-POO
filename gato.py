class felino:
    def __init__(self,name,color,raza):
        self.name= name
        self.color= color
        self.raza= raza

    def sonido(self):
        print("el felino",self.name,"esta haciendo un sonido")

    def rasguñar(self):
        print("el felino",self.name,"esta raguñando")
    


felino1=felino("mani","blanco","siames")
felino1.sonido()
felino1.rasguñar()

class gato(felino):
    def __init__(self,tamaño):
        self.tamaño= tamaño
        
    def dormir(self):
        print("el gato",self.tamaño,"esta durmiendo")

gato1=gato("pequeño")
gato1.dormir()
felino1.sonido()
felino1.rasguñar()




