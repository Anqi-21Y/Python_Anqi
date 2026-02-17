#atributos : describen las propiedades del objecto
#metodos : 


#definicion de una clase

class MyEmptyPerson:
    #un clase puede ser sin contenido
    pass # para evitar este error utilizamos la instruccion pass, 

print(MyEmptyPerson()) #<__main__.MyEmptyPerson object at 0x000001B1E55AAED0>


#class Person:
    #el metodo de _init_ se ejecutar automaticamente cada vez que se crear un objecto de la clase
    #def __init__(self, name, surname):
    #    self.name = name
    #    self.surname = surname
        
#my_person = Person("Anqi","Yang")
#print(f"{my_person.name} {my_person.surname}")


class Person:
    def __init__(self, name, surname):
        self.full_name = f"{name,surname}"

    def walk(self):
        print(f"{self.full_name} esta caminando")
        
my_person = Person("Anqi","Yang")
print(f"My full name is :  {my_person.full_name}")
my_person.walk()

#el nombre esta cambiando en full name
my_person.full_name = "Nono (El loco de gatos)"
print(my_person.full_name)



#actividad

class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def ladrar(self):
        return "Guau"
    
#crear varios objetos a partir de una misma clase....
perro1 = Perro("Rex:",3)
perrp2 = Perro("Leo",4)

print(perro1.nombre)
print(perrp2.edad)
print(perro1.ladrar())

#Una clase es como un modelo o un plano que define cómo serán los objetos

#Un objtos es una intencia de ese clase, es decir , algo concreto apartir del modelo

#La clase es plano de una casa .los objetos son las casas construidas con ese plano. Pueden ser distintas en color ,numero de ventanas, etc..,pero todas siguen el mismo diseño de la casa

#por ejemplo de esto ,Perro es la clase, y el perro1,perro2 son objetos distintos creandos a partir de Perro
