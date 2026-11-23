# ============================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV3
# Integrantes: Julián Salazar Solís
# Fecha: 23/11/2026        Versión: 1.0
# Descripción: Sistema integrado Misión Órbita. Administra el ciclo
# completo de una misión espacial: preparación, autorización, viaje,
# llegada, exploración, evaluación del regreso y resultado final.
# ============================================================

# ------------------------------------------------------------
# Declaración de constantes
# ------------------------------------------------------------
# Datos fijos de la misión (tuplas y matrices de solo lectura)
DESTINOS = (("Luna", 3), ("Marte", 5), ("Europa", 7))
# Cada actividad: (nombre, combustible, energía, provisiones, puntos)
ACTIVIDADES = (("Analizar terreno", 0, 8, 0, 10),
               ("Recolectar muestra", 0, 12, 2, 20),
               ("Realizar observación", 0, 5, 0, 8),
               ("Sobrevolar la zona", 15, 3, 0, 25))
RECURSOS = ("combustible", "oxígeno", "energía", "provisiones")
RECURSOS_VITALES = ("oxígeno", "energía", "provisiones")
RESULTADOS = ("Regreso exitoso", "Regreso interrumpido", "Tripulación varada",
              "No autorizada", "No planificada")

# Columnas de DESTINOS: (nombre, dias)
DES_NOMBRE = 0
DES_DIAS = 1
# Columnas de ACTIVIDADES: (nombre, combustible, energía, provisiones, puntos)
ACT_NOMBRE = 0
ACT_COMBUSTIBLE = 1
ACT_ENERGIA = 2
ACT_PROVISIONES = 3
ACT_PUNTOS = 4
# Posición de cada recurso en las listas recursos, requeridos y consumo
COMBUSTIBLE = 0
OXIGENO = 1
ENERGIA = 2
PROVISIONES = 3
# Columnas de la matriz bitacora: [numero, actividad, puntos]
BIT_NUMERO = 0
BIT_ACTIVIDAD = 1
BIT_PUNTOS = 2
# Columnas de la matriz historial: [numero, nombre, destino, resultado, puntos]
MIS_NUMERO = 0
MIS_NOMBRE = 1
MIS_DESTINO = 2
MIS_RESULTADO = 3
MIS_PUNTOS = 4

# Valores fijos de las fórmulas (evitan números mágicos)
CONSUMO_COMBUSTIBLE_DIA = 8
CONSUMO_OXIGENO_TRIPULANTE_DIA = 2
CONSUMO_ENERGIA_DIA = 5
CONSUMO_PROVISIONES_TRIPULANTE_DIA = 1
TRAYECTOS = 2  # el viaje es de ida y regreso
RESERVA_COMBUSTIBLE = 10
OXIGENO_EMERGENCIA = 5
ENERGIA_EXPLORACION = 10
PROVISIONES_ADICIONALES = 3
MARGEN_MINIMO_COMBUSTIBLE = 10

# Nombre de la actividad que se cuenta como muestra recolectada
ACTIVIDAD_MUESTRA = "Recolectar muestra"


# ------------------------------------------------------------
# Componente A: preparación y autorización
# ------------------------------------------------------------
def mostrar_destinos():
    # Se recorre la tupla DESTINOS para que el menú crezca solo si
    # se agregan destinos nuevos.
    print("Destinos disponibles:")
    numero = 1
    for destino in DESTINOS:
        print(f"{numero}. {destino[DES_NOMBRE]} ({destino[DES_DIAS]} días)")
        numero = numero + 1


def leer_recursos():
    # Se piden los recursos en el mismo orden de RECURSOS para que
    # la posición de cada cantidad coincida con su constante de posición.
    recursos = []
    for recurso in RECURSOS:
        cantidad = int(input(f"Cantidad disponible de {recurso}: "))
        recursos.append(cantidad)
    return recursos


