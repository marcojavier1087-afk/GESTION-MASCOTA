# Archivo: mascota.py - define la clase Mascota (abstracción de una mascota)
# Autor: Marcos Javier Paredes Guamán


# Paso 1: crear la clase
class Mascota:

    # Paso 2: constructor, se ejecuta al crear cada objeto
    def _init_(self, nombre, especie, edad):
        # Paso 3: atributos (los datos del objeto)
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Paso 4: método que muestra la información
    def mostrar_informacion(self):
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} años")
        print("=====================================")

    # Paso 5: método que muestra un sonido según la especie
    def hacer_sonido(self):
        if self.especie.lower() == "loro":
            print(f"{self.nombre} dice: ¡Hola, hola!")
        elif self.especie.lower() == "conejo":
            print(f"{self.nombre} hace un suave sonido con la nariz.")
        else:
            print(f"{self.nombre} hace su sonido.")