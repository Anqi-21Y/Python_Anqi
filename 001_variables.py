# Hello Wordl --> esto es un comentario
print("Hello Python")

mi_lista = [1, "hola", 3, 5.89, True,[2, "star", False]] 

mi_tupla = (1, "hola", 3, 5.89, True)

mi_conjunto = {11, 2, 3, 3, 4}
print(mi_conjunto)

#consultar tipo de dato
print(type("hola python"))
print(type(5))
print(type(5.89))
print(type(True))
print(type(3 + 1))

my_string_vatriable = "Hola Python"
print(my_string_vatriable)

MyVariable = "My String Variable"
print(MyVariable)

mi_int_variable = 5
print(mi_int_variable)

my_bool_variable = False
print(my_bool_variable)


print (my_string_vatriable, MyVariable, mi_int_variable, my_bool_variable)


my_string_vatriable = 5
print (my_string_vatriable)

my_int_to_str_variable = str(mi_int_variable)
print(type(my_int_to_str_variable))


mi_int = 5
print(type(mi_int))

mi_float = float(mi_int)
print(type(mi_float))

mi_bool = bool(mi_int)
print(type(mi_bool))

print(len(MyVariable))

name,surname,alias,city = "Ricardo","Avila","Richilin","Tarragona"
print("me llamo", name, "mi apellido", surname, "mis amigos me llaman", alias, "y vivo en", city)

first_name = input("Cual es tu nombre?: ")
print("Hola", first_name)
                  
"""(first_name = input("Cual es tu nombre?: ")

city = input("Cual es tu ciudad?: ")
"""
print("Hola", first_name, "de", city)

name = 34
age = "germano"
print("Hola %s, tienes %d, años" (name, age))


#forzaos el tipo de dato
address = str("Mi direccion es calle Falsa 123")
address = 32
address = True
address = 5.89
print(type(address))
