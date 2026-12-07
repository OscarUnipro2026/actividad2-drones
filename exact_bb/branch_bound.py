import time


# Comprobar si una solucion domina a otra
def domina(a, b):

    objetivos = ["distancia", "riesgo", "recargas"]

    return (
        all(a[k] <= b[k] for k in objetivos)
        and any(a[k] < b[k] for k in objetivos)
    )


# Algoritmo Branch-and-Bound
def branch_bound(instancia, grafo, limite=5):

    inicio = time.perf_counter()
    capacidad = instancia["capacidad_bateria"]

    destinos = {
        p["id"] for p in instancia["destinos"]
    }

    estaciones = {
        p["id"] for p in instancia["estaciones_recarga"]
    }

    soluciones = []

    def buscar(ruta, pendientes, bateria,
               distancia, riesgo, recargas, usadas):

        # Limitar el tiempo de busqueda
        if time.perf_counter() - inicio >= limite:
            return

        actual = ruta[-1]

        parcial = {
            "distancia": distancia,
            "riesgo": riesgo,
            "recargas": recargas
        }

        # Poda de soluciones dominadas
        for solucion in soluciones:
            if domina(solucion, parcial):
                return

        # Intentar regresar al hub
        if not pendientes and 0 in grafo[actual]:

            arista = grafo[actual][0]

            if arista["consumo"] <= bateria:

                solucion = {
                    "ruta": ruta + [0],
                    "distancia": distancia + arista["distancia"],
                    "riesgo": riesgo + arista["riesgo"],
                    "recargas": recargas
                }

                if not any(domina(s, solucion)
                           for s in soluciones):

                    soluciones[:] = [
                        s for s in soluciones
                        if not domina(solucion, s)
                    ]

                    if solucion not in soluciones:
                        soluciones.append(solucion)

        # Seleccionar los siguientes candidatos
        candidatos = pendientes | (estaciones - usadas)

        candidatos = [
            p for p in candidatos
            if p in grafo[actual]
        ]

        # Explorar primero los puntos mas cercanos
        candidatos.sort(
            key=lambda p: grafo[actual][p]["distancia"]
        )

        for siguiente in candidatos:

            arista = grafo[actual][siguiente]

            if arista["consumo"] > bateria:
                continue

            nueva_bateria = bateria - arista["consumo"]
            nuevas_recargas = recargas
            nuevas_usadas = usadas.copy()

            if siguiente in estaciones:
                nueva_bateria = capacidad
                nuevas_recargas += 1
                nuevas_usadas.add(siguiente)
            else:
                nuevas_usadas = set()

            buscar(
                ruta + [siguiente],
                pendientes - {siguiente},
                nueva_bateria,
                distancia + arista["distancia"],
                riesgo + arista["riesgo"],
                nuevas_recargas,
                nuevas_usadas
            )

    buscar([0], destinos, capacidad, 0, 0, 0, set())

    return soluciones


# Prueba de funcionamiento
if __name__ == "__main__":

    from funciones_comunes import cargar_instancia
    from grafo import construir_grafo
    from rutas import evaluar_ruta

    instancia = cargar_instancia("datos/instancia_10.json")
    grafo = construir_grafo(instancia)

    soluciones = branch_bound(instancia, grafo)

    print("Soluciones encontradas:", len(soluciones))

    for solucion in soluciones:

        assert evaluar_ruta(
            solucion["ruta"], instancia, grafo
        ) is not None

        print("Ruta:", solucion["ruta"])
        print("Distancia:", round(solucion["distancia"], 2))
        print("Riesgo:", round(solucion["riesgo"], 2))
        print("Recargas:", solucion["recargas"])
        print("--------------------")