# ============================================================
# Archivo: mision_orbita.py
# Curso: SOFT-01 Principios de Programación 1 - Sección SCV3
# Integrantes: Julián Salazar Solís
# Fecha: 27/11/2026        Versión: 1.0
# Descripción: Sistema integrado Misión Órbita. Administra el ciclo
# completo de una misión espacial: preparación, autorización, viaje,
# llegada, exploración, evaluación del regreso y resultado final.
# Si el regreso no es posible, calcula la supervivencia de la
# tripulación varada. Guarda un historial de misiones ordenado por puntaje.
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
# Posición de cada resultado en la tupla RESULTADOS
RES_EXITOSO = 0
RES_INTERRUMPIDO = 1
RES_VARADA = 2
RES_NO_AUTORIZADA = 3
RES_NO_PLANIFICADA = 4
# Opciones del menú principal
OPCION_PLANIFICAR = 1
OPCION_HISTORIAL = 2
OPCION_SALIR = 3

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
# Componente D: regreso y supervivencia
# ------------------------------------------------------------
def recursos_alcanzan(recursos, consumo):
    # Devuelve True solo si cada recurso cubre el consumo de un día.
    alcanzan = True
    for i in range(len(RECURSOS)):
        if recursos[i] < consumo[i]:
            alcanzan = False
    return alcanzan


def simular_trayecto(recursos, dias, tripulantes):
    # Simula el trayecto día a día. Si un día no alcanza, no se descuenta
    # y el ciclo termina. Los cambios en la lista recursos se conservan.
    consumo = calcular_consumo_diario(tripulantes)
    dias_completados = 0
    puede_continuar = True
    while dias_completados < dias and puede_continuar:
        alcanzan = recursos_alcanzan(recursos, consumo)
        if alcanzan:
            for i in range(len(RECURSOS)):
                recursos[i] = recursos[i] - consumo[i]
            dias_completados = dias_completados + 1
            print(f"Día {dias_completados} | Combustible: {recursos[COMBUSTIBLE]} | "
                  f"Oxígeno: {recursos[OXIGENO]} | Energía: {recursos[ENERGIA]} | "
                  f"Provisiones: {recursos[PROVISIONES]}")
        else:
            puede_continuar = False
    return dias_completados


def puede_regresar(recursos, dias_viaje):
    # Sin la reserva de 10 unidades, igual que en el Avance 2.
    regreso_posible = recursos[COMBUSTIBLE] >= dias_viaje * CONSUMO_COMBUSTIBLE_DIA
    return regreso_posible


