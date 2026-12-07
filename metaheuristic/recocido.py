import random
import math

from rutas import evaluar_ruta
from geo_heuristic.geometrico import geometrico
from exact_bb.branch_bound import domina


# Calcular el coste combinado de una solucion
def coste(solucion, peso):

    return (
        peso * solucion["distancia"]
        + (1 - peso) * solucion["riesgo"] * 10
        + solucion["recargas"] * 20
    )


# Algoritmo de recocido simulado
def recocido(instancia, grafo, iteraciones=5000, semilla=42):

    rng = random.Random(semilla)

    soluciones = geometrico(
        instancia, grafo, intentos=1000, semilla=semilla
    )

    if not soluciones:
        return []

    estaciones = {
        p["id"] for p in instancia["estaciones_recarga"]
    }

    actual = rng.choice(soluciones)

    temperatura = 100
    enfriamiento = 0.999
    peso = rng.random()

    for i in range(iteraciones):

        ruta = actual["ruta"].copy()

        operacion = rng.choice(["intercambiar", "invertir",
                                "insertar", "eliminar"])

        if operacion == "intercambiar":

            a, b = rng.sample(range(1, len(ruta) - 1), 2)
            ruta[a], ruta[b] = ruta[b], ruta[a]

        elif operacion == "invertir":

            a, b = sorted(
                rng.sample(range(1, len(ruta) - 1), 2)
            )

            ruta[a:b+1] = reversed(ruta[a:b+1])

        elif operacion == "insertar":

            posicion = rng.randint(1, len(ruta) - 1)
            estacion = rng.choice(sorted(estaciones))
            ruta.insert(posicion, estacion)

        else:

            posiciones = [
                j for j in range(1, len(ruta) - 1)
                if ruta[j] in estaciones
            ]

            if posiciones:
                ruta.pop(rng.choice(posiciones))

        nueva = evaluar_ruta(ruta, instancia, grafo)

        if nueva is not None:

            diferencia = coste(nueva, peso) - coste(actual, peso)

            # Aceptar mejoras y algunas soluciones peores
            if diferencia <= 0 or rng.random() < math.exp(
                -diferencia / temperatura
            ):
                actual = nueva

            # Actualizar la frontera de Pareto
            if not any(domina(s, nueva) for s in soluciones):

                soluciones = [
                    s for s in soluciones
                    if not domina(nueva, s)
                ]

                if nueva not in soluciones:
                    soluciones.append(nueva)

        temperatura *= enfriamiento

        if i % 500 == 0:
            peso = rng.random()

    return soluciones


# Prueba de funcionamiento
if __name__ == "__main__":

    from funciones_comunes import cargar_instancia
    from grafo import construir_grafo

    instancia = cargar_instancia("datos/instancia_10.json")
    grafo = construir_grafo(instancia)

    soluciones = recocido(instancia, grafo)

    print("Soluciones encontradas:", len(soluciones))

    for solucion in soluciones:

        print("Ruta:", solucion["ruta"])
        print("Distancia:", round(solucion["distancia"], 2))
        print("Riesgo:", round(solucion["riesgo"], 2))
        print("Recargas:", solucion["recargas"])
        print("--------------------")