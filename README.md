# Misión Órbita

Simulador de exploración espacial en Python, desarrollado para el curso
SOFT-01 Principios de Programación 1 de la Universidad CENFOTEC.

## Descripción

Misión Órbita es un sistema integrado que administra el ciclo completo de
una misión espacial: preparación, autorización, viaje, llegada, exploración,
evaluación del regreso y resultado final. Si la nave no tiene combustible
para volver, el sistema continúa con el análisis de la tripulación varada y
el cálculo de supervivencia. Además, guarda un historial de misiones
ordenado por puntaje.

El proyecto se construyó en tres avances:

- `avance1/`: preparación de la misión (ejercicios 1 a 4).
- `avance2/`: ejecución de la misión (ejercicios 7 y 8).
- `avance3/`: sistema integrado final (`mision_orbita.py`).

## Integrante

- Julián Salazar Solís

## Curso

- SOFT-01 Principios de Programación 1, sección SCV3
- Docente: Verónica Mora Lezcano
- Periodo: C3-2026

## Funcionalidad del sistema

El programa muestra un menú principal con tres opciones:

1. Planificar y ejecutar una misión.
2. Ver historial de misiones.
3. Salir.

Al ejecutar una misión, el sistema:

1. Pide el nombre, la cantidad de tripulantes, el destino y los recursos.
2. Calcula los recursos requeridos y autoriza (o no) el lanzamiento.
3. Simula el viaje de ida y muestra los recursos al llegar.
4. Permite realizar actividades de exploración y registra una bitácora.
5. Evalúa el regreso: exitoso, interrumpido o tripulación varada.
6. Muestra un reporte final con la bitácora ordenada de mayor a menor puntaje.

## Convenciones y estilos de programación

- Nombres de variables y funciones en `snake_case`, descriptivos.
- Constantes en MAYÚSCULAS con guion bajo, declaradas al inicio del archivo.
- Constantes de posición (por ejemplo `OXIGENO`, `DES_DIAS`) en lugar de
  índices numéricos.
- Indentación de 4 espacios.
- Comentarios que explican el porqué de cada bloque lógico.
- Un único `return` al final de cada función que devuelve un valor.
- Sin variables globales: los datos viajan por parámetros y valores de retorno.
- Datos en listas, tuplas y matrices (sin diccionarios).
- Búsquedas y ordenamientos con las herramientas del lenguaje (`in`, `min()`
  y `sorted()`).
- Sin `break`, `continue`, `exit()` ni `quit()`: cada ciclo termina por su
  condición.
- Un único archivo `mision_orbita.py`, con la llamada a `main()` como última
  línea.

## Instrucciones para ejecutar

1. Instalar Python 3.6 o superior.
2. Clonar el repositorio:

   ```
   git clone https://github.com/julian26-salazar04/mision-orbita.git
   ```

3. Entrar a la carpeta del proyecto:

   ```
   cd mision-orbita
   ```

4. Ejecutar el programa:

   ```
   python avance3/mision_orbita.py
   ```

5. Seguir las instrucciones del menú en la consola.

## Estructura del repositorio

```
mision-orbita/
├── README.md
├── .gitignore
├── avance1/
│   ├── ejercicio1_recursos.py
│   ├── ejercicio2_combustible.py
│   ├── ejercicio3_soporte_tripulacion.py
│   └── ejercicio4_autorizacion.py
├── avance2/
│   ├── ejercicio7_exploracion.py
│   └── ejercicio8_regreso.py
├── avance3/
│   └── mision_orbita.py
└── documentacion/
    ├── Avance_1.JulianSalazarSolis.pdf
    ├── Avance_2.JulianSalazarSolis.pdf
    ├── avance3_mision_orbita.pdf
    ├── ejercicio1_diagrama.png
    ├── ejercicio2_diagrama.png
    ├── ejercicio3_diagrama.png
    ├── ejercicio4_diagrama.png
    ├── ejercicio7_diagrama.png
    ├── ejercicio8_diagrama.png
    └── diagramas_avance3/
```

## Documentación

La carpeta `documentacion/` contiene:

- Los PDF de entrega de los avances 1, 2 y 3.
- Los diagramas de flujo de los ejercicios de los avances 1 y 2 (imágenes PNG).
- La carpeta `diagramas_avance3/`, con los diagramas de flujo de las funciones
  del sistema integrado.

El PDF del avance 3 (`avance3_mision_orbita.pdf`) incluye la tabla de
variables por función, los diagramas de flujo, el código, los casos de
prueba con capturas de pantalla y la tabla de cambios.

## Rama

La rama que se debe revisar es `main`.