def calcular_requeridos(dias_viaje, tripulantes):
    # Fórmulas del Avance 1, con ida y regreso (TRAYECTOS = 2).
    requeridos = []
    combustible = dias_viaje * CONSUMO_COMBUSTIBLE_DIA * TRAYECTOS + RESERVA_COMBUSTIBLE
    oxigeno = (dias_viaje * CONSUMO_OXIGENO_TRIPULANTE_DIA * TRAYECTOS * tripulantes
               + OXIGENO_EMERGENCIA)
    energia = dias_viaje * CONSUMO_ENERGIA_DIA * TRAYECTOS + ENERGIA_EXPLORACION
    provisiones = (dias_viaje * tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA * TRAYECTOS
                   + PROVISIONES_ADICIONALES)
    requeridos.append(combustible)
    requeridos.append(oxigeno)
    requeridos.append(energia)
    requeridos.append(provisiones)
    return requeridos


def mostrar_resumen(nombre_mision, nombre_destino, dias_viaje, tripulantes,
                    disponibles, requeridos):
    print(f"Misión: {nombre_mision}")
    print(f"Destino: {nombre_destino}")
    print(f"Duración del viaje de ida: {dias_viaje} días")
    print(f"Tripulantes: {tripulantes}")
    for i in range(len(RECURSOS)):
        print(f"{RECURSOS[i].capitalize()}: disponible {disponibles[i]} | "
              f"requerido {requeridos[i]}")
    # Ejercicio 2 del Avance 1: el margen indica cuánto combustible sobra.
    margen = disponibles[COMBUSTIBLE] - requeridos[COMBUSTIBLE]
    print(f"Margen adicional de combustible: {margen} unidades")
    if margen < MARGEN_MINIMO_COMBUSTIBLE:
        print("Advertencia: el margen adicional de combustible es bajo.")


def autorizar_lanzamiento(disponibles, requeridos):
    # Basta con que un solo recurso no alcance para negar el lanzamiento.
    autorizado = True
    for i in range(len(RECURSOS)):
        if disponibles[i] < requeridos[i]:
            autorizado = False
    return autorizado


# ------------------------------------------------------------
# Componente B: viaje de ida (descuento directo)
# ------------------------------------------------------------
def calcular_consumo_diario(tripulantes):
    # Lo que gasta la nave en UN día, en el orden de RECURSOS.
    # El oxígeno y las provisiones dependen de la cantidad de tripulantes.
    consumo = []
    consumo.append(CONSUMO_COMBUSTIBLE_DIA)
    consumo.append(CONSUMO_OXIGENO_TRIPULANTE_DIA * tripulantes)
    consumo.append(CONSUMO_ENERGIA_DIA)
    consumo.append(CONSUMO_PROVISIONES_TRIPULANTE_DIA * tripulantes)
    return consumo


def viajar_al_destino(recursos, dias_viaje, tripulantes):
    # Como la misión ya fue autorizada, los recursos siempre alcanzan:
    # se resta el consumo de un día multiplicado por los días del viaje.
    consumo = calcular_consumo_diario(tripulantes)
    for i in range(len(RECURSOS)):
        recursos[i] = recursos[i] - consumo[i] * dias_viaje
    return recursos


def mostrar_recursos(recursos):
    print("Recursos restantes:")
    for i in range(len(RECURSOS)):
        print(f"- {RECURSOS[i].capitalize()}: {recursos[i]} unidades")


# ------------------------------------------------------------
# Componente C: exploración con bitácora
# ------------------------------------------------------------
def mostrar_menu_actividades():
    # Se recorre ACTIVIDADES; la opción de finalizar siempre es la
    # cantidad de actividades + 1.
    numero = 1
    for actividad in ACTIVIDADES:
        print(f"{numero}. {actividad[ACT_NOMBRE]}")
        numero = numero + 1
    print(f"{len(ACTIVIDADES) + 1}. Finalizar exploración")