def calcular_supervivencia(recursos, tripulantes):
    # Días completos que alcanza cada recurso vital (división entera),
    # en el orden de RECURSOS_VITALES: oxígeno, energía y provisiones.
    dias_por_recurso = []
    dias_por_recurso.append(recursos[OXIGENO]
                            // (tripulantes * CONSUMO_OXIGENO_TRIPULANTE_DIA))
    dias_por_recurso.append(recursos[ENERGIA] // CONSUMO_ENERGIA_DIA)
    dias_por_recurso.append(recursos[PROVISIONES]
                            // (tripulantes * CONSUMO_PROVISIONES_TRIPULANTE_DIA))
    return dias_por_recurso


def obtener_limitantes(dias_por_recurso, minimo):
    # Si hay empate en el mínimo, la lista devuelve varios recursos.
    limitantes = []
    for i in range(len(RECURSOS_VITALES)):
        if dias_por_recurso[i] == minimo:
            limitantes.append(RECURSOS_VITALES[i])
    return limitantes


def regresar(recursos, dias_viaje, tripulantes):
    print("=== REGRESO ===")
    consumo = calcular_consumo_diario(tripulantes)
    regreso_posible = puede_regresar(recursos, dias_viaje)
    if regreso_posible:
        # Caso A: la nave tiene combustible para volver.
        dias_completados = simular_trayecto(recursos, dias_viaje, tripulantes)
        if dias_completados == dias_viaje:
            print("La tripulación regresó exitosamente a la Tierra.")
            mostrar_recursos(recursos)
            resultado = RESULTADOS[RES_EXITOSO]
        else:
            print(f"El regreso se interrumpió en el día {dias_completados + 1}.")
            for i in range(len(RECURSOS)):
                if recursos[i] < consumo[i]:
                    print(f"Recurso insuficiente: {RECURSOS[i]}")
            print("La tripulación no completó el regreso.")
            resultado = RESULTADOS[RES_INTERRUMPIDO]
    else:
        # Caso B: tripulación varada; se estima cuánto puede sobrevivir.
        print("La tripulación quedó varada en el destino.")
        dias_por_recurso = calcular_supervivencia(recursos, tripulantes)
        for i in range(len(RECURSOS_VITALES)):
            print(f"Días por {RECURSOS_VITALES[i]}: {dias_por_recurso[i]}")
        minimo = min(dias_por_recurso)
        limitantes = obtener_limitantes(dias_por_recurso, minimo)
        print(f"Supervivencia estimada: {minimo} días")
        print("Recurso(s) limitante(s): " + ", ".join(limitantes))
        resultado = RESULTADOS[RES_VARADA]
    return resultado


# ------------------------------------------------------------
# Componente E: reporte final ordenado
# ------------------------------------------------------------
def obtener_puntos_actividad(fila):
    # Criterio de orden para sorted(): los puntos de una fila de la bitácora.
    puntos = fila[BIT_PUNTOS]
    return puntos


def ordenar_bitacora(bitacora):
    # sorted() devuelve una lista nueva, así que la bitácora original no
    # cambia. Con reverse=True, las filas con el mismo puntaje conservan su
    # orden original (aparece primero la de número menor).
    bitacora_ordenada = sorted(bitacora, key=obtener_puntos_actividad, reverse=True)
    return bitacora_ordenada


def mostrar_reporte(mision, bitacora):
    print("=== REPORTE FINAL ===")
    print(f"Misión: {mision[MIS_NOMBRE]}")
    print(f"Destino: {mision[MIS_DESTINO]}")
    print(f"Resultado: {mision[MIS_RESULTADO]}")
    print(f"Puntos científicos: {mision[MIS_PUNTOS]}")
    print("Bitácora de exploración (de mayor a menor puntaje):")
    if len(bitacora) == 0:
        print("Sin actividades registradas.")
    else:
        bitacora_ordenada = ordenar_bitacora(bitacora)
        for fila in bitacora_ordenada:
            print(f"#{fila[BIT_NUMERO]} {fila[BIT_ACTIVIDAD]} - {fila[BIT_PUNTOS]} puntos")


def ejecutar_mision(numero):
    # Ciclo completo de una misión: planificación, autorización, viaje,
    # llegada, exploración, regreso y reporte final. Siempre termina en el
    # reporte, aunque la misión no se planifique o no se autorice.
    print("=== PLANIFICACIÓN ===")
    nombre_mision = input("Nombre de la misión: ")
    tripulantes = int(input("Cantidad de tripulantes: "))
    mostrar_destinos()
    opcion = int(input("Seleccione un destino: "))
    bitacora = []
    if opcion < 1 or opcion > len(DESTINOS):
        print("Opción de destino no válida. La misión no puede planificarse.")
        destino_nombre = "Ninguno"
        resultado = RESULTADOS[RES_NO_PLANIFICADA]
    else:
        destino = DESTINOS[opcion - 1]
        destino_nombre = destino[DES_NOMBRE]
        dias_viaje = destino[DES_DIAS]
        disponibles = leer_recursos()
        requeridos = calcular_requeridos(dias_viaje, tripulantes)
        mostrar_resumen(nombre_mision, destino_nombre, dias_viaje, tripulantes,
                        disponibles, requeridos)
        autorizado = autorizar_lanzamiento(disponibles, requeridos)
        if autorizado:
            print("Lanzamiento autorizado.")
            print("=== VIAJE DE IDA ===")
            recursos = viajar_al_destino(disponibles, dias_viaje, tripulantes)
            print(f"La nave llegó a {destino_nombre} en {dias_viaje} días.")
            mostrar_recursos(recursos)
            bitacora = explorar(recursos)
            mostrar_resumen_exploracion(bitacora, recursos)
            resultado = regresar(recursos, dias_viaje, tripulantes)
        else:
            print("Lanzamiento no autorizado. La misión debe ser revisada.")
            resultado = RESULTADOS[RES_NO_AUTORIZADA]
    # Los puntos son el total de la bitácora; sin exploración, son 0.
    puntos = calcular_puntos(bitacora)
    mision = [numero, nombre_mision, destino_nombre, resultado, puntos]
    mostrar_reporte(mision, bitacora)
    return mision


# ------------------------------------------------------------
# Componente F: menú principal e historial de misiones
# ------------------------------------------------------------
def mostrar_menu_principal():
    print("===== MISIÓN ÓRBITA =====")
    print("1. Planificar y ejecutar una misión")
    print("2. Ver historial de misiones")
    print("3. Salir")


def obtener_puntos_mision(mision):
    # Criterio de orden para sorted(): los puntos de una fila del historial.
    puntos = mision[MIS_PUNTOS]
    return puntos


def ordenar_historial(historial):
    # Igual que la bitácora: lista nueva, de mayor a menor puntaje y, en
    # caso de empate, primero la misión con número menor.
    historial_ordenado = sorted(historial, key=obtener_puntos_mision, reverse=True)
    return historial_ordenado


def linea_mision(mision):
    linea = (f"#{mision[MIS_NUMERO]} {mision[MIS_NOMBRE]} | {mision[MIS_DESTINO]} | "
             f"{mision[MIS_RESULTADO]} | {mision[MIS_PUNTOS]} puntos")
    return linea


def mostrar_historial(historial):
    print("=== HISTORIAL DE MISIONES ===")
    if len(historial) == 0:
        print("No hay misiones registradas.")
    else:
        historial_ordenado = ordenar_historial(historial)
        for mision in historial_ordenado:
            linea = linea_mision(mision)
            print(linea)


# ------------------------------------------------------------
# Programa principal
# ------------------------------------------------------------
def main():
    # El historial vive en main y se pasa a las funciones por parámetro,
    # porque no se permiten variables globales.
    historial = []
    continuar_sistema = True
    while continuar_sistema:
        mostrar_menu_principal()
        opcion = int(input("Seleccione una opción: "))
        if opcion == OPCION_PLANIFICAR:
            mision = ejecutar_mision(len(historial) + 1)
            historial.append(mision)
        elif opcion == OPCION_HISTORIAL:
            mostrar_historial(historial)
        elif opcion == OPCION_SALIR:
            continuar_sistema = False
        else:
            print("Opción no válida.")
    print("Fin del sistema Misión Órbita.")


main()