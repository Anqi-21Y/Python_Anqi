#list

alumnos = {}


#part 1 - crear los alumnos

alumnos["Anqi"] = {
    "edad": 22,
    "curso": "DAW",
    "lenguajes": {"Python","Java"},
    "nota": 10
}

alumnos["Celeste"] = {
    "edad": 20,
    "curso": "Turismo",
    "lenguajes": {"Python","Go"},
    "nota": 8
}

alumnos["Cristina"] = {
    "edad": 21,
    "curso": "Comunicacion",
    "lenguajes": {"Python","Java"},
    "nota": 9.9
}

#part 2 

def mostrar_alumnos():
    if not alumnos:
        print("No hay alumnos registrado")
        return
    for nombre,datos in alumnos.items():
        print("Alumno:",nombre.capitalize())
        print("Edad" , datos["edad"])
        print("Curso:" , datos["curso"])
        print("Lenguajes:" , ",".join(datos["lenguajes"]))
        print("Nota media:", datos["nota"])
        print("Resultado:", resultado_nota(datos["nota"]))


# part 3
# function para calcular resultado segun nota

def resultado_nota(nota):
    if nota < 5:
        return "Suspenso"
    elif nota < 7:
        return "Aprobado"
    elif nota < 9:
        return "Notable"
    else:
        return "Sobresaliente"


# part 4 --Filtrar alumnos

def filtrar_alumnos():
    print("Alumnos mayores de 18 años con nota >=7:")
    for nombre, datos in alumnos.items():
        if datos["edad"] > 18 and datos["nota"] >= 7:
            print("Son",nombre.capitalize())


#part 6 buscar alumnos

def buscar_alumno():
    nombre = input("Nombre: ").lower()

    if nombre in alumnos:
        datos = alumnos[nombre]
        print("Alumno:", nombre.capitalize())
        print("Edad:", datos["edad"])
        print("Curso:", datos["curso"])
        print("Lenguajes:", ",".join(datos["lenguajes"]))
        print("Nota:", datos["nota"])
    else:
        print("Alumno no encontrado")


#part 7 añadir alumno  y part 8 
def añadir_alumno():
    nombre = input("Nombre del alumno: ").lower()

    if nombre == "salir":
        return

    edad = int(input("Edad: "))
    curso = input("Curso: ")
    lenguajes = set(input("Lenguajes (separados por comas): ").split(","))
    nota = float(input("Nota media: "))

    alumnos[nombre] = {
        "edad": edad,
        "curso": curso,
        "lenguajes": lenguajes,
        "nota": nota
    }

    print("Alumno añadido correctamente.")


#Reto final

def media_notas():
    if not alumnos:
        print("No hay alumnos.")
        return

    suma = 0
    for datos in alumnos.values():
        suma += datos["nota"]

    media = suma / len(alumnos)
    print("Media de notas de todos los alumnos:", round(media, 2))



    
# part 5

while True:
    print("\n--- MENÚ ---")
    print("1. Mostrar alumnos")
    print("2. Buscar alumno")
    print("3. Añadir alumno")
    print("4. Filtrar alumnos")
    print("5. Media de notas")
    print("6. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        mostrar_alumnos()
    elif opcion == "2":
        buscar_alumno()
    elif opcion == "3":
        añadir_alumno()
    elif opcion == "4":
        filtrar_alumnos()
    elif opcion == "5":
        media_notas()
    elif opcion == "6":
        print("Saliendo del programa...")
        break
    else:
        print("Opción no válida.")