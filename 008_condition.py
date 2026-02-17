print("-------------condicional-------------------")

my_condition = 5 * 2
if my_condition == 11:
    print("Se ejecutar la condicion del if")

if my_condition > 10:
    print("Es major que 10")
else:
    print("Es menor o igual que 10")

print("la ejecucion continua")


if my_condition > 10 and my_condition < 20:
    print("Es major que 10 y menor que 20")
else:
    print("Es menor que 10 o major que 20")


if my_condition > 10 and my_condition < 20:
    print("Es major que 10 y menor que 20")
elif my_condition == 1:
    print("Es igual a 1")
else:
    print("Es menor que 10 o major que 20")


#if my_string: ""
#   print("Mi cadena de texto es vacio")


my_string = "Mi cadena de texti"

if not my_string:
    print("mi cadena de texto es vacio")