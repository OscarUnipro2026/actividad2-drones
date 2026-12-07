import time
import tracemalloc
import csv
import json
import os

from funciones_comunes import cargar_instancia
from grafo import construir_grafo
from rutas import evaluar_ruta

from exact_bb.branch_bound import branch_bound
from geo_heuristic.geometrico import geometrico
from metaheuristic.recocido import recocido


# Ejecutar el algoritmo seleccionado
def ejecutar(nombre, instancia, grafo, semilla):

    if nombre == "Branch-and-Bound":
        return branch_bound(instancia, grafo, limite=5)

    if nombre == "Geometrico":
        return geometrico(instancia, grafo, semilla=semilla)

    return recocido(instancia, grafo, semilla=semilla)


def medir(nombre, instancia, grafo, semilla):

    # Medicion del tiempo
    inicio = time.perf_counter()

    soluciones = ejecutar(
        nombre, instancia, grafo, semilla
    )

    tiempo = time.perf_counter() - inicio

    # Medicion independiente de memoria
    tracemalloc.start()

    ejecutar(nombre, instancia, grafo, semilla)

    memoria = tracemalloc.get_traced_memory()[1]

    tracemalloc.stop()

    # Verificar todas las rutas obtenidas
    for solucion in soluciones:

        assert evaluar_ruta(
            solucion["ruta"], instancia, grafo
        ) is not None

    return tiempo, memoria / 1024, soluciones


def experimentos():

    tamanos = [10, 15, 20, 25]

    algoritmos = [
        "Branch-and-Bound",
        "Geometrico",
        "Recocido simulado"
    ]

    resultados = []
    fronteras = []

    os.makedirs("resultados", exist_ok=True)

    for n in tamanos:

        instancia = cargar_instancia(
            f"datos/instancia_{n}.json"
        )

        grafo = construir_grafo(instancia)

        for nombre in algoritmos:

            for replica in range(1, 6):

                print(
                    f"N={n} | {nombre} | "
                    f"Replica {replica}/5",
                    flush=True
                )

                tiempo, memoria, soluciones = medir(
                    nombre,
                    instancia,
                    grafo,
                    42 + replica
                )

                resultados.append({
                    "n": n,
                    "algoritmo": nombre,
                    "replica": replica,
                    "tiempo": tiempo,
                    "memoria_kib": memoria,
                    "soluciones": len(soluciones),
                    "distancia_minima": min(
                        (s["distancia"] for s in soluciones),
                        default=None
                    ),
                    "riesgo_minimo": min(
                        (s["riesgo"] for s in soluciones),
                        default=None
                    ),
                    "recargas_minimas": min(
                        (s["recargas"] for s in soluciones),
                        default=None
                    )
                })

                fronteras.append({
                    "n": n,
                    "algoritmo": nombre,
                    "replica": replica,
                    "soluciones": soluciones
                })

    # Guardar las mediciones en CSV
    with open(
        "resultados/experimentos.csv",
        "w", newline="", encoding="utf-8"
    ) as archivo:

        escritor = csv.DictWriter(
            archivo,
            fieldnames=list(resultados[0].keys())
        )

        escritor.writeheader()
        escritor.writerows(resultados)

    # Guardar las fronteras de Pareto
    with open(
        "resultados/fronteras.json",
        "w", encoding="utf-8"
    ) as archivo:

        json.dump(fronteras, archivo, indent=4)

    print("Experimentos finalizados correctamente.")


if __name__ == "__main__":
    experimentos()