def explorar(recursos):
    # La lista recursos se modifica directamente: los cambios se
    # conservan después de la llamada porque se recibe la misma lista.
    print("=== EXPLORACIÓN ===")
    bitacora = []
    continuar_exploracion = True
    while continuar_exploracion:
        mostrar_menu_actividades()
        opcion = int(input("Seleccione una actividad: "))
        if opcion >= 1 and opcion <= len(ACTIVIDADES):
            actividad = ACTIVIDADES[opcion - 1]
            # Antes de realizar la actividad se verifica que alcancen
            # el combustible, la energía y las provisiones.
            if (recursos[COMBUSTIBLE] >= actividad[ACT_COMBUSTIBLE]
                    and recursos[ENERGIA] >= actividad[ACT_ENERGIA]
                    and recursos[PROVISIONES] >= actividad[ACT_PROVISIONES]):
                recursos[COMBUSTIBLE] = recursos[COMBUSTIBLE] - actividad[ACT_COMBUSTIBLE]
                recursos[ENERGIA] = recursos[ENERGIA] - actividad[ACT_ENERGIA]
                recursos[PROVISIONES] = recursos[PROVISIONES] - actividad[ACT_PROVISIONES]
                # El número de la fila es la posición en que se realizó.
                bitacora.append([len(bitacora) + 1, actividad[ACT_NOMBRE],
                                 actividad[ACT_PUNTOS]])
                print(f"Actividad realizada: {actividad[ACT_NOMBRE]}. "
                      f"Puntos obtenidos: {actividad[ACT_PUNTOS]}")
            else:
                print("Recursos insuficientes para realizar la actividad. "
                      "La exploración finaliza.")
                continuar_exploracion = False
        elif opcion == len(ACTIVIDADES) + 1:
            print("Exploración finalizada por la tripulación.")
            continuar_exploracion = False
        else:
            print("Opción no válida.")
    return bitacora


def contar_actividad(bitacora, nombre_actividad):
    # Contador: suma 1 por cada fila cuya actividad coincide con el nombre.
    contador = 0
    for fila in bitacora:
        if fila[BIT_ACTIVIDAD] == nombre_actividad:
            contador = contador + 1
    return contador


def calcular_puntos(bitacora):
    # Acumulador: suma los puntos de todas las filas de la bitácora.
    total_puntos = 0
    for fila in bitacora:
        total_puntos = total_puntos + fila[BIT_PUNTOS]
    return total_puntos


def mostrar_resumen_exploracion(bitacora, recursos):
    print(f"Actividades realizadas: {len(bitacora)}")
    print(f"Muestras recolectadas: {contar_actividad(bitacora, ACTIVIDAD_MUESTRA)}")
    print(f"Puntos científicos: {calcular_puntos(bitacora)}")
    mostrar_recursos(recursos)


# ------------------------------------------------------------
# Programa principal (TEMPORAL: solo prueba los componentes A, B y C;
# se reemplaza en el paso del componente F)
# ------------------------------------------------------------
def main():
    print("=== PLANIFICACIÓN ===")
    nombre_mision = input("Nombre de la misión: ")
    tripulantes = int(input("Cantidad de tripulantes: "))
    mostrar_destinos()
    opcion = int(input("Seleccione un destino: "))
    if opcion < 1 or opcion > len(DESTINOS):
        print("Opción de destino no válida. La misión no puede planificarse.")
    else:
        destino = DESTINOS[opcion - 1]
        disponibles = leer_recursos()
        requeridos = calcular_requeridos(destino[DES_DIAS], tripulantes)
        mostrar_resumen(nombre_mision, destino[DES_NOMBRE], destino[DES_DIAS],
                        tripulantes, disponibles, requeridos)
        if autorizar_lanzamiento(disponibles, requeridos):
            print("Lanzamiento autorizado.")
            print("=== VIAJE DE IDA ===")
            recursos = viajar_al_destino(disponibles, destino[DES_DIAS], tripulantes)
            print(f"La nave llegó a {destino[DES_NOMBRE]} en {destino[DES_DIAS]} días.")
            mostrar_recursos(recursos)
            bitacora = explorar(recursos)
            mostrar_resumen_exploracion(bitacora, recursos)
        else:
            print("Lanzamiento no autorizado. La misión debe ser revisada.")


main()