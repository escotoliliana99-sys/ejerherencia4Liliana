#Referenciar la clase
from clases.herencia2.peces import Pez
from clases.herencia2.perros import Perro
from clases.herencia2.gatos import Gato

def main():
    #crear objeto de la clase
    pz=Pez("payaso","nemo","con defecto") #Aquí van los valores de las propiedades
    #imprimir el objeto
    print(pz)
    #Llamada a los metodos funcionales
    pz.respirar()
    pz.nadar()
    
    #crear el objeto
    pr=Perro("yaqui", "cooper",23)
    print(pz)
    pr.respirar()
    pr.ladrar()
    
    gt=Gato("persa","figaro",60)
    print(gt)
    gt.respirar()
    gt.maullar()

if __name__=='__main__':
    main() 