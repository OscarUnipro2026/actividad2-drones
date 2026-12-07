import csv
import json
import math
import statistics
import itertools
import matplotlib.pyplot as plt


TAMANOS = [10, 15, 20, 25]

ALGORITMOS = [
    "Branch-and-Bound",
    "Geometrico",
    "Recocido simulado"
]

OBJETIVOS = ["distancia", "riesgo", "recargas"]


# Cargar resultados experimentales
with open("resultados/experimentos.csv",
          encoding="utf-8") as archivo:
    resultados = list(csv.DictReader(archivo))

with open("resultados/fronteras.json",
          encoding="utf-8") as archivo:
    fronteras = json.load(archivo)


# Calcular el area dominada en dos dimensiones
def area_dominada(puntos):

    altura = 1.0
    area = 0

    for x, y in sorted(puntos):

        if y < altura:
            area += (1 - x) * (altura - y)
            altura = y

    return area


# Calcular hipervolumen en tres dimensiones
def hipervolumen(puntos):

    if not puntos:
        return 0

    cortes = sorted({p[0] for p in puntos} | {1.0})
    volumen = 0

    for a, b in zip(cortes, cortes[1:]):

        activos = [
            (y, z) for x, y, z in puntos
            if x <= a
        ]

        volumen += (b - a) * area_dominada(activos)

    return volumen


# Calcular distancia media entre soluciones
def diversidad(puntos):

    puntos = sorted(set(puntos))

    distancias = [
        math.dist(a, b)
        for a, b in itertools.combinations(puntos, 2)
    ]

    if not distancias:
        return 0

    return statistics.mean(distancias)


resumen = []

for n in TAMANOS:

    # Referencia comun para todos los algoritmos
    todas = [
        s for f in fronteras
        if f["n"] == n
        for s in f["soluciones"]
    ]

    referencia = {
        k: max(
            1.0,
            max((s[k] for s in todas), default=0) * 1.1
        )
        for k in OBJETIVOS
    }

    for algoritmo in ALGORITMOS:

        filas = [
            r for r in resultados
            if int(r["n"]) == n
            and r["algoritmo"] == algoritmo
        ]

        grupos = [
            f["soluciones"] for f in fronteras
            if f["n"] == n
            and f["algoritmo"] == algoritmo
        ]

        volumenes = []
        diversidades = []

        for grupo in grupos:

            puntos = [
                tuple(s[k] / referencia[k]
                      for k in OBJETIVOS)
                for s in grupo
            ]

            volumenes.append(hipervolumen(puntos))
            diversidades.append(diversidad(puntos))

        resumen.append({
            "n": n,
            "algoritmo": algoritmo,
            "tiempo_medio": statistics.mean(
                float(r["tiempo"]) for r in filas
            ),
            "memoria_media_kib": statistics.mean(
                float(r["memoria_kib"]) for r in filas
            ),
            "hipervolumen": statistics.mean(volumenes),
            "diversidad": statistics.mean(diversidades),
            "exito": 100 * sum(
                bool(g) for g in grupos
            ) / len(grupos)
        })


# Guardar tabla resumen
with open("resultados/resumen.csv", "w",
          newline="", encoding="utf-8") as archivo:

    escritor = csv.DictWriter(
        archivo,
        fieldnames=list(resumen[0].keys())
    )

    escritor.writeheader()
    escritor.writerows(resumen)


# Funcion para generar las graficas
def crear_grafica(campo, titulo, etiqueta,
                  nombre, logaritmica=False):

    plt.figure(figsize=(8, 5))

    for algoritmo in ALGORITMOS:

        filas = [
            r for r in resumen
            if r["algoritmo"] == algoritmo
        ]

        plt.plot(
            [r["n"] for r in filas],
            [r[campo] for r in filas],
            marker="o",
            label=algoritmo
        )

    if logaritmica:
        plt.yscale("log")

    plt.title(titulo)
    plt.xlabel("Numero de destinos")
    plt.ylabel(etiqueta)
    plt.xticks(TAMANOS)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        f"resultados/{nombre}.png",
        dpi=300
    )

    plt.close()

    print(f"Grafica generada: {nombre}.png")


crear_grafica(
    "tiempo_medio",
    "Comparacion del tiempo de ejecucion",
    "Tiempo medio (segundos)",
    "grafica_tiempo",
    True
)

crear_grafica(
    "hipervolumen",
    "Hipervolumen de la frontera de Pareto",
    "Hipervolumen normalizado",
    "grafica_hipervolumen"
)

crear_grafica(
    "diversidad",
    "Diversidad de las soluciones",
    "Distancia media normalizada",
    "grafica_diversidad"
)

print("\nRESUMEN DE RESULTADOS\n")

for r in resumen:

    print(
        f"N={r['n']} | "
        f"{r['algoritmo']} | "
        f"Tiempo: {r['tiempo_medio']:.4f} s | "
        f"Memoria: {r['memoria_media_kib']:.2f} KiB | "
        f"HV: {r['hipervolumen']:.4f} | "
        f"Diversidad: {r['diversidad']:.4f} | "
        f"Exito: {r['exito']:.0f}%"
    )

print("\nGraficas y resumen generados correctamente.")