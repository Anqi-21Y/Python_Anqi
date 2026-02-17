#Gestionamos información con Listas

# 1. Crear listas

precio = [1.1, 2.2, 13.7, 14.3, 1,1, 10,2]
empleado = ["Anqi" , 21, "programmer", "Barcelona"]


#4. Analiza las listas:
print("Lista precios: ",precio)

print("Lista empleado: " , empleado)

print("------------------------------------------")
#len()
print("Numero de precios: ", len(precio))
print("Numero de elementos en empleado: ", len(empleado))
print("------------------------------------------")
#type()
print("Tipo de precios: ", type(precio))
print("Tipo de empleado: ", type(empleado))


print("------------------------------------------")
#5. Accede a elementos específicos:

print("Primer elemento empleado:", empleado[0])
print("Tercer elemento empleado:", empleado[2])
print("Ultimo elemento empleado:", empleado[3])
print("Penúltimo elemento empleado:", empleado[-2])


print("------------------------------------------")
#6. Actualiza información:

empleado[3] = "Tarragona"#cambiar ciudad

empleado.append("Marketing")#agregar departamento(añadir sin position)

empleado.insert(1,21)#añadir elemento de id en segunda position

print("Lista de empleado nueva",empleado)


print("------------------------------------------")
#7. Elimina información:

precio.remove(1.1)#eliminar un precio especifico

ultimoPrecio = precio.pop()#eliminar ultimo precio
print("Precio eliminado:", ultimoPrecio)

del empleado[1]#eliminar un precio en segundo
print("------------------------------------------")

print("Empleado después de eliminar:", empleado)


print("------------------------------------------")
#8. Combina listas:

datos_empresa = empleado + precio
print("Datos empresa : " ,datos_empresa)


print("------------------------------------------")
#9. Aplica métodos de listas:

print("Veces que se repite en precio : ", precio.count(1.1))

precio_Copia = precio.copy()

print("Precios copia:", precio_Copia)
print("Precios original vacío:", precio)


print("------------------------------------------")
#10. Ordena y reorganiza:

ventas = [13, 17, 21, 10 , 20]

ventas.sort()
print("Vnetas ordenadas : ", ventas)

ventas.reverse()
print("Ventas invertidas:", ventas)


print("   ")
print("------------------------------------------")
print("------------------------------------------")

#Crea una lista llamada lenguajes con los lenguajes de programación que te gustaría aprender.

lenguajes = ["Java", "React", "Python", "C++"]

print("Primeros dos lenguajes : ",lenguajes[:2])

lenguajes[1] = "PHP"#cambiar

lenguajes.append("JS")#agregar

del lenguajes[0]#eliminar


print("Lista lenguajes final:", lenguajes)