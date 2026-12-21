# Sistema de gestión de mascotas

Pequeño sistema en Python que registra y muestra la información básica de una mascota (nombre, especie y edad) usando dos enfoques: **Programación Tradicional** y **Programación Orientada a Objetos (POO)**.

## Estructura del proyecto

```
gestion_mascotas/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Programa 1: Programación Tradicional

Usa solo variables y funciones, sin clases ni objetos.

- `registrar_mascota()`: pide por teclado el nombre, la especie y la edad.
- `mostrar_mascota()`: muestra los datos de forma organizada.

**Ejecución**

```bash
cd programacion_tradicional
python tradicional.py
```

**Ejemplo de salida**

```
REGISTRO DE MASCOTAS
Nombre de la mascota: Especie: Edad (en años): 
===== INFORMACIÓN DE LA MASCOTA =====
Nombre : Coco
Especie: conejo
Edad   : 2 años
=====================================
```

## Programa 2: Programación Orientada a Objetos

Usa la clase `Mascota` (archivo `mascota.py`) y crea los objetos en `main.py`.

- **Atributos:** `nombre`, `especie`, `edad`.
- **Métodos:** `mostrar_informacion()` y `hacer_sonido()`.
- **Objetos:** `mascota1` (Coco, conejo, 2 años) y `mascota2` (Kiwi, loro, 4 años).
- **Abstracción:** la clase representa solo las características esenciales de una mascota, y `main.py` la usa sin conocer cómo funcionan sus métodos por dentro.

**Ejecución**

```bash
cd programacion_poo
python main.py
```

**Ejemplo de salida**

```

===== INFORMACIÓN DE LA MASCOTA =====
Nombre : Coco
Especie: conejo
Edad   : 2 años
=====================================
Coco hace un suave sonido con la nariz.

===== INFORMACIÓN DE LA MASCOTA =====
Nombre : Kiwi
Especie: loro
Edad   : 4 años
=====================================
Kiwi dice: ¡Hola, hola!
```

## Comparación

| Aspecto | Tradicional | POO |
|---|---|---|
| Organización | Funciones y variables sueltas | Clase que agrupa datos y métodos |
| Reutilización | Hay que repetir variables para cada mascota | Se crean tantos objetos como se necesiten |
| Archivos | 1 archivo | 2 archivos (clase y programa principal) |

## Autor

Marcos Javier Paredes Guamán  
Universidad Estatal Amazónica (UEA)
