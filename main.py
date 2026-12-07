import subprocess
import sys
import json
from pathlib import Path

from funciones_comunes import cargar_instancia
from grafo import construir_grafo
from rutas import evaluar_ruta

from exact_bb.branch_bound import branch_bound
from geo_heuristic.geometrico import geometrico
from metaheuristic.recocido import recocido


# Ejecutar los algoritmos sobre una instancia JSON
def resolver_instancia(archivo):

    instancia = cargar_instancia(archivo)
    grafo = construir_grafo(instancia)

    algoritmos = {
        "Branch-and-Bound": branch_bound,
        "Geometrico": geometrico,
        "Recocido simulado": recocido
    }

    print("Instancia:", archivo)

    for nombre, algoritmo in algoritmos.items():

        soluciones = algoritmo(instancia, grafo)

        print("\nAlgoritmo:", nombre)
        print("Soluciones encontradas:", len(soluciones))

        for solucion in soluciones:

            assert evaluar_ruta(
                solucion["ruta"], instancia, grafo
            ) is not None

            print(json.dumps(solucion, indent=4))


# Ejecutar todos los experimentos
def main():

    if len(sys.argv) > 1:
        resolver_instancia(sys.argv[1])
        return

    carpeta = Path(__file__).resolve().parent

    archivos = [
        "generar_datos.py",
        "experimentos.py",
        "graficas.py"
    ]

    print("PLANIFICACION MULTIOBJETIVO DE RUTAS DE DRONES")

    for archivo in archivos:

        print(f"\nEjecutando {archivo}...", flush=True)

        subprocess.run(
            [sys.executable, archivo],
            cwd=carpeta,
            check=True
        )

    print("\nProyecto ejecutado correctamente.")
    print("Consultar la carpeta resultados.")


if __name__ == "__main__":
    main()