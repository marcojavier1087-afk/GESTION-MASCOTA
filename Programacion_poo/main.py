# Archivo: main.py - crea los objetos y usa sus métodos
# Autor: Marcos Javier Paredes Guamán

# Paso 1: importar la clase desde mascota.py
from mascota import Mascota

# Paso 2: crear dos objetos de la clase Mascota
mascota1 = Mascota("Coco", "conejo", 2)
mascota2 = Mascota("Kiwi", "loro", 4)

# Paso 3: ejecutar los métodos de cada objeto
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

mascota2.mostrar_informacion()
mascota2.hacer_sonido()