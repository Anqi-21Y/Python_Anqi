#print("----------String----------")
#my_string = "my string";
#other_string = "other string"

#print(my_string)
#print(len(my_string))

#print(other_string)
#print(len(other_string))

#print(my_string + other_string)
#print(my_string + " " + other_string)

#my_new_string = "my string new \n new line";
#print(my_new_string)

#my_new_new_string = "\\my string new\\n new line";
#print(my_new_new_string)

#name, surname, age = "anqi", "yang" ,22
#print("my name is " + name + " " + surname + "i have " +str(age) +" old")

#print("my name is %s %s and i have %d old" % (name , surname,age))

#print("my name is {} {} and i have {} old" .format(name , surname,age))

#print(f"my name is {name} {surname} and i have {age} old")

#lenguage = "Python"

#a,b,c,d,e,f = lenguage

#print(a)

#print(b)

# language = "python"

# # 1. Primera letra en mayúscula
# print("Capitalize: " , language.capitalize())

# # 2. Toda en mayúsculas
# print("Upper:", language.upper())

# # 3. Contar cuántas veces aparece 'n',count() -> 
# print("Count de 'n':", language.count('n'))

# # 4. Comprobar si es numérico
# print("Is numeric?:", language.isnumeric())#false

# # 5. Comprobación numérica con '1'
# print("'1' es numérico?:", "1".isnumeric())#true

# # 6. Toda en minúsculas
# print("Lower:", language.lower())

# # 7. Comprobar si está todo en mayúsculas
# print("Is upper?:", language.isupper())#false

# # 8. Comprobar si comienza con 'py'
# print("Empieza con 'py'?:", language.startswith("py"))#True


#Parte 1 – Datos personales

nombre = "Anqi"
edad = 21
estudiante = True

print("Me llamo ",nombre," tengo ",int(edad)," años soy un estudiante ",estudiante)

print(type(nombre))
print(type(edad))
print(type(estudiante))

nombre = "Cristina"
print("Pero ahora , me llamo ",nombre," tengo ",int(edad)," años soy un estudiante ",estudiante)

#Parte 2 – Gustos personales

gusto1 = input("Esbrobir tu primer gusto")
gusto2 = input("Esbrobir tu secund gusto")
gusto3 = input("Esbrobir tu tercer gusto")

gustos =[gusto1,gusto2,gusto3]

print("Tus gustos son : ",gustos)

print("La lista tiene : " , len(gustos), "elementos")#la lista de gusto existe 3 elementos 

gustos_modificados = gustos *2

print(gustos_modificados)#que podemos mirar la lista de gustos esta recuperar dos veces


#Parte 3 – Comidas favoritas

comidas_favoritas = ("aguacade","higo","carne")

print(comidas_favoritas)

#comidas_favoritas[0] = "ensalada" tiene error

print("Totos son : ",len(comidas_favoritas))

#Parte 4 – Conjunto de números
numeros = {1,2,2,3,4,5,6,6}

print(numeros)#solo muestra 1,2,3,4,5,6

numeros = numeros | {7}#add
print(numeros)#los valores duplicados se eliminan automáticamente

#Parte 5 – Tipos de datos y resumen

print(type(nombre),type(gustos),type(comidas_favoritas),type(numeros))
#<class 'str'> <class 'list'> <class 'tuple'> <class 'set'>

resumen = [gustos, comidas_favoritas, numeros]
#[['xxx', 'yyy', 'zzz'], ('aguacade', 'higo', 'carne'), {1, 2, 3, 4, 5, 6, 7}]
print(resumen)

#Se pueden combinar diferentes tipos de datos en una lista


#Parte 6 – Reto de lógica
if edad < 18:
    print("Eres menor de edad")
elif edad >= 18 and edad <= 30:
    print("Eres joven")
else :
    print("Eres adulto")

#Las condiciones se comprueban en orden y, si una condición es verdadera, las demás se ignoran.


#Parte 7 – Reflexiona

#1. ¿Qué tipo de dato devuelve la función input()? -----> input() devuelve una cadena (str)

#2. ¿Por qué el conjunto no muestra los valores duplicados -----> Los conjuntos no muestran valores duplicados porque sus elementos son únicos

#3. ¿Cuál es la diferencia entre una lista y una tupla? -----> Las listas son mutables, mientras que las tuplas son inmutables

#4. ¿Qué sucede si cambias el orden de los elementos en un conjunto? -----> Los conjuntos no tienen orden; cambiar el orden de los elementos no afecta los resultados

#5. ¿Por qué las listas permiten modificaciones y las tuplas no? -----> Las listas son modificables, mientras que las tuplas son inmutables; este es el diseño de Python

#6. ¿Qué ventajas tiene usar conjuntos en un programa? -----> Los conjuntos son muy eficientes para operaciones como la deduplicación y la búsqueda

#7. En el bloque de lógica, ¿por qué crees que se usan condiciones en orden (if, elif, else) y no todas a la vez?
#  -----> Las condiciones se evalúan secuencialmente; una vez que se encuentra una coincidencia, la ejecución se detiene