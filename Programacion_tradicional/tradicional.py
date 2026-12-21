# Programa 1: Programación Tradicional (solo variables y funciones)
# Autor: Marcos Javier Paredes Guamán


# Paso 1: función que pide los datos por teclado
def registrar_mascota():
    nombre = input("Nombre de la mascota: ")
    especie = input("Especie: ")
    edad = int(input("Edad (en años): "))  # int() convierte el texto a número
    return nombre, especie, edad  # devuelve los tres datos


# Paso 2: función que muestra los datos de forma organizada
def mostrar_mascota(nombre, especie, edad):
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} años")
    print("=====================================")


# Paso 3: programa principal
print("REGISTRO DE MASCOTAS")
nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
mostrar_mascota(nombre_mascota, especie_mascota, edad_mascota)
