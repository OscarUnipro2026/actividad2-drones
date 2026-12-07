from funciones_comunes import (
    cargar_instancia,
    distancia,
    trayecto_valido,
    calcular_riesgo,
    consumo_bateria
)


def construir_grafo(instancia):

    puntos = (
        [instancia["hub"]]
        + instancia["destinos"]
        + instancia["estaciones_recarga"]
    )

    zonas = instancia["zonas_restringidas"]
    capacidad = instancia["capacidad_bateria"]

    grafo = {}

    for a in puntos:

        grafo[a["id"]] = {}

        for b in puntos:

            if a["id"] == b["id"]:
                continue

            if not trayecto_valido(a, b, zonas):
                continue

            consumo = consumo_bateria(a, b)

            if consumo > capacidad:
                continue

            grafo[a["id"]][b["id"]] = {
                "distancia": distancia(a, b),
                "riesgo": calcular_riesgo(a, b, zonas),
                "consumo": consumo
            }

    return grafo


# Prueba de funcionamiento
if __name__ == "__main__":

    instancia = cargar_instancia("datos/instancia_10.json")

    grafo = construir_grafo(instancia)

    conexiones = sum(len(aristas) for aristas in grafo.values())

    print("Grafo generado correctamente")
    print("Numero de vertices:", len(grafo))
    print("Conexiones permitidas:", conexiones)

    print("\nConexiones desde el hub:")

    for destino, pesos in grafo[0].items():

        print(
            "Destino:", destino,
            "| Distancia:", round(pesos["distancia"], 2),
            "| Riesgo:", round(pesos["riesgo"], 2),
            "| Consumo:", round(pesos["consumo"], 2)
        )