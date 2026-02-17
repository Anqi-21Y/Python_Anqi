
#En clase
my_set = set()#crear un conjuntos vacio
my_other_set = {}

print(type(my_set))
print(type(my_other_set))#dict

my_other_set = {"Geral" , "Lopez" , 35}
print(type(my_other_set))#set

print(len (my_other_set))


my_other_set.add("Geral")
print(my_other_set)

my_other_set = {"Geral", "Lopes", 35, "Geral"}
print(type(my_other_set))
my_other_set.add("Geral")
print(my_other_set)

print("Geral" in my_other_set)#true
print("Lopez" in my_other_set)#falsa

my_other_set = {"Python", "Geral", "Developer"}

my_other_set.remove("Geral")
print(my_other_set)

my_other_set.clear()

print(my_other_set)#set

my_other_set =  {"Python", "Geral", "Developer"}

#del my_other_set

print(my_other_set)

my_set = {"Geraldin", "Sanchez",35}
my_list = list(my_set) 

print(my_set)
#print(my_set[0])


my_other_set = {"Python", "java", "php"}

my_new_set = my_set.union(my_other_set)
print(my_new_set)


CATALOGO = {
    "A001": {"nombre": "Teclado Mecánico", "precio": 49.99, "stock": 10, "peso_kg": 0.9},
    "A002": {"nombre": "Ratón Gaming", "precio": 25.50, "stock": 5, "peso_kg": 0.2},
    "A003": {"nombre": "Monitor 24\"", "precio": 149.00, "stock": 3, "peso_kg": 3.5},
    "A004": {"nombre": "Auriculares", "precio": 35.99, "stock": 0, "peso_kg": 0.4},
    "A005": {"nombre": "Webcam HD", "precio": 39.90, "stock": 7, "peso_kg": 0.3},
}


CODIGOS_PROMO = {
    "ENVIOFREE": {"tipo": "envio", "descuento": 1.0},
    "DESC10": {"tipo": "total", "descuento": 0.10},
}


#function

#1. mostrar_catalogo(catalogo)

def mostrar_catalogo(catalogo):
    print("----------------Catalogo-----------------")

    for codigo in catalogo:
         print("Código:", codigo)
         print("Nombre:", catalogo[codigo]["nombre"])
         print("Precio:", catalogo[codigo]["precio"])
         print("Stock:", catalogo[codigo]["stock"])
         print("-----")

#2. validar_codigo_producto(catalogo, codigo) → bool (usar for-else)
def validar_codigo_producto(catalogo,codigo):
    for cod in catalogo:
        if cod == codigo:
            return True
    else:
        return False


#3. agregar_al_carrito(carrito, catalogo, codigo, cantidad)
def agregar_al_carrito(carrito, catalogo, codigo,cantidad):
    if not validar_codigo_producto(catalogo,codigo):
        print("Código incorrecto")
        return
    
    if catalogo[codigo]["stock"] < cantidad:
        print("No hay stock suficiente")
        return
    #“Saque cada llave del carrito, una por una, y llámela código”.
    if codigo in carrito:
        carrito[codigo] = carrito[codigo] + cantidad
    else:
        carrito[codigo] = cantidad


#4. calcular_totales(carrito, catalogo, iva=0.21) → dict
def calcular_totales(carrito, catalogo, iva=0.21):
    subtotal = 0
    peso_total = 0

    for codigo in carrito:
        cantidad = carrito[codigo]
        subtotal += catalogo[codigo]["precio"] * cantidad
        peso_total += catalogo[codigo]["peso_kg"] * cantidad

    iva_importe = subtotal * iva
    total = subtotal + iva_importe

    return {
        "subtotal": subtotal,
        "iva": iva_importe,
        "total": total,
        "peso_total": peso_total
    }


#5. calcular_envio(peso_total, zona=&quot;PENINSULA&quot;)
def calcular_envio(peso_total, zona="PENINSULA"):
    if peso_total == 0:
        return 0
    
    elif peso_total <= 5:
        return 5
    
    else:
        return 10
    

#6. aplicar_promos(total, envio, *codigos)
def aplicar_promos(total, envio, *codigos):
    for codigo in codigos:
        if codigo == "ENVIOFREE":
            envio = 0
        elif codigo == "DESC10":
            total = total - total * 0.1
        
    return total, envio



#MENU-------------------------------

def main():
    carrito = {}
    pedidos = []

    while True:
        print("1. Ver catalogo")
        print("2. Añadir producto al carrito")
        print("3. Quitar producto del carrito")
        print("4. Ver carrito")
        print("5. Confirmar pedido")
        print("0. Salir")

        opcion = input("Elegir una opcíon: ")

        if opcion == "1":
            print("Mostrar catalogo: ")
            mostrar_catalogo(CATALOGO)

        elif opcion == "2":
            print("Añadir producto: ")
            codigo = input("Código del producto: ")
            cantidad = int(input("Cantidad: "))
            agregar_al_carrito(carrito, CATALOGO, codigo, cantidad)

        elif opcion == "3":
            print("Quitar producto: ")
            codigo = input("Código a quitar: ")
            if codigo in carrito:
                del carrito[codigo]
                print("Producto eliminado del carrito")
            else:
                print("El producto no está en el carrito")

        elif opcion == "4":
            print("Ver carrito :")
            if not carrito:
                print("Carrito vacío")
            else:
                for codigo, cantidad in carrito.items():
                    print(codigo, "-", CATALOGO[codigo]["nombre"], "x", cantidad)


        elif opcion == "5":
            if not carrito:
                print("No hay productos en el carrito")
                continue

            totales = calcular_totales(carrito, CATALOGO)
            envio = calcular_envio(totales["peso_total"])

            print("\nResumen del pedido")
            print("Subtotal:", totales["subtotal"])
            print("IVA:", totales["iva"])
            print("Envío:", envio)
            print("Total:", totales["total"] + envio)

            confirmar = input("¿Confirmar pedido? (s/n): ")

            if confirmar.lower() == "s":
                for codigo in carrito:
                    CATALOGO[codigo]["stock"] -= carrito[codigo]

                pedidos.append({
                    "estado": "CONFIRMADO",
                    "carrito": carrito.copy()
                })

                carrito.clear()
                print("Pedido confirmado")

            else:
                pedidos.append({
                    "estado": "CANCELADO",
                    "carrito": carrito.copy()
                })
                carrito.clear()
                print("Pedido cancelado")

        elif opcion == "0":
            print("Salido.......")
            break

        else:
            print("Opción incorrecta")

    # WHILE-ELSE

    while pedidos:
        break
    else:
        print("No se realizó ningún pedido durante la sesión")

    
# INFORME FINAL

    print("\n===== INFORME FINAL =====")

    contador_productos = {}
    for pedido in pedidos:
        if pedido["estado"] == "CONFIRMADO":
            for codigo, cantidad in pedido["carrito"].items():
                contador_productos[codigo] = contador_productos.get(codigo, 0) + cantidad

    for codigo in contador_productos:
        print("Vendido:", CATALOGO[codigo]["nombre"], "-", contador_productos[codigo])

    for codigo in contador_productos:
        break
    else:
        print("No hubo ventas")



# EJECUCIÓN

main()