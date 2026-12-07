import random

from rutas import evaluar_ruta
from exact_bb.branch_bound import domina


def geometrico(instancia, grafo, intentos=1000, semilla=42):

    rng = random.Random(semilla)

    capacidad = instancia["capacidad_bateria"]

    destinos = {
        p["id"] for p in instancia["destinos"]
    }

    estaciones = {
        p["id"] for p in instancia["estaciones_recarga"]
    }

    soluciones = []

    for intento in range(intentos):

        ruta = [0]
        pendientes = destinos.copy()
        bateria = capacidad
        usadas = set()

        # Variar la importancia de distancia y riesgo
        peso = rng.random()

        while pendientes:

            actual = ruta[-1]
            candidatos = []

            for siguiente in sorted(pendientes | (estaciones - usadas)):

                if siguiente not in grafo[actual]:
                    continue

                arista = grafo[actual][siguiente]

                if arista["consumo"] > bateria:
                    continue

                coste = (
                    peso * arista["distancia"]
                    + (1 - peso) * arista["riesgo"] * 10
                )

                if siguiente in estaciones:
                    coste += 20

                candidatos.append((coste, siguiente))

            if not candidatos:
                break

            candidatos.sort()

            # Elegir entre los tres mejores candidatos
            coste, siguiente = rng.choice(candidatos[:3])

            arista = grafo[actual][siguiente]
            bateria -= arista["consumo"]

            ruta.append(siguiente)

            if siguiente in estaciones:

                bateria = capacidad
                usadas.add(siguiente)

            else:

                pendientes.remove(siguiente)
                usadas.clear()

        if pendientes:
            continue

        # Regresar al hub, recargando si es necesario
        while True:

            actual = ruta[-1]

            if 0 in grafo[actual]:
                if grafo[actual][0]["consumo"] <= bateria:
                    ruta.append(0)
                    break

            opciones = [
                e for e in estaciones - usadas
                if e in grafo[actual]
                and grafo[actual][e]["consumo"] <= bateria
            ]

            if not opciones:
                break

            siguiente = min(
                opciones,
                key=lambda e: grafo[actual][e]["distancia"]
            )

            ruta.append(siguiente)
            usadas.add(siguiente)
            bateria = capacidad

        solucion = evaluar_ruta(ruta, instancia, grafo)

        if solucion is None:
            continue

        # Conservar las soluciones no dominadas
        if not any(domina(s, solucion) for s in soluciones):

            soluciones = [
                s for s in soluciones
                if not domina(solucion, s)
            ]

            if solucion not in soluciones:
                soluciones.append(solucion)

    return soluciones


# Prueba de funcionamiento
if __name__ == "__main__":

    from funciones_comunes import cargar_instancia
    from grafo import construir_grafo

    instancia = cargar_instancia("datos/instancia_10.json")
    grafo = construir_grafo(instancia)

    soluciones = geometrico(instancia, grafo)

    print("Soluciones encontradas:", len(soluciones))

    for solucion in soluciones:

        print("Ruta:", solucion["ruta"])
        print("Distancia:", round(solucion["distancia"], 2))
        print("Riesgo:", round(solucion["riesgo"], 2))
        print("Recargas:", solucion["recargas"])
        print("--------------------")