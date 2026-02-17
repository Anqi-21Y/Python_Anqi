my_dict = dict()

my_dict = {
    "nombre" : "Anqi",
    "Apellido" : "Yang",
    "Edad" : 22,
    "lenguajes" : {"Java" , "Python", "Kotlin"},
    "1" : "algun python"
}
print(type(my_dict))
print(my_dict)

print("--------------------------------")

my_other_dict = {
    "nombre" : "Anqi",
    "Apellido" : "Yang",
    "Edad" : 22,
    1 : "Python"
}

print(type(my_other_dict))
print(my_other_dict)

print("---------------LEN-----------------")

print(len(my_other_dict))#4
print(len(my_dict))#5

print("-------------NOMBRE-------------------")

print(my_dict["nombre"])

my_dict["nombre"] = "Cristina"
print(my_dict["nombre"])


print("-------------si clave no existe-------------------")

my_dict["calle"] = "calle nou"
print(my_dict)

print("-------------eliminar-------------------")

del my_dict["calle"]

# del my_dict


print("-------------IN-------------------")

print("Anqi" in my_dict) #false pq anqi no es una clave

print("nombre" in my_dict)#valor true

print("-------------metodo-------------------")

print(my_dict.items()) #iems() : devuelve paers clave-valor

print(my_dict.keys())#key(): devuelve solo las claves del diccionario

print(my_dict.values())#devuelve solo los valores de diccionario


print("-------------fromKeys-------------------")

my_new_dict = my_other_dict.fromkeys(("nomber",1)) #crear uno nuevo dict con esa claves y valores none

print(my_new_dict)

my_new_dict = dict.fromkeys(my_dict)#podemos generar todas las claves en una sola linea de codigo
print(my_new_dict)


my_new_dict = dict.fromkeys(my_dict,"ANQI")# dict.fromkeys crear un nuevo diccionario utilizado todas las claves
print(my_new_dict)
