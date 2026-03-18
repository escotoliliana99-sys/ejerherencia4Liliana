#referenciar la clase que hereda
from clases.herencia1.animales import Animal

class Gato(Animal):
    
    def __init__(self, especie, nombre, velocidad):
        super().__init__(especie, nombre)
        self.velocidad=velocidad

    def __str__(self):
        return super().__str__()+""+str(self.velocidad)
    #metrodo funcional
    def maullar(self):
        print("gato maullando